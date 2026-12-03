#!/usr/bin/env python3
"""Build docs/01-test-plan.docx from docs/01-test-plan.md + templates/Test-Plan-Template.docx.

The .md is the source of truth (CLAUDE.md, file formats rule 5). Run this after every
change to the .md, then open the .docx in Word once so the Table of Contents refreshes.

    python3 tools/build-test-plan-docx.py

Needs: python3 + lxml. Ends with a completeness check: every heading, paragraph,
list item and table cell of the .md must appear in the .docx, or the script fails.
"""
import copy
import re
import sys
import zipfile
from pathlib import Path

from lxml import etree

ROOT = Path(__file__).resolve().parent.parent
MD = ROOT / "docs/01-test-plan.md"
TEMPLATE = ROOT / "templates/Test-Plan-Template.docx"
OUT = ROOT / "docs/01-test-plan.docx"

WNS = "http://schemas.openxmlformats.org/wordprocessingml/2006/main"
W = "{%s}" % WNS
XML_SPACE = "{http://www.w3.org/XML/1998/namespace}space"

TEXT_WIDTH = 9000   # dxa; page 12240 - margins 2880 = 9360, minus the 360 body indent
TABLE_INDENT = 360  # aligns tables with the BodyText style indent
COMPANY = "Linea QA Portfolio"
BULLET_NUM_ID, DECIMAL_NUM_ID = "900", "901"  # added to numbering.xml below


def w(tag, **attrs):
    el = etree.Element(W + tag)
    for k, v in attrs.items():
        el.set(W + k, str(v))
    return el


def sub(parent, tag, **attrs):
    el = w(tag, **attrs)
    parent.append(el)
    return el


# ---------- inline markdown -> runs ----------
INLINE = re.compile(r"(\*\*.+?\*\*|`[^`]+`|\*[^*\s][^*]*\*)")


def strip_md(text):
    """Plain text of an inline-markdown string (used for headings and the completeness check)."""
    return re.sub(r"\*\*(.+?)\*\*|`([^`]+)`|\*([^*\s][^*]*)\*",
                  lambda m: m.group(1) or m.group(2) or m.group(3), text)


def add_runs(p, text, bold=False, italic=False):
    for part in INLINE.split(text):
        if not part:
            continue
        b, i, code = bold, italic, False
        if part.startswith("**") and part.endswith("**") and len(part) > 4:
            part, b = part[2:-2], True
        elif part.startswith("`") and part.endswith("`") and len(part) > 2:
            part, code = part[1:-1], True
        elif part.startswith("*") and part.endswith("*") and len(part) > 2:
            part, i = part[1:-1], True
        r = sub(p, "r")
        rpr = sub(r, "rPr")
        if code:
            sub(rpr, "rFonts", ascii="Courier New", hAnsi="Courier New", cs="Courier New")
        if b:
            sub(rpr, "b")
        if i:
            sub(rpr, "i")
        if code:
            sub(rpr, "sz", val=18)
        if len(rpr) == 0:
            r.remove(rpr)
        t = sub(r, "t")
        t.text = part
        t.set(XML_SPACE, "preserve")


def para(style, text="", num_id=None, bold=False, italic=False, keep_next=False, jc=None):
    p = w("p")
    ppr = sub(p, "pPr")
    sub(ppr, "pStyle", val=style)
    if keep_next:
        sub(ppr, "keepNext")
    if num_id:
        numpr = sub(ppr, "numPr")
        sub(numpr, "ilvl", val=0)
        sub(numpr, "numId", val=num_id)
    if jc:
        sub(ppr, "jc", val=jc)
    add_runs(p, text, bold, italic)
    return p


# ---------- tables (look copied from the template) ----------
def borders(parent, outer):
    b = sub(parent, "tblBorders")
    for side in ("top", "left", "bottom", "right"):
        sub(b, side, val="single", sz=outer, space=0, color="000000")
    for side in ("insideH", "insideV"):
        sub(b, side, val="single", sz=6, space=0, color="000000")


def col_widths(rows, total):
    """Each column gets room for its longest word (no mid-word breaks), the rest is
    shared in proportion to the longest text per column."""
    n = len(rows[0])
    cols = [[strip_md(r[c]) for r in rows] for c in range(n)]
    mins = [min(3600, max(900, max(len(x) for t in col for x in t.split() or [""]) * 115 + 300))
            for col in cols]
    weights = [min(max(len(t) for t in col), 60) or 1 for col in cols]
    extra = total - sum(mins)
    widths = [m + int(extra * x / sum(weights)) for m, x in zip(mins, weights)]
    widths[-1] += total - sum(widths)
    return widths


