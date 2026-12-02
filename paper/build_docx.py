"""Build the manuscript .docx from paper/manuscript_*.md, using the Task 5 manuscript as the formatting
template (page setup, styles, numbering, footer with page numbers).

    python paper/build_docx.py --src paper/manuscript_en.md --template task5.docx --out Manuscript.docx

Mini-markup: '# ' title, '## '/'### ' headings, '@authors:', '@affiliation:', '@keywords:',
'@decl Label.| text', '- ' bullets, '1. ' numbered items, '::table caption' ... '::widths a,b' '::end',
'::figure path | [width_cm |] caption', '::equation text | (n)', '::placeholder text', inline **bold**, *italic*,
citations [@key; @key2] numbered by first appearance.
"""
from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Emu, Pt

sys.path.insert(0, str(Path(__file__).resolve().parent))
from references import REFS, format_ref  # noqa: E402

CITE = re.compile(r"\[@([^\]]+)\]")
LABELS = {"en": dict(refs="References", fig="Fig.", table="Table", keywords="Keywords:"),
          "ru": dict(refs="Список литературы", fig="Рис.", table="Таблица", keywords="Ключевые слова:")}
INLINE = re.compile(r"(\*\*[^*]+\*\*|\*[^*]+\*)")
RT = "http://schemas.openxmlformats.org/officeDocument/2006/relationships"


# --------------------------------------------------------------------------- citations
class Citations:
    def __init__(self):
        self.order: list[str] = []

    def number(self, key: str) -> int:
        key = key.strip().lstrip("@")
        if key not in REFS:
            raise KeyError(f"unknown reference key: {key}")
        if key not in self.order:
            self.order.append(key)
        return self.order.index(key) + 1

    def render(self, text: str) -> str:
        def repl(m):
            nums = sorted({self.number(k) for k in m.group(1).split(";")})
            parts, i = [], 0
            while i < len(nums):
                j = i
                while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
                    j += 1
                parts.append(f"{nums[i]}–{nums[j]}" if j - i >= 2 else
                             (f"{nums[i]}, {nums[j]}" if j == i + 1 else f"{nums[i]}"))
                i = j + 1
            return "[" + ", ".join(parts) + "]"
        return CITE.sub(repl, text)


# --------------------------------------------------------------------------- low-level helpers
def set_spacing(p, before=None, after=None, line=None):
    pf = p.paragraph_format
    if before is not None:
        pf.space_before = Pt(before)
    if after is not None:
        pf.space_after = Pt(after)
    if line is not None:
        pf.line_spacing = line


def add_runs(p, text, size=None, bold=False, italic=False):
    for chunk in INLINE.split(text):
        if not chunk:
            continue
        b, i, t = bold, italic, chunk
        if chunk.startswith("**") and chunk.endswith("**"):
            b, t = True, chunk[2:-2]
        elif chunk.startswith("*") and chunk.endswith("*") and len(chunk) > 2:
            i, t = True, chunk[1:-1]
        r = p.add_run(t)
        r.bold = b or None
        r.italic = i or None
        if size:
            r.font.size = Pt(size)
    return p


