#!/usr/bin/env python3
"""Translate Vietnamese tester notes in Qase run exports to English (decision 19/12, Thong).

Why: the intern sometimes writes the Actual / step notes in Vietnamese while running
in Qase, but the repo is a public English portfolio. Qase stays the source of truth
(raw exports in the gitignored qase-export/ are never touched); this script only
rewrites the committed copies in evidence/qase-export/ using a reviewed glossary
(tools/data/qase-notes-glossary.csv, columns vi,en). Matching is exact, per note line
("1. <note>"), so nothing is guessed. A Vietnamese note that is not in the glossary
stops the script: add it to the glossary (Mentor translates, intern reviews), then rerun.
UI strings inside quotes stay Vietnamese on purpose (they are what the app shows).

Usage: python3 tools/translate-qase-notes.py evidence/qase-export/<file>_qase-export.csv [...]
"""
import csv, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
GLOSSARY = ROOT / "tools" / "data" / "qase-notes-glossary.csv"
VI = re.compile(r"[ăâđêôơưàáạảãầấậẩẫằắặẳẵèéẹẻẽềếệểễìíịỉĩòóọỏõồốộổỗờớợởỡùúụủũừứựửữỳýỵỷỹ]", re.I)
FIELDS = ("comment", "steps_comments")


def is_vietnamese(note):
    return bool(VI.search(re.sub(r"'[^']*'|\"[^\"]*\"", "", note)))


def main(paths):
    with open(GLOSSARY, newline="", encoding="utf-8") as f:
        table = {r["vi"]: r["en"] for r in csv.DictReader(f)}
    missing = set()
    for path in paths:
        with open(path, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            header, rows = reader.fieldnames, list(reader)
        changed = 0
        for row in rows:
            for k in FIELDS:
                if not row.get(k):
                    continue
                out = []
                for line in row[k].split("\n"):
                    m = re.match(r"^(\d+\.\s*)?(.*?)(\s*)$", line, re.S)
                    prefix, note, tail = m.group(1) or "", m.group(2), m.group(3)
                    if note and is_vietnamese(note):
                        if note in table:
                            line = prefix + table[note] + tail
                            changed += 1
                        else:
                            missing.add(note)
                    out.append(line)
                row[k] = "\n".join(out)
        with open(path, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=header, lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
        print(f"{path}: {changed} note(s) translated")
    if missing:
        print("\nNot in the glossary (add them, then rerun):")
        for n in sorted(missing):
            print(" -", n)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