def cell(tr, width, text, header=False, shade=False, style="Tabletext", italic=False):
    tc = sub(tr, "tc")
    tcpr = sub(tc, "tcPr")
    sub(tcpr, "tcW", w=width, type="dxa")
    if header or shade:
        sub(tcpr, "shd", val="pct5", color="auto", fill="auto")
    tc.append(para(style, text, bold=header, italic=italic, jc="left"))


def table(rows, widths=None, indent=TABLE_INDENT, width=TEXT_WIDTH):
    """Grid table: first row = header (shaded, bold, repeats on each page)."""
    widths = widths or col_widths(rows, width)
    tbl = w("tbl")
    tblpr = sub(tbl, "tblPr")
    sub(tblpr, "tblW", w=sum(widths), type="dxa")
    if indent:
        sub(tblpr, "tblInd", w=indent, type="dxa")
    borders(tblpr, 12)
    sub(tblpr, "tblLayout", type="fixed")
    grid = sub(tbl, "tblGrid")
    for x in widths:
        sub(grid, "gridCol", w=x)
    for i, row in enumerate(rows):
        tr = sub(tbl, "tr")
        trpr = sub(tr, "trPr")
        sub(trpr, "cantSplit")
        if i == 0:
            sub(trpr, "tblHeader")
        for x, text in zip(widths, row):
            cell(tr, x, text, header=(i == 0))
    return tbl


def technique_table(rows):
    """Template's 5.2.x technique table: shaded label column (2160) + value column."""
    widths = [2160, TEXT_WIDTH - 2160]
    tbl = w("tbl")
    tblpr = sub(tbl, "tblPr")
    sub(tblpr, "tblW", w=TEXT_WIDTH, type="dxa")
    sub(tblpr, "tblInd", w=TABLE_INDENT, type="dxa")
    borders(tblpr, 12)
    sub(tblpr, "tblLayout", type="fixed")
    grid = sub(tbl, "tblGrid")
    for x in widths:
        sub(grid, "gridCol", w=x)
    for label, value in rows:
        tr = sub(tbl, "tr")
        sub(sub(tr, "trPr"), "cantSplit")
        label = strip_md(label)
        cell(tr, widths[0], label + ":", shade=True, style="BodyText1")
        cell(tr, widths[1], value, style="BodyText1")
    return tbl


# ---------- markdown -> blocks ----------
def split_row(line):
    return [c.strip() for c in line.strip().strip("|").split("|")]


def parse_md(lines):
    """Yield (kind, payload) blocks: heading, para, bullet, number, code, table, quote."""
    i = 0
    while i < len(lines):
        line = lines[i].rstrip("\n")
        s = line.strip()
        if not s or s == "---":
            i += 1
        elif s.startswith("```"):
            j = i + 1
            while not lines[j].strip().startswith("```"):
                j += 1
            yield "code", [l.rstrip("\n") for l in lines[i + 1:j]]
            i = j + 1
        elif s.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                r = split_row(lines[i])
                if not all(re.fullmatch(r":?-+:?", c) for c in r):
                    rows.append(r)
                i += 1
            yield "table", rows
        elif m := re.match(r"(#{1,3}) (.*)", s):
            yield "heading", (len(m.group(1)), m.group(2))
            i += 1
        elif s.startswith(">"):
            yield "quote", s.lstrip("> ").strip()
            i += 1
        elif m := re.match(r"- (.*)", s):
            yield "bullet", m.group(1)
            i += 1
        elif m := re.match(r"\d+\. (.*)", s):
            yield "number", m.group(1)
            i += 1
        else:
            yield "para", s
            i += 1


def heading_text(raw):
    return strip_md(re.sub(r"^\d+(\.\d+)*\.?\s+", "", raw)).strip()


# ---------- template surgery ----------
def set_text(p, text):
    """Replace a paragraph's visible text, keeping the first run's formatting."""
    runs = [r for r in p.iter(W + "r") if r.find(W + "t") is not None]
    first = runs[0]
    for r in runs[1:]:
        r.getparent().remove(r)
    for t in first.findall(W + "t")[1:]:
        first.remove(t)
    first.find(W + "t").text = text


def replace_in_part(xml, mapping):
    for old, new in mapping.items():
        old_x = old.replace("<", "&lt;").replace(">", "&gt;")
        if old_x not in xml:
            sys.exit(f"template changed: '{old}' not found")
        xml = xml.replace(old_x, new)
    return xml