def add_hyperlink(p, url, label, size=None):
    rid = p.part.relate_to(url, f"{RT}/hyperlink", is_external=True)
    h = OxmlElement("w:hyperlink")
    h.set(qn("r:id"), rid)
    h.set(qn("w:history"), "1")
    r = OxmlElement("w:r")
    rpr = OxmlElement("w:rPr")
    st = OxmlElement("w:rStyle")
    st.set(qn("w:val"), "Hyperlink")
    rpr.append(st)
    if size:
        sz = OxmlElement("w:sz")
        sz.set(qn("w:val"), str(int(size * 2)))
        rpr.append(sz)
    r.append(rpr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = label
    r.append(t)
    h.append(r)
    p._p.append(h)


def set_num(p, num_id):
    ppr = p._p.get_or_add_pPr()
    num = OxmlElement("w:numPr")
    ilvl = OxmlElement("w:ilvl")
    ilvl.set(qn("w:val"), "0")
    nid = OxmlElement("w:numId")
    nid.set(qn("w:val"), str(num_id))
    num.append(ilvl)
    num.append(nid)
    ppr.insert(1 if ppr.find(qn("w:pStyle")) is not None else 0, num)


def shade(p, fill="FFF2CC"):
    ppr = p._p.get_or_add_pPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    ppr.append(shd)


def new_num(doc, abstract_id: int) -> int:
    """Add a numbering instance that restarts at 1 for the given abstract numbering."""
    numbering = doc.part.numbering_part.element
    ids = [int(n.get(qn("w:numId"))) for n in numbering.findall(qn("w:num"))]
    nid = max(ids) + 1
    num = OxmlElement("w:num")
    num.set(qn("w:numId"), str(nid))
    a = OxmlElement("w:abstractNumId")
    a.set(qn("w:val"), str(abstract_id))
    num.append(a)
    ov = OxmlElement("w:lvlOverride")
    ov.set(qn("w:ilvl"), "0")
    so = OxmlElement("w:startOverride")
    so.set(qn("w:val"), "1")
    ov.append(so)
    num.append(ov)
    numbering.append(num)
    return nid


# --------------------------------------------------------------------------- tables
def _border(tag, val="single", sz=4):
    b = OxmlElement(f"w:{tag}")
    b.set(qn("w:val"), val)
    b.set(qn("w:sz"), str(sz))
    b.set(qn("w:space"), "0")
    b.set(qn("w:color"), "000000")
    return b


def add_table(doc, rows, widths, size=9):
    ncol = len(rows[0])
    t = doc.add_table(rows=len(rows), cols=ncol)
    tbl = t._tbl
    tblpr = tbl.tblPr
    for el in list(tblpr):
        if el.tag in (qn("w:tblStyle"), qn("w:tblBorders"), qn("w:tblLook"), qn("w:tblW"), qn("w:jc")):
            tblpr.remove(el)
    tw = OxmlElement("w:tblW")
    tw.set(qn("w:w"), str(sum(widths)))
    tw.set(qn("w:type"), "dxa")
    tblpr.append(tw)
    jc = OxmlElement("w:jc")
    jc.set(qn("w:val"), "center")
    tblpr.append(jc)
    borders = OxmlElement("w:tblBorders")
    for tag, val, sz in (("top", "single", 12), ("left", "nil", 0), ("bottom", "single", 12),
                         ("right", "nil", 0), ("insideH", "nil", 0), ("insideV", "nil", 0)):
        borders.append(_border(tag, val, sz))
    tblpr.append(borders)
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblpr.append(layout)
    mar = OxmlElement("w:tblCellMar")
    for tag, w in (("top", 40), ("left", 85), ("bottom", 40), ("right", 85)):
        e = OxmlElement(f"w:{tag}")
        e.set(qn("w:w"), str(w))
        e.set(qn("w:type"), "dxa")
        mar.append(e)
    tblpr.append(mar)
    grid = tbl.tblGrid
    for gc, w in zip(grid.findall(qn("w:gridCol")), widths):
        gc.set(qn("w:w"), str(w))
    for ri, row in enumerate(rows):
        tr = t.rows[ri]._tr
        trpr = tr.get_or_add_trPr()
        trpr.append(OxmlElement("w:cantSplit"))
        if ri == 0:
            trpr.append(OxmlElement("w:tblHeader"))
        for ci, val in enumerate(row):
            cell = t.rows[ri].cells[ci]
            tcpr = cell._tc.get_or_add_tcPr()
            tcw = tcpr.find(qn("w:tcW"))
            if tcw is None:
                tcw = OxmlElement("w:tcW")
                tcpr.append(tcw)
            tcw.set(qn("w:w"), str(widths[ci]))
            tcw.set(qn("w:type"), "dxa")
            if ri == 0:
                tb = OxmlElement("w:tcBorders")
                tb.append(_border("bottom", "single", 6))
                tcpr.append(tb)
            va = OxmlElement("w:vAlign")
            va.set(qn("w:val"), "bottom" if ri == 0 else "top")
            tcpr.append(va)
            p = cell.paragraphs[0]
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            if len(rows) <= 10 and ri < len(rows) - 1:
                p.paragraph_format.keep_with_next = True  # keep small tables on one page
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            add_runs(p, val, size=size, bold=(ri == 0))
    return t


# --------------------------------------------------------------------------- document
def clear_body(doc):
    body = doc.element.body
    sect = body.find(qn("w:sectPr"))
    for el in list(body):
        if el is not sect:
            body.remove(el)
    # drop image and hyperlink relationships of the template content
    for rid, rel in list(doc.part.rels.items()):
        if rel.reltype.endswith("/image") or rel.reltype.endswith("/hyperlink"):
            doc.part.drop_rel(rid) if hasattr(doc.part, "drop_rel") else None
            if rid in doc.part.rels:
                del doc.part.rels[rid]


def build(src: Path, template: Path, out: Path, base_dir: Path, lang: str = "en"):
    lab = LABELS[lang]
    doc = Document(str(template))
    clear_body(doc)
    cites = Citations()
    lines = src.read_text(encoding="utf-8").splitlines()
    i, n_table, n_fig = 0, 0, 0
    num_contrib = None
    first_h2 = True

    def para(text, size=None, style=None):
        p = doc.add_paragraph(style=style)
        add_runs(p, cites.render(text), size=size)
        return p

    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln:
            i += 1
            continue
        if ln.startswith("# "):
            doc.add_paragraph(ln[2:].strip(), style="Heading 1")
        elif ln.startswith("@authors:"):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_spacing(p, after=2)
            add_runs(p, ln.split(":", 1)[1].strip(), size=12, bold=True)
        elif ln.startswith("@affiliation:"):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_spacing(p, after=18)
            add_runs(p, ln.split(":", 1)[1].strip(), size=11, italic=True)
        elif ln.startswith("@keywords:"):
            p = doc.add_paragraph()
            set_spacing(p, after=12)
            add_runs(p, f"**{lab['keywords']}** " + ln.split(":", 1)[1].strip(), size=11)
        elif ln.startswith("@decl "):
            label, text = ln[6:].split("|", 1)
            p = doc.add_paragraph()
            r = p.add_run(label.strip())
            r.bold = True
            r.font.size = Pt(11)
            rest = cites.render(" " + text.strip())
            m = re.search(r"https?://\S+?(?=[\s)]|\.?$)", rest)
            if m:
                add_runs(p, rest[:m.start()], size=11)
                add_hyperlink(p, m.group(0), m.group(0), size=11)
                add_runs(p, rest[m.end():], size=11)
            else:
                add_runs(p, rest, size=11)
        elif ln.startswith("## "):
            h = doc.add_paragraph(ln[3:].strip(), style="Heading 2")
            if first_h2:
                set_spacing(h, before=6)
                first_h2 = False
        elif ln.startswith("### "):
            doc.add_paragraph(ln[4:].strip(), style="Heading 3")
        elif ln.startswith("::placeholder"):
            p = para(ln[len("::placeholder"):].strip(), size=11)
            shade(p)
            p.runs[0].italic = True
        elif ln.startswith("::equation"):
            body, num = [s.strip() for s in ln[len("::equation"):].split("|")]
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            set_spacing(p, before=4, after=8)
            r = p.add_run(body + "  " + num)
            r.italic = False
        elif ln.startswith("::figure"):
            n_fig += 1
            parts = [s.strip() for s in ln[len("::figure"):].split("|")]
            path, width_cm = parts[0], 16.0
            if len(parts) > 2 and re.fullmatch(r"\d+(\.\d+)?", parts[1]):
                width_cm, caption = float(parts[1]), " | ".join(parts[2:])
            else:
                caption = " | ".join(parts[1:])
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            p.paragraph_format.keep_with_next = True
            set_spacing(p, before=12, after=0)
            p.add_run().add_picture(str(base_dir / path), width=Emu(int(width_cm * 360000)))
            c = doc.add_paragraph()
            c.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            set_spacing(c, before=4, after=12, line=1.0)
            r = c.add_run(f"{lab['fig']} {n_fig}.")
            r.bold = True
            r.font.size = Pt(10)
            add_runs(c, " " + cites.render(caption), size=10)
        elif ln.startswith("::table"):
            n_table += 1
            caption = ln[len("::table"):].strip()
            rows, widths, size = [], None, 9
            i += 1
            while not lines[i].startswith("::end"):
                row = lines[i].strip()
                if row.startswith("::widths"):
                    widths = [int(x) for x in row.split(None, 1)[1].split(",")]
                elif row.startswith("::size"):
                    size = float(row.split()[1])
                elif row.startswith("|"):
                    rows.append([cites.render(c.strip()) for c in row.strip("|").split("|")])
                i += 1
            c = doc.add_paragraph()
            c.paragraph_format.keep_with_next = True
            c.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
            set_spacing(c, before=12, after=4, line=1.0)
            r = c.add_run(f"{lab['table']} {n_table}.")
            r.bold = True
            r.font.size = Pt(10)
            add_runs(c, " " + cites.render(caption), size=10)
            ncol = len(rows[0])
            widths = widths or [9071 // ncol] * ncol
            add_table(doc, rows, widths, size=size)
            sp = doc.add_paragraph()
            set_spacing(sp, before=0, after=0, line=1.0)
        elif ln.startswith("- "):
            p = para(ln[2:].strip(), style="List Paragraph")
            set_num(p, 2)
        elif re.match(r"^\d+\. ", ln):
            if num_contrib is None or not re.match(r"^\d+\. ", lines[i - 1].rstrip()):
                num_contrib = new_num(doc, 1)
            p = para(re.sub(r"^\d+\. ", "", ln), style="List Paragraph")
            set_num(p, num_contrib)
        else:
            para(ln)
        i += 1

    # references (only if the source cites anything)
    if cites.order:
        doc.add_paragraph(lab["refs"], style="Heading 2")
        ref_num = new_num(doc, 2)
    for key in cites.order:
        text, url, label = format_ref(key)
        p = doc.add_paragraph(style="List Paragraph")
        set_num(p, ref_num)
        set_spacing(p, after=2, line=1.0)
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        r = p.add_run(text)
        r.font.size = Pt(10)
        if url:
            add_hyperlink(p, url, label, size=10)
    # document properties
    cp = doc.core_properties
    cp.title = lines[0][2:].strip()
    cp.author = "Dmitriy Li, Kristina Shimanayeva"
    cp.comments = ""
    doc.save(str(out))
    return cites.order


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--src", required=True)
    ap.add_argument("--template", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--lang", default="en", choices=list(LABELS))
    a = ap.parse_args()
    order = build(Path(a.src), Path(a.template), Path(a.out), Path(a.src).resolve().parent.parent, a.lang)
    if order:
        recent = sum(REFS[k]["y"] >= 2021 for k in order)
        peer = sum(REFS[k]["peer"] for k in order)
        print(f"{a.out}: {len(order)} references, {recent} ({recent / len(order):.0%}) from 2021-2026, "
              f"{peer} peer-reviewed")
    else:
        print(f"{a.out}: written")


if __name__ == "__main__":
    main()
