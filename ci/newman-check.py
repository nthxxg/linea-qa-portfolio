#!/usr/bin/env python3
"""LQ-86: compare the Newman results with the list of known open bugs.

The collections are red by design while their bugs are open (D45), so a plain
red/green says nothing. This script answers: did anything NEW break?

Exit 1 (job red):  a new failure, a request that did not run, a missing report,
                   or a line in the known list that matches no check.
Exit 0 (job green): only known failures. A known failure that now passes is
                   shown as "maybe fixed": retest it, then delete its line.

Usage: newman-check.py newman/results/*.json
"""
import csv, json, os, sys
from pathlib import Path

KNOWN = Path(__file__).resolve().parent / "newman-known-failures.csv"
EXPECTED = ["Linea API – Cart", "Linea API – Checkout", "Linea API – Voucher"]

known = {(r["collection"], r["request"], r["test"]): r["jira"]
         for r in csv.DictReader(KNOWN.open(encoding="utf-8"))}
problems, still_open, rows, results = [], [], [], {}

for path in sys.argv[1:]:
    try:
        report = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError) as e:
        problems.append(f"Report cannot be read: {path} ({e})")
        continue
    name = report["collection"]["info"]["name"]
    run = report["run"]
    ran = {e["item"]["name"] for e in run["executions"] if e.get("response")}
    for item in report["collection"]["item"]:
        if item["name"] not in ran:
            problems.append(f"No response: {name} / {item['name']}")
    passed = failed = 0
    for e in run["executions"]:
        for a in e.get("assertions") or []:
            key = (name, e["item"]["name"], a["assertion"])
            ok = not a.get("error")
            results[key] = ok
            passed, failed = passed + ok, failed + (not ok)
            if not ok and key in known:
                still_open.append((known[key], *key[1:]))
            elif not ok:
                problems.append(f"New failure: {' / '.join(key)}: {a['error'].get('message', '')}")
    # Script and connection errors are not assertions, so Newman lists them only here
    for f in run["failures"]:
        if f["error"].get("name") != "AssertionError" and not f.get("at", "").startswith("assertion:"):
            problems.append(f"Error: {name} / {(f.get('source') or {}).get('name')}: {f['error'].get('message')}")
    rows.append((name, len(ran), passed, failed))

for name in EXPECTED:
    if name not in [r[0] for r in rows]:
        problems.append(f"Collection did not run: {name}")
fixed = [(jira, *key[1:]) for key, jira in known.items() if results.get(key) is True]
problems += [f"Known list is out of date, check not found: {' / '.join(k)}" for k in known if k not in results]

out = ["## API tests (Newman)", "", "| Collection | Requests | Passed | Failed |", "|---|---|---|---|"]
out += [f"| {n} | {q} | {p} | {f} |" for n, q, p, f in rows]
out += ["", f"**{'❌ Needs a look' if problems else '✅ Nothing new is broken'}**"]
for title, lines in [
    ("New problems", problems),
    ("Known open bugs, still failing", [" / ".join(x) for x in still_open]),
    ("Maybe fixed: retest, then delete the line", [" / ".join(x) for x in fixed]),
]:
    if lines:
        out += ["", f"### {title} ({len(lines)})", ""] + [f"- {x}" for x in lines]
text = "\n".join(out) + "\n"
print(text)
if os.environ.get("GITHUB_STEP_SUMMARY"):
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as f:
        f.write(text)
sys.exit(1 if problems else 0)