def toc_paragraph():
    p = para("TOC1")
    for kind in ("begin", None, "separate", "text", "end"):
        r = sub(p, "r")
        if kind is None:
            it = sub(r, "instrText")
            it.text = ' TOC \\o "1-3" \\h \\z \\u '
            it.set(XML_SPACE, "preserve")
        elif kind == "text":
            sub(r, "t").text = "Open in Word and update the table of contents (F9)."
        else:
            sub(r, "fldChar", fldCharType=kind)
    return p


def add_list_numbering(xml):
    """Plain bullet + decimal lists (template lists are tied to the blue InfoBlue style)."""
    def abstract(aid, fmt, text, font):
        rfonts = f'<w:rPr><w:rFonts w:ascii="{font}" w:hAnsi="{font}" w:hint="default"/></w:rPr>' if font else ""
        return (f'<w:abstractNum w:abstractNumId="{aid}"><w:multiLevelType w:val="singleLevel"/>'
                f'<w:lvl w:ilvl="0"><w:start w:val="1"/><w:numFmt w:val="{fmt}"/><w:lvlText w:val="{text}"/>'
                f'<w:lvlJc w:val="left"/><w:pPr><w:ind w:left="720" w:hanging="360"/></w:pPr>{rfonts}</w:lvl></w:abstractNum>')
    abstracts = abstract(900, "bullet", "", "Symbol") + abstract(901, "decimal", "%1.", None)
    nums = (f'<w:num w:numId="{BULLET_NUM_ID}"><w:abstractNumId w:val="900"/></w:num>'
            f'<w:num w:numId="{DECIMAL_NUM_ID}"><w:abstractNumId w:val="901"/></w:num>')
    first_num = xml.index("<w:num ")  # abstractNums must come before nums
    xml = xml[:first_num] + abstracts + xml[first_num:]
    return xml.replace("</w:numbering>", nums + "</w:numbering>")


