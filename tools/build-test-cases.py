#!/usr/bin/env python3
"""Turn the raw Qase exports into CSV files that are easy to read on GitHub.

Reads (never changes):  evidence/qase-export/*_qase-export.csv, tools/data/case-defect-links.csv
Writes:                 test-cases/<module>_cases.csv   one row per step
                        test-cases/regression_cases.csv cases of the regression suites
                        test-cases/test-results.csv     last result of each case in each run

GitHub ignores line breaks inside a CSV cell, so a cell with "1. ... 2. ... 3. ..." is hard
to read. Here every step has its own row, and so does every sentence of the preconditions
(Step = "Setup"). Case details are written on the first row of a case only; the Case ID is
on every row, so the file can still be filtered.

Re-run after any new export:  python3 tools/build-test-cases.py
"""
import csv
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RAW = ROOT / "evidence" / "qase-export"
OUT = ROOT / "test-cases"

TECHNIQUES = {
    "tech-ep": "Equivalence partitioning",
    "tech-bva": "Boundary value analysis",
    "tech-dt": "Decision table",
    "tech-st": "State transition",
    "tech-uc": "Use case",
    "tech-error-guessing": "Error guessing",
    "tech-eg": "Error guessing",
    "tech-data": "Data check",
}
COLUMNS = ["Case ID", "Title", "Requirement", "Technique", "Priority", "Type",
           "Step", "Action", "Test data", "Expected result"]


def read(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def write(path, columns, rows):
    with open(path, "w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=columns, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    print(f"{path.relative_to(ROOT)}: {len(rows)} rows")


def decode(text):
    r"""Qase writes some letters as \u1ea5 and escapes quotes and slashes in step text."""
    text = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), text or "")
    return text.replace('\\"', '"').replace("\\/", "/").replace("\\n", " ")


def clean(text):
    """Remove Markdown and HTML marks that Qase adds, and join the lines (spaces are test data: keep them)."""
    text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text or "")
    text = re.sub(r"<br\s*/?>", " ", text).replace("**", "").replace("\\_", "_")
    return re.sub(r"\s*\n\s*", " ", text).strip()


def numbered(text, quoted):
    """'1. "a"\n2. "b"' -> {1: 'a', 2: 'b'}; a step may hold several lines."""
    parts = re.split(r"^(\d+)\. ?", text or "", flags=re.M)[1:]
    out = {}
    for number, body in zip(parts[::2], parts[1::2]):
        body = body.strip()
        if quoted and body.startswith('"') and body.endswith('"'):
            body = body[1:-1]
        out[int(number)] = clean(decode(body) if quoted else body)
    return out


def sentences(text):
    text = clean(decode(text))
    return [s for s in re.split(r"(?<=\.)\s+(?=[A-Z{'\"]|qa_)", text) if s]


def case_rows(case):
    tags = [t.strip() for t in case["tags"].split(",")]
    techniques = dict.fromkeys(TECHNIQUES[t] for t in tags if t in TECHNIQUES)
    actions = numbered(case["steps_actions"], True)
    data = numbered(case["steps_data"], True)
    expected = numbered(case["steps_result"], True)
    assert actions and set(data) | set(expected) <= set(actions), f"LINEA-{case['v2.id']}: steps do not match"
    rows = [{"Step": "Setup", "Action": s} for s in sentences(case["preconditions"])]
    rows += [{"Step": n, "Action": actions[n], "Test data": data.get(n, ""),
              "Expected result": expected.get(n, "")} for n in actions]
    rows[0].update({
        "Title": clean(case["title"]),
        "Requirement": ", ".join(t for t in tags if re.match(r"(US|LQ|BR)-", t)),
        "Technique": ", ".join(techniques),
        "Priority": case["priority"].capitalize(),
        "Type": case["behavior"].capitalize(),
    })
    for r in rows:
        r["Case ID"] = f"LINEA-{case['v2.id']}"
    return rows


def build_cases():
    regression, total = [], 0
    for path in sorted(RAW.glob("*_qase-export.csv")):
        if "_run" in path.name:
            continue
        cases = [c for c in read(path) if c["v2.id"]]
        total += len(cases)
        rows = [r for c in cases for r in case_rows(c)]
        name = path.name.replace("_qase-export.csv", "")
        if "regression" in name:
            regression += rows
        else:
            write(OUT / f"{name}_cases.csv", COLUMNS, rows)
    write(OUT / "regression_cases.csv", COLUMNS, regression)
    print(f"{total} test cases")


def actual_result(row):
    """The tester's comment, or the notes of the failed steps when the comment only points to them."""
    comment = re.sub(r"^Actual: ", "", clean(row["comment"]))
    comment = re.sub(r"^See [^.]*?step [\d, and]+\.?\s*|^Step 1 passed, but step 2 failed$", "", comment)
    if re.fullmatch(r'"[^"]*"', comment):
        comment = comment[1:-1]
    if comment:
        return comment
    notes, status = numbered(row["steps_comments"], False), numbered(row["steps_status"], False)
    failed = [n for n in notes if status.get(n) == "Failed" and notes[n]]
    return " / ".join(f"Step {n}: {notes[n]}" for n in failed)


def build_results():
    bugs = {}
    for link in read(ROOT / "tools" / "data" / "case-defect-links.csv"):
        bugs.setdefault(link["case_id"], []).append(link["jira_bug"])
    last = {}
    for path in RAW.glob("*_run*_qase-export.csv"):
        run = int(re.search(r"_run(\d+)_", path.name)[1])
        for r in read(path):
            key = (run, int(r["case_id"]))
            if r["status"] != "Retest" and (key not in last or r["finish_time"] >= last[key]["finish_time"]):
                last[key] = r
    rows = []
    for (run, case), r in sorted(last.items()):
        failed = r["status"] == "Failed"
        rows.append({
            "Run": f"Run {run}", "Date": r["finish_time"][:10], "Case ID": f"LINEA-{case}",
            "Title": clean(r["title"]), "Result": r["status"],
            "Actual result (if failed)": actual_result(r) if failed else "",
            "Bug": ", ".join(bugs.get(str(case), [])) if failed else "",
        })
    write(OUT / "test-results.csv", list(rows[0]), rows)


if __name__ == "__main__":
    build_cases()
    build_results()
