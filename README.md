# SignalBrief
 
[Open the interactive dashboard](https://anhads3ngh.github.io/SignalBrief/) · Compare four weekly snapshots, toggle chart series, export a CSV or print a one-page report.

A technical account management demo for weekly customer reviews. All three accounts and twelve snapshots are fictional. No vendor API, credentials or live system access required.

Open SignalBrief.html directly, or use Python 3.10+ with no third-party dependencies.

    python -m unittest -v
    python app.py

Open http://127.0.0.1:8765 for the dashboard. GET /api/accounts lists customers. GET /api/health/Cedar%20Transit returns one history with counts and percentages in EDR, MFA, SIEM order. Both the API and dashboard use the same Python aggregation. Edit weekly.csv and restart to refresh, or run python app.py --export to rebuild the portable HTML and docs/index.html for GitHub Pages.

## Two-minute pilot walkthrough
Choose Cedar Transit and 95%. Endpoint reporting rose from 87% to 96%, but one log source stopped reporting between the last two snapshots. Ask the logging team to confirm whether the source is still expected before escalating. Restoring one feed gets to 19/20. Four more MFA enrolments bring identity coverage to 380/400. Set the goal to 98% to see how the delivery plan changes, then try Prairie Textiles at 95% for a maintenance review. Print to PDF to share the selected view.

## Measurement and limits
Each row represents one account at week end. Reporting and feeding use a 24-hour window. Backlog is the open case count. Additional units = max(0, ceil(goal × inventory) − current), with goal expressed as a fraction. Ranking uses the percentage-point gap, independent of incident severity. Compare full-precision rates before rounding for display. The same goal across three metrics is a simplifying demo assumption. No causal or breach conclusions follow from these numbers.

For a real pilot, ask each reviewer which action was unclear and record preparation time, corrections and owner acceptance versus their previous report. These outcomes have not been measured. The HTML bundles all accounts. Use fictional data only and share only the individual printed brief.
