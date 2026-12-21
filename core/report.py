"""Writes the automation report (reports/report.html) from the results of a run."""
import base64
import html
import re
from datetime import datetime

CSS = """
body{font:15px/1.5 -apple-system,Segoe UI,Helvetica,Arial,sans-serif;color:#1f2328;background:#f6f8fa;margin:0}
main{max-width:980px;margin:32px auto;padding:0 20px}
h1{font-size:24px;margin:0 0 4px}
.info{color:#57606a;margin:0 0 20px}
.verdict{font-size:18px;font-weight:600;padding:14px 18px;border-radius:8px;margin-bottom:16px}
.verdict.passed{background:#dafbe1;color:#116329}
.verdict.failed{background:#ffebe9;color:#a40e26}
.tiles{display:flex;gap:12px;margin-bottom:20px}
.tile{flex:1;background:#fff;border:1px solid #d0d7de;border-radius:8px;padding:12px 16px}
.tile b{display:block;font-size:28px;line-height:1.2}
.tile span{color:#57606a}
table{width:100%;border-collapse:collapse;background:#fff;border:1px solid #d0d7de;border-radius:8px;overflow:hidden}
th{text-align:left;background:#22303f;color:#fff;padding:9px 12px;font-size:13px}
td{padding:9px 12px;border-top:1px solid #d8dee4;vertical-align:top}
.status{font-weight:600;padding:2px 10px;border-radius:12px;white-space:nowrap}
.status.passed{background:#dafbe1;color:#116329}
.status.failed{background:#ffebe9;color:#a40e26}
.status.skipped{background:#eaeef2;color:#57606a}
.failure td{background:#fff8f7}
.failure pre{white-space:pre-wrap;margin:6px 0;font-size:13px}
.failure img{width:220px;border:1px solid #d0d7de;border-radius:6px;margin-top:6px}
"""

ICONS = {"passed": "✓ Passed", "failed": "✕ Failed", "skipped": "– Skipped"}


def scenario_result(scenario, failure=None):
    # one row of the report. failure: {"step", "error", "screenshot"} or None
    tags = scenario.effective_tags
    scenario_id = re.search(r"\[(.+?)\]", scenario.name)
    status = scenario.status.name
    if status not in ("passed", "skipped"):
        status = "failed"
    return {
        "id": scenario_id.group(1) if scenario_id else "",
        "name": re.sub(r"\[.+?\] ", "", scenario.name).split(" -- @")[0],
        "feature": scenario.feature.name,
        "priority": first_match(tags, r"P\d"),
        "part_a_case": first_match(tags, r"(Login|Checkout)-TC\d+"),
        "status": status,
        "seconds": scenario.duration,
        "failure": failure,
    }


def first_match(tags, pattern):
    for tag in tags:
        if re.fullmatch(pattern, tag):
            return tag
    return ""


def write_report(path, results, device, started):
    passed = count(results, "passed")
    failed = count(results, "failed")
    skipped = count(results, "skipped")
    seconds = (datetime.now() - started).total_seconds()

    if failed:
        verdict = f'<div class="verdict failed">{failed} of {passed + failed} scenarios failed</div>'
    elif passed == 1:
        verdict = '<div class="verdict passed">1 scenario passed</div>'
    else:
        verdict = f'<div class="verdict passed">All {passed} scenarios passed</div>'

    rows = ""
    for result in results:
        rows += scenario_row(result)

    page = f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8"><title>Automation Report</title><style>{CSS}</style></head>
<body><main>
<h1>Automation Report: Sauce Labs My Demo App</h1>
<p class="info">{html.escape(device)} · {started:%d %B %Y, %H:%M} · {duration(seconds)}</p>
{verdict}
<div class="tiles">
  <div class="tile"><b>{passed}</b><span>Passed</span></div>
  <div class="tile"><b>{failed}</b><span>Failed</span></div>
  <div class="tile"><b>{skipped}</b><span>Skipped</span></div>
</div>
<table>
<tr><th>ID</th><th>Scenario</th><th>Feature</th><th>Priority</th><th>Part A Case</th><th>Result</th><th>Duration</th></tr>
{rows}</table>
</main></body></html>
"""
    path.write_text(page, encoding="utf-8")


def count(results, status):
    return len([result for result in results if result["status"] == status])


def duration(seconds):
    if seconds < 60:
        return f"{seconds:.0f} s"
    return f"{int(seconds // 60)} min {int(seconds % 60)} s"


def scenario_row(result):
    status = result["status"]
    row = (
        f'<tr><td>{result["id"]}</td><td>{html.escape(result["name"])}</td><td>{result["feature"]}</td>'
        f'<td>{result["priority"]}</td><td>{result["part_a_case"]}</td>'
        f'<td><span class="status {status}">{ICONS[status]}</span></td><td>{duration(result["seconds"])}</td></tr>\n'
    )
    failure = result["failure"]
    if failure:
        picture = ""
        if failure["screenshot"]:
            # the picture is stored inside the page, so the report is one file
            data = base64.b64encode(failure["screenshot"].read_bytes()).decode()
            picture = f'<br><img src="data:image/png;base64,{data}" alt="Screen at failure">'
        row += (
            f'<tr class="failure"><td></td><td colspan="6"><b>Failed step:</b> {html.escape(failure["step"])}'
            f'<pre>{html.escape(failure["error"])}</pre>{picture}</td></tr>\n'
        )
    return row
