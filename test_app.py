import unittest
import json
from app import read_data, route, summarize

class HealthTests(unittest.TestCase):
    def setUp(self):
        self.data = read_data()
        self.row = dict(week='2026-01-01',endpoints=2,reporting=1,identities=2,mfa=2,sources=1,feeding=0,backlog=0)

    def test_ratio(self):
        self.assertEqual(self.data['Cedar Transit'][-1]['pct'], [96,94,90])

    def test_empty_inventory(self):
        with self.assertRaises(ValueError):
            summarize([dict(self.row,sources=0),dict(self.row,week='2026-01-02')])

    def test_invalid_count(self):
        with self.assertRaises(ValueError):
            summarize([dict(self.row,mfa=3),dict(self.row,week='2026-01-02')])

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            summarize([self.row]*2)

    def test_missing(self):
        self.assertEqual(route('/api/health/no',self.data)[0],404)

    def test_account(self):
        self.assertEqual(len(json.loads(route('/api/health/Cedar%20Transit',self.data)[2])),4)
