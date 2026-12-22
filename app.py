"""Build the offline brief or serve the demo and its read-only JSON API."""
import csv
import json
import sys
from datetime import date
from pathlib import Path
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import urlsplit, unquote

ROOT = Path(__file__).parent
METRICS = [('reporting','endpoints'), ('mfa','identities'), ('feeding','sources')]


def summarize(rows):
    weeks = []
    for row in sorted(rows, key=lambda r: r['week']):
        day = date.fromisoformat(row['week'])
        if weeks and day <= date.fromisoformat(weeks[-1]['date']):
            raise ValueError('Duplicate or unordered date')
        counts = [(int(row[k]), int(row[n])) for k,n in METRICS]
        if any(n <= 0 or not 0 <= k <= n for k,n in counts) or int(row['backlog']) < 0:
            raise ValueError('Invalid inventory or case count')
        weeks.append(dict(date=day.isoformat(), counts=counts, cases=int(row['backlog']),
                          pct=[100*k/n for k,n in counts]))
    if len(weeks) < 2:
        raise ValueError('Need two snapshots')
    return weeks


def read_data():
    groups = {}
    with (ROOT/'weekly.csv').open() as stream:
        for row in csv.DictReader(stream):
            groups.setdefault(row['account'], []).append(row)
    return {name:summarize(rows) for name,rows in groups.items()}


def page(data):
    payload = json.dumps(data).replace('<',r'\u003c')
    return (ROOT/'template.html').read_text().replace('/*DATA*/',payload)


def route(path, data):
    if path == '/':
        return 200, 'text/html', page(data)
    if path == '/api/accounts':
        return 200, 'application/json', json.dumps(list(data))
    key = unquote(path.removeprefix('/api/health/'))
    if path.startswith('/api/health/') and key in data:
        return 200, 'application/json', json.dumps(data[key])
    return 404, 'application/json', '{"error":"Unknown resource"}'


class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        status, mime, body = route(urlsplit(self.path).path, DATA)
        self.send_response(status)
        self.send_header('Content-Type', mime+'; charset=utf-8')
        self.end_headers()
        self.wfile.write(body.encode())


if __name__ == '__main__':
    DATA = read_data()
    if '--export' in sys.argv:
        (ROOT/'SignalBrief.html').write_text(page(DATA))
        (ROOT/'docs').mkdir(exist_ok=True)
        (ROOT/'docs'/'index.html').write_text(page(DATA))
    else:
        print('Open http://127.0.0.1:8765')
        ThreadingHTTPServer(('127.0.0.1',8765), Handler).serve_forever()