def build():
    lines = MD.read_text(encoding="utf-8").splitlines()
    blocks = list(parse_md(lines))

    # Cover meta table (first md table) + Revision History table + TOC are not body content.
    meta = blocks[0][1]
    meta_cells = {strip_md(c) for r in meta for c in r}
    status = next(c for c in meta_cells if c.startswith("Status:"))
    doc_id = next(c for c in meta_cells if c.startswith("Document ID:"))
    version = re.search(r"Version: (\S+)", " ".join(meta_cells)).group(1)
    date = re.search(r"Date: (\S+)", " ".join(meta_cells)).group(1)

    zin = zipfile.ZipFile(TEMPLATE)
    parts = {n: zin.read(n) for n in zin.namelist()}

    doc = etree.fromstring(parts["word/document.xml"])
    body = doc.find(W + "body")
    children = list(body)

    def find_style(style, start=0):
        for idx in range(start, len(children)):
            st = children[idx].find(f"{W}pPr/{W}pStyle")
            if st is not None and st.get(W + "val") == style:
                return idx
        sys.exit(f"template changed: no {style} paragraph")

    # Cover page
    set_text(children[find_style("Project")], "Linea Jewelry")
    title_idx = find_style("Title")
    set_text(children[title_idx], "Master Test Plan")
    set_text(children[find_style("Title", title_idx + 1)], f"Version {version}")

    # Revision History: replace the template table with the md one
    rev_idx = next(i for i, b in enumerate(blocks) if b == ("heading", (2, "Revision History")))
    rev_rows = blocks[rev_idx + 1][1]
    old_rev = next(c for c in children if c.tag == W + "tbl")
    rev_tbl = table(rev_rows, widths=[1600, 1000, 4560, 2200], indent=0, width=9360)
    body.replace(old_rev, rev_tbl)

    # TOC: one fresh field paragraph instead of the template's stale entries
    children = list(body)
    toc_first = find_style("TOC1")
    main_idx = find_style("MainTitle")
    for el in children[toc_first:main_idx]:
        body.remove(el)
    body.insert(toc_first, toc_paragraph())

    # MainTitle: drop the old TOC field end, keep the page break + TITLE field
    children = list(body)
    main_idx = find_style("MainTitle")
    main = children[main_idx]
    for r in main.findall(W + "r"):
        if r.find(W + "fldChar") is not None:
            main.remove(r)
    for t in main.iter(W + "t"):
        t.text = ""
    next(main.iter(W + "t")).text = "Master Test Plan"  # TITLE field result

    # Remove the template body (guidance text) up to the final sectPr
    for el in children[main_idx + 1:]:
        if el.tag != W + "sectPr":
            body.remove(el)
    sect = body.find(W + "sectPr")

    def emit(el):
        sect.addprevious(el)

    # Document note right under the main title: md block quote + document ID + status
    emit(para("BodyText", f"{doc_id} · {status}", italic=True))

    risk_captions = iter(["Risks", "Dependencies", "Assumptions", "Constraints"])
    h1 = ""
    skip_until_h1 = False
    for kind, data in blocks[1:]:
        if kind == "heading":
            level, raw = data
            if level == 1 and raw.startswith("Linea Jewelry"):
                continue  # already the MainTitle
            if level == 2 and raw in ("Revision History", "Table of Contents"):
                skip_until_h1 = True
                continue
            skip_until_h1 = False
            if level == 1:
                h1 = raw
            emit(para(f"Heading{level}", heading_text(raw)))
        elif skip_until_h1:
            continue
        elif kind == "quote":
            emit(para("BodyText", data, italic=True))
        elif kind == "para":
            emit(para("BodyText", data))
        elif kind == "bullet":
            emit(para("BodyText", data, num_id=BULLET_NUM_ID))
        elif kind == "number":
            emit(para("BodyText", data, num_id=DECIMAL_NUM_ID))
        elif kind == "code":
            for l in data:
                p = para("PlainText", l)
                p.find(W + "pPr").append(w("ind", left=TABLE_INDENT))
                for r in p.iter(W + "r"):  # 8 pt so the 80-char diagram lines do not wrap
                    rpr = w("rPr")
                    sub(rpr, "sz", val=16)
                    r.insert(0, rpr)
                emit(p)
            emit(para("BodyText"))
        elif kind == "table":
            if h1.startswith("12."):
                emit(para("BodyText", next(risk_captions), bold=True, keep_next=True))
            if data[0] == ["", ""]:
                emit(technique_table(data[1:]))
            else:
                emit(table(data))
            emit(para("BodyText"))  # spacing after table, as in the template

    parts["word/document.xml"] = etree.tostring(doc, xml_declaration=True, encoding="UTF-8", standalone=True)

    # Headers / footers / properties
    parts["word/header1.xml"] = re.sub(
        r"&lt;</w:t>(.*?)<w:t>LINEA</w:t>(.*?)<w:t>&gt;</w:t>",
        rf"</w:t>\1<w:t>{COMPANY}</w:t>\2<w:t></w:t>",
        parts["word/header1.xml"].decode(), count=1, flags=re.S).encode()
    parts["word/header2.xml"] = replace_in_part(parts["word/header2.xml"].decode(), {
        "<Project Name>": "Linea Jewelry",
        "<1.0>": version,
        "<Iteration/ Master>": "Master",
        "<dd/mmm/yy>": date,
        "<document identifier>": doc_id.replace("Document ID: ", ""),
    }).encode()
    parts["word/footer2.xml"] = replace_in_part(parts["word/footer2.xml"].decode(), {
        "Confidential": "Public",
        "<Company Name>": COMPANY,
    }).encode()
    parts["docProps/core.xml"] = replace_in_part(parts["docProps/core.xml"].decode(), {
        "<Iteration/ Master> Test Plan": "Master Test Plan",
        "<Project Name>": "Linea Jewelry",
    }).encode()
    parts["docProps/core.xml"] = re.sub(  # no personal names in a public repo
        rb"<(dc:creator|cp:lastModifiedBy)>[^<]*<", rb"<\1><", parts["docProps/core.xml"])
    parts["docProps/app.xml"] = replace_in_part(parts["docProps/app.xml"].decode(), {
        "<Iteration/ Master> Test Plan": "Master Test Plan",
        "<Company Name>": COMPANY,
    }).encode()
    parts["word/numbering.xml"] = add_list_numbering(parts["word/numbering.xml"].decode()).encode()
    settings = parts["word/settings.xml"].decode()
    if "w:updateFields" not in settings:  # Word refreshes the TOC on open
        settings = re.sub(r"(<w:settings[^>]*>)", r'\1<w:updateFields w:val="true"/>', settings, count=1)
    parts["word/settings.xml"] = settings.encode()

    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as zout:
        for info in zin.infolist():
            if not info.filename.endswith("/"):
                zout.writestr(info.filename, parts[info.filename])

    check(blocks, parts)


# ---------- completeness check ----------
def norm(s):
    return re.sub(r"\s+", " ", s).strip()


