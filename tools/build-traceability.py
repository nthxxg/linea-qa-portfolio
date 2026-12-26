#!/usr/bin/env python3
"""Build the traceability matrices (LQ-43) from the Qase exports in evidence/qase-export/.

Forward  (requirement -> test): test-cases/traceability.csv
         one row per acceptance criterion: cases, last result, bugs, Covered.
Backward (bug -> source):        test-cases/bugs-to-cases.csv
         one row per Jira bug: severity, status, and which case, run, charter or API request found it.

Inputs (all already in the repo, never edited by hand):
  evidence/qase-export/<module>_qase-export.csv        Qase repository export (tags = AC ids)
  evidence/qase-export/<module>_run<n>_qase-export.csv Qase run exports (last result per case)
  tools/data/case-defect-links.csv                     case -> Jira bug links (copied from Qase defects)
  bug-reports/jira-export_S<n>.csv                     newest Jira export: title, severity, status

Re-run after any new export:  python3 tools/build-traceability.py
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TC = ROOT / "test-cases"
RAW = ROOT / "evidence" / "qase-export"
LINKS = ROOT / "tools" / "data" / "case-defect-links.csv"

# Acceptance criteria per story (source: docs/stories/M1-auth.md, Jira stories LQ-31/33/34/45/54/80/99).
MODULES = {
    "M1-auth": {
        "US-M1-01": ["AC1", "AC2", "AC3", "AC4", "AC5", "AC6"],
        "US-M1-02": ["AC1", "AC2", "AC3", "AC3b", "AC4", "AC5", "AC6", "AC7", "AC8"],
        "US-M1-03": ["AC1", "AC2", "AC3", "AC4", "AC5"],
    },
    "M5-cart": {
        "LQ-31": ["AC1", "AC2", "AC3", "AC4", "AC5", "AC6", "AC7"],
        "LQ-33": ["AC1", "AC2", "AC3", "AC4", "AC5", "AC6", "AC7"],
        "LQ-34": ["AC1", "AC2", "AC3", "AC4", "AC5", "AC6", "AC7"],
    },
    "M6-checkout": {"LQ-45": ["AC1", "AC2", "AC3", "AC4", "AC5", "AC6", "AC7"]},
    "M8-voucher": {"LQ-54": ["AC1", "AC2", "AC3", "AC4", "AC5", "AC6", "AC7"]},
    "M9-order": {"LQ-80": ["AC1", "AC2", "AC3", "AC4", "AC5", "AC6", "AC7"]},
    "M10-return": {"LQ-99": ["AC1", "AC2", "AC3", "AC4", "AC5", "AC6", "AC7", "AC8"]},
}
# Known reason an AC has no case (shown in the Note column).
AC_NOTES = {
    "LQ-31-AC7": "API case: the UI always preselects a variant, so only the server rule can be tested",
}


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def last_results(module):
    """case id -> (status, run file) using the latest finish_time across all runs.

    Regression runs (S3 Run #6, S4 Run #9) hold cases of every module, so they are read too.
    """
    res = {}
    files = list(RAW.glob(f"{module}_run*_qase-export.csv")) + list(RAW.glob("S*-regression_run*_qase-export.csv"))
    for f in sorted(files):
        run = re.search(r"_run(\d+)_", f.name).group(1)
        for r in read(f):
            cid, t = r["case_id"], r["finish_time"]
            if r["status"] in ("Retest", "Skipped"):  # not a result
                continue
            if cid not in res or t >= res[cid][2]:
                res[cid] = (r["status"], f"Run #{run}", t)
    return res


def links():
    out = {}
    for r in read(LINKS):
        out.setdefault(r["case_id"], []).append(r["jira_bug"])
    return out


def build_module(module, stories, case_bugs):
    cases = [r for r in read(RAW / f"{module}_qase-export.csv") if r.get("v2.id")]
    # Regression cases kept in their own suite still trace to an AC of this module (e.g. LINEA-248).
    own = tuple(f"{st}-AC" for st in stories)
    for f in sorted(RAW.glob("S*-regression_qase-export.csv")):
        cases += [r for r in read(f) if r.get("v2.id")
                  and any(t.strip().startswith(own) for t in r["tags"].split(","))]
    results = last_results(module)
    rows, ac_ids = [], set()
    for story, acs in stories.items():
        for ac in acs:
            key = f"{story}-{ac}"
            ac_ids.add(key)
            hit = [c for c in cases if key in [t.strip() for t in c["tags"].split(",")]]
            ids = [c["v2.id"] for c in hit]
            st = [results[i][0] if i in results else "Not run" for i in ids]
            bugs = sorted({b for i in ids for b in case_bugs.get(i, [])}, key=lambda b: int(b[3:]))
            if not ids:
                verdict = "Not covered"
            elif "Failed" in st:
                verdict = "Failed"
            elif all(s == "Not run" for s in st):
                verdict = "Designed, not run"
            elif "Not run" in st:
                verdict = "Passed (partly run)"
            else:
                verdict = "Passed"
            rows.append({
                "Module": module, "Story": story,
                "AC": ac,
                "Covered": "Yes" if ids else "No",
                "Cases": " ".join(f"LINEA-{i}" for i in ids),
                "Case count": len(ids),
                "Run": " ".join(sorted({results[i][1] for i in ids if i in results})),
                "Passed": st.count("Passed"),
                "Failed": st.count("Failed"),
                "Not run": st.count("Not run"),
                "AC result": verdict,
                "Bugs": " ".join(bugs),
                "Note": AC_NOTES.get(key, ""),
            })
    # Cases that trace to a business rule only (no AC tag).
    for c in cases:
        tags = [t.strip() for t in c["tags"].split(",")]
        if not any(t in ac_ids for t in tags):
            i = c["v2.id"]
            s = results[i][0] if i in results else "Not run"
            rows.append({
                "Module": module, "Story": "(no AC tag)",
                "AC": next((t for t in tags if t.startswith("BR-")), ""),
                "Covered": "Yes", "Cases": f"LINEA-{i}", "Case count": 1,
                "Run": results[i][1] if i in results else "",
                "Passed": int(s == "Passed"), "Failed": int(s == "Failed"), "Not run": int(s == "Not run"),
                "AC result": s if s != "Not run" else "Designed, not run",
                "Bugs": " ".join(case_bugs.get(i, [])),
                "Note": "Traces to a business rule, not an AC",
            })
    acs = [r for r in rows if r["Story"] != "(no AC tag)"]
    cov = sum(r["Covered"] == "Yes" for r in acs)
    run = sum(r["AC result"] in ("Passed", "Failed", "Passed (partly run)") for r in acs)
    print(f"{module}: {len(cases)} cases, AC {cov}/{len(acs)} covered, {run}/{len(acs)} AC executed, "
          f"{sum(r['AC result'] == 'Failed' for r in acs)} AC failed")
    return rows


# Bugs found outside a Qase test case (charter, checklist, API request).
OTHER_SOURCES = {
    "LQ-32": ("M5-cart", "Exploratory charter M5 (07/12)"),
    "LQ-39": ("M1-auth", "GUI checklist (LQ-20)"),
    "LQ-40": ("M1-auth", "GUI checklist (LQ-20)"),
    "LQ-41": ("GUI", "GUI checklist (LQ-20)"),
    "LQ-49": ("Admin product", "Exploratory charter #2 M6 (13/12)"),
    "LQ-50": ("Admin product", "Exploratory charter #2 M6 (13/12)"),
    "LQ-51": ("Orders", "Exploratory charter #2 M6 (13/12)"),
    "LQ-52": ("Product", "Exploratory charter #2 M6 (13/12)"),
    "LQ-58": ("M8-voucher", "Exploratory charter M8 (14/12)"),
    "LQ-59": ("M8-voucher", "Found during Run #5 (admin page)"),
    "LQ-61": ("M6-checkout", "Postman Checkout O01 (LQ-42)"),
    "LQ-62": ("M6-checkout", "Postman Checkout O02 (LQ-42)"),
    "LQ-63": ("M8-voucher", "Postman Voucher V08-V09 (LQ-42)"),
    "LQ-64": ("M8-voucher", "Postman Voucher V10 (LQ-42)"),
    "LQ-75": ("M9-order", "Exploratory charter M9 (20/12)"),
    "LQ-77": ("M9-order", "Exploratory charter M9 (20/12)"),
    "LQ-90": ("M10-return", "Exploratory charter M10 (22/12)"),
    "LQ-91": ("M10-return", "Exploratory charter M10 (22/12)"),
    "LQ-92": ("M10-return", "Exploratory charter M10 (22/12)"),
    "LQ-93": ("M10-return", "Exploratory charter M10 (22/12)"),
    "LQ-94": ("M10-return", "Exploratory charter M10 (22/12)"),
    "LQ-95": ("M10-return", "Exploratory charter M10 (22/12)"),
    "LQ-96": ("M10-return", "Exploratory charter M10 (22/12)"),
    "LQ-97": ("M10-return", "Exploratory charter M10 (22/12)"),
    "LQ-98": ("M10-return", "Exploratory charter M10 (22/12)"),
    "LQ-65": ("M5-cart", "Retest of the LQ-35 fix (17/12)"),
    "LQ-66": ("M6-checkout", "Retest of the LQ-35 fix (18/12)"),
    "LQ-72": ("M8-voucher", "Found during Run #6 (19/12)"),
    "LQ-73": ("M1-auth", "Account lock check in Run #6 (19/12)"),
    "LQ-101": ("M10-return", "Retest of the LQ-90 fix (24/12)"),
    "LQ-102": ("M10-return", "Retest of the LQ-90 fix (24/12)"),
    "LQ-103": ("M3-product", "Performance smoke LQ-85 (25/12)"),
    "LQ-104": ("M3-product", "Performance smoke LQ-85 (25/12)"),
    "LQ-105": ("M3-product", "Accessibility smoke LQ-85 (25/12)"),
    "LQ-106": ("GUI", "Accessibility smoke LQ-85 (25/12)"),
    "LQ-107": ("M3-product", "Performance smoke LQ-85 (25/12)"),
    "LQ-108": ("M3-product", "Retest of the LQ-103 fix (25/12)"),
    "LQ-109": ("M3-product", "Retest of the LQ-103 fix (25/12)"),
}


def write(path, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator="\n")
        w.writeheader()
        w.writerows(rows)


def jira_bugs():
    """Bug key -> title, severity (label sev-*) and status, from the newest Jira export."""
    newest = sorted((ROOT / "bug-reports").glob("jira-export_S*.csv"))[-1]
    with open(newest, encoding="utf-8-sig", newline="") as f:
        header, *rows = csv.reader(f)
    out = {}
    for r in rows:
        severity = [v[4:].capitalize() for h, v in zip(header, r) if h == "Labels" and v.startswith("sev-")]
        out[r[header.index("Issue key")]] = {
            "Title": r[header.index("Summary")],
            "Severity": severity[0] if severity else "",
            "Status": "Fixed" if r[header.index("Status")] == "Done" else "Open",
        }
    return out


def build_defects():
    by_bug, jira = {}, jira_bugs()
    for r in read(LINKS):
        by_bug.setdefault(r["jira_bug"], []).append(r)
    known = set(by_bug) | set(OTHER_SOURCES)
    assert known == set(jira), f"bugs without a source or not in Jira: {known ^ set(jira)}"
    rows = []
    for bug in sorted(known, key=lambda b: int(b[3:])):
        cases = by_bug.get(bug, [])
        found = OTHER_SOURCES.get(bug, ("", ""))
        rows.append({
            "Bug": bug,
            **jira[bug],
            "Found by": found[1] or "; ".join(sorted({c["source"] for c in cases})),
            "Test cases": " ".join(f"LINEA-{c['case_id']}" for c in cases) or "None",
        })
    write(TC / "bugs-to-cases.csv", rows)
    print(f"bugs: {len(rows)}, {sum(r['Test cases'] == 'None' for r in rows)} with no test case")


if __name__ == "__main__":
    cb = links()
    write(TC / "traceability.csv", [row for m, s in MODULES.items() for row in build_module(m, s, cb)])
    build_defects()
