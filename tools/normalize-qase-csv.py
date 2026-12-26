#!/usr/bin/env python3
"""Pad short rows of a Qase repository CSV export to the header width.

Why: Qase writes suite-only rows (suite_without_cases=1) with 2 fewer fields
than the header (drops trailing `parameters,is_muted`). GitHub's CSV preview
refuses to render a file whose rows differ in column count.
Only appends commas at the end of short records; every other byte (quoting,
escapes, line endings) stays exactly as Qase wrote it.

Usage: python3 tools/normalize-qase-csv.py evidence/qase-export/<module>_qase-export.csv [...]
"""
import csv
import sys

for path in sys.argv[1:]:
    with open(path, newline="", encoding="utf-8") as f:
        lines = f.readlines()
    reader = csv.reader(iter(lines))
    width = len(next(reader))
    padded = 0
    for row in reader:
        if len(row) > width:
            sys.exit(f"{path}: record ending line {reader.line_num} has {len(row)} > {width} fields, fix in Qase")
        if len(row) < width:
            last = reader.line_num - 1  # index of the record's last physical line
            body = lines[last].rstrip("\r\n")
            lines[last] = body + "," * (width - len(row)) + lines[last][len(body):]
            padded += 1
    with open(path, "w", newline="", encoding="utf-8") as f:
        f.writelines(lines)
    # Self-check: every record must now match the header width.
    with open(path, newline="", encoding="utf-8") as f:
        assert all(len(r) == width for r in csv.reader(f)), f"{path}: still uneven"
    print(f"{path}: {padded} row(s) padded to {width} columns")