def check(blocks, parts):
    def text_of(xml):
        root = etree.fromstring(xml)
        return "\n".join(norm("".join(p.itertext())) for p in root.iter(W + "p"))

    doc_text = text_of(parts["word/document.xml"])
    all_text = doc_text + "\n" + "\n".join(
        text_of(parts[n]) for n in parts if re.match(r"word/(header|footer)\d\.xml", n))

    units, counts = [], {"heading": 0, "table": 0, "row": 0, "list": 0, "para": 0}
    for kind, data in blocks:
        if kind == "table":
            counts["table"] += 1
            counts["row"] += len(data)
            units += [c for r in data for c in r if c]
        elif kind == "heading":
            counts["heading"] += 1
            if data[1] != "Table of Contents":
                units.append(heading_text(data[1]))
        elif kind == "code":
            units += [l for l in data if l.strip()]
        elif kind == "number" and data.startswith("Introduction ·"):
            continue  # the md TOC line is replaced by Word's real TOC field
        elif kind in ("bullet", "number"):
            counts["list"] += 1
            units.append(data)
        else:
            counts["para"] += 1
            units.append(data)

    # Cover meta-table cells are spread over cover, header and note: check the key values
    missing = []
    for u in units:
        plain = norm(strip_md(u))
        if plain.startswith("Linea Jewelry —") or plain in ("Linea Jewelry", "Master Test Plan"):
            continue
        if plain.startswith("Version: ") or plain.startswith("Date: "):
            plain = plain.split(": ", 1)[1]
        if plain.startswith("Document ID: "):
            plain = plain.split(": ", 1)[1].split(" ·")[0]
        target = all_text if u in [c for r in blocks[0][1] for c in r] else doc_text
        if plain not in target:
            missing.append(plain)

    # Strict structure check: every md table (minus the cover meta table) vs the docx
    # tables in order, cell by cell; heading counts per level.
    root = etree.fromstring(parts["word/document.xml"])
    out_tables = root.findall(f".//{W}tbl")
    md_tables = [d for k, d in blocks if k == "table"][1:]
    errors = []
    if len(out_tables) != len(md_tables):
        errors.append(f"table count: md {len(md_tables)} vs docx {len(out_tables)}")
    for n, (md_t, tbl) in enumerate(zip(md_tables, out_tables), 1):
        technique = md_t[0] == ["", ""]
        want = md_t[1:] if technique else md_t
        got = [[norm("".join(tc.itertext())) for tc in tr.findall(W + "tc")] for tr in tbl.findall(W + "tr")]
        for r, (wr, gr) in enumerate(zip(want, got)):
            wr = [norm(strip_md(c)) + (":" if technique and i == 0 else "") for i, c in enumerate(wr)]
            if wr != gr:
                errors.append(f"table {n} row {r}: {wr} != {gr}")
        if len(want) != len(got):
            errors.append(f"table {n}: md {len(want)} rows vs docx {len(got)}")
    skip = ("Revision History", "Table of Contents")
    md_h = [d[0] for k, d in blocks if k == "heading"
            and d[1] not in skip and not d[1].startswith("Linea Jewelry")]
    for level in (1, 2, 3):
        got = sum(1 for st in root.iter(W + "pStyle") if st.get(W + "val") == f"Heading{level}")
        if got != md_h.count(level):
            errors.append(f"Heading{level}: md {md_h.count(level)} vs docx {got}")

    print(f"md: {counts['heading']} headings, {counts['table']} tables ({counts['row']} rows), "
          f"{counts['list']} list items, {counts['para']} paragraphs")
    print(f"docx: {len(out_tables)} tables, H1/H2/H3 = "
          + "/".join(str(md_h.count(l)) for l in (1, 2, 3)))
    print(f"checked {len(units)} text units, missing: {len(missing)}; structure errors: {len(errors)}")
    for m in missing:
        print("  MISSING:", m)
    for e in errors:
        print("  ERROR:", e)
    if missing or errors:
        sys.exit(1)


def check_file(path):
    """Re-run the check on a saved .docx (e.g. after Word refreshed the TOC)."""
    z = zipfile.ZipFile(path)
    check(list(parse_md(MD.read_text(encoding="utf-8").splitlines())),
          {n: z.read(n) for n in z.namelist()})


if __name__ == "__main__":
    if sys.argv[1:2] == ["--check"]:  # python3 tools/build-test-plan-docx.py --check
        check_file(OUT)
    else:
        build()
        print(f"wrote {OUT.relative_to(ROOT)}")
