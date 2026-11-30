"""Fill the official template (Template Proposal Peserta Kegiatan HackAthon 2026 -.docx) from PROPOSAL_BROVER_DRAFT.md.

Run from the repo root:
    uv run --python 3.13 --with python-docx python 09_Proposal/sumber/build_docx.py

Personal data (NIM/NIP/NIK, HP, email, place/date, signatures) is intentionally left blank;
fill it in a copy kept outside this public repository.
"""
import copy
import os
import re

import docx
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Inches, Pt, RGBColor

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
TEMPLATE = os.path.join(ROOT, "Template Proposal Peserta Kegiatan HackAthon 2026 -.docx")
DRAFT = os.path.join(ROOT, "09_Proposal", "PROPOSAL_BROVER_DRAFT.md")
OUT = os.path.join(ROOT, "09_Proposal", "Proposal_BROVER_HackathonDeepTech2026.docx")
FONT = "Times New Roman"
BODY_PT, TABLE_PT, GANTT_PT, REF_PT = 11, 9, 7.5, 10
INDENT_CM = 1.25  # first-line indent for narrative paragraphs
GANTT_FILL = "0F766E"

TITLE = ("BROVER: Sistem Inspeksi Multisensor Berbasis AI dan Edge-Cloud untuk Skrining Gejala Penyakit "
         "serta Pemantauan Mikroklimat Kandang Ayam Broiler")
CHALLENGE = "D-FARM UNJ: Smart Poultry Production"
TEAM = "Tim Asprak"
LEADER = "M. Hikari Reiziq Rakhmadinta"
MEMBERS = [("Dr. drh. Atin Supiyani, M.Si.", "Dosen UNJ"), ("Ahmad Syauqi Reza", "Mahasiswa ITS"),
           ("Arya Bisma Putra Refman", "Mahasiswa ITS"), ("Aditya Reza Daffansyah", "Mahasiswa ITS")]
INSTITUTION = "Institut Teknologi Sepuluh Nopember dan Universitas Negeri Jakarta"


# ----------------------------------------------------------------------------- markdown helpers
def section(md, start, end):
    a = md.index(start)
    a = md.index("\n", a) + 1
    b = md.index(end, a)
    return md[a:b].strip().strip("-").strip()


def add_runs(par, text, size=BODY_PT, bold=False, italic=False, color=None):
    """Render **bold**, *italic*, and `code` markers, including italics nested in bold."""
    b, i, buf = bold, italic, []

    def flush():
        if buf:
            style_run(par.add_run("".join(buf)), size, b, i, color)
            buf.clear()

    k = 0
    while k < len(text):
        if text.startswith("**", k):
            flush()
            b = not b
            k += 2
        elif text[k] == "*":
            flush()
            i = not i
            k += 1
        elif text[k] == "`":
            k += 1
        else:
            buf.append(text[k])
            k += 1
    flush()


def style_run(run, size, bold, italic, color=None):
    run.font.name = FONT
    run._element.get_or_add_rPr().get_or_add_rFonts().set(qn("w:eastAsia"), FONT)
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor.from_string(color)


def fmt_par(par, space_after=4, align=None, left=None, hanging=None, first=None, space_before=0):
    pf = par.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.0
    if align is not None:
        par.alignment = align
    if left is not None:
        pf.left_indent = Inches(left)
    if hanging is not None:
        pf.first_line_indent = Inches(-hanging)
    if first is not None:
        pf.first_line_indent = Cm(first)


def set_bullet(par, num_id=1):
    # get_or_add_numPr keeps the schema order inside w:pPr (numPr must precede spacing/ind/jc)
    numpr = par._p.get_or_add_pPr().get_or_add_numPr()
    numpr.get_or_add_ilvl().val = 0
    numpr.get_or_add_numId().val = num_id


def shade(cell, fill):
    tcpr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcpr.append(shd)


def parse_blocks(text):
    """Split a markdown section into (kind, payload) blocks."""
    blocks, lines, i = [], text.split("\n"), 0
    while i < len(lines):
        ln = lines[i].rstrip()
        if not ln.strip():
            i += 1
            continue
        if ln.startswith("|"):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            blocks.append(("table", rows))
            continue
        m = re.match(r"!\[[^\]]*\]\(([^)]+)\)", ln)
        if m:
            blocks.append(("image", m.group(1)))
        elif ln.startswith(("*Gambar", "*Tabel")):
            blocks.append(("caption", ln.strip("*")))
        elif ln.startswith("- "):
            blocks.append(("bullet", ln[2:]))
        elif re.match(r"\d+\. ", ln):
            blocks.append(("numbered", ln))
        else:
            blocks.append(("para", ln))
        i += 1
    return blocks


# ----------------------------------------------------------------------------- writers
def clear_cell(cell):
    for p in cell.paragraphs[1:]:
        p._element.getparent().remove(p._element)
    first = cell.paragraphs[0]
    for r in list(first.runs):
        r._element.getparent().remove(r._element)
    return first


def write_table(cell, rows, doc, gantt=False):
    ncols = max(len(r) for r in rows)
    tbl = cell.add_table(rows=len(rows), cols=ncols)
    tbl.style = doc.styles["Table Grid"]
    tbl.alignment = WD_TABLE_ALIGNMENT.CENTER
    tbl.autofit = False
    widths = None
    if gantt:
        widths = [0.3, 2.05, 1.05] + [0.215] * (ncols - 3)
    elif ncols == 2:
        widths = [1.9, 4.1]
    elif ncols == 3:
        widths = [2.6, 1.5, 1.9] if rows[0][0] == "Alur Kerja" else [1.6, 2.4, 2.0]
    elif ncols == 4:
        widths = [0.35, 1.35, 1.5, 2.8] if rows[0][0] == "No" else [2.3, 1.2, 1.2, 1.3]
    if widths is None:
        widths = [6.0 / ncols] * ncols
    # fixed grid widths so LibreOffice and Word keep the columns readable
    for ci, wd in enumerate(widths):
        tbl.columns[ci].width = Inches(wd)
    tblw = tbl._tbl.tblPr.find(qn("w:tblW"))
    tblw.set(qn("w:type"), "dxa")
    tblw.set(qn("w:w"), str(int(sum(widths) * 1440)))
    for ri, row in enumerate(rows):
        tbl.rows[ri]._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        for ci in range(ncols):
            val = row[ci] if ci < len(row) else ""
            c = tbl.cell(ri, ci)
            if widths:
                c.width = Inches(widths[ci])
            p = c.paragraphs[0]
            fmt_par(p, space_after=0)
            size = GANTT_PT if gantt else TABLE_PT
            if gantt and ri > 0 and ci >= 3:
                if val == "■":
                    shade(c, GANTT_FILL)
                continue
            if gantt and ri == 0 and ci >= 3:
                val = val.replace("Mg", "")
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_runs(p, val, size=size, bold=(ri == 0))
            if ri == 0:
                shade(c, "E2E8F0")
    return tbl


def write_blocks(cell, blocks, doc, base_dir):
    par = clear_cell(cell)
    used_first = False

    def next_par():
        nonlocal used_first
        if not used_first:
            used_first = True
            return par
        return cell.add_paragraph()

    for kind, payload in blocks:
        if kind == "table":
            if not used_first:
                p = next_par()
                fmt_par(p, space_after=2)
            gantt = len(payload[0]) > 10
            write_table(cell, payload, doc, gantt=gantt)
            used_first = True
            continue
        p = next_par()
        if kind == "image":
            fmt_par(p, space_after=2, align=WD_ALIGN_PARAGRAPH.CENTER)
            p.add_run().add_picture(os.path.normpath(os.path.join(base_dir, payload)), width=Inches(6.0))
        elif kind == "caption":
            write_caption(p, payload)
        elif kind == "bullet":
            fmt_par(p, space_after=2)
            set_bullet(p)
            add_runs(p, payload)
        elif kind == "numbered":
            fmt_par(p, space_after=2, left=0.3, hanging=0.25)
            add_runs(p, payload)
        else:
            fmt_par(p, space_after=6, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first=INDENT_CM)
            add_runs(p, payload)


def write_caption(p, text):
    # table captions sit above the table, figure captions below the figure
    if text.startswith("Tabel"):
        fmt_par(p, space_after=2, space_before=6, align=WD_ALIGN_PARAGRAPH.CENTER)
    else:
        fmt_par(p, space_after=6, align=WD_ALIGN_PARAGRAPH.CENTER)
    add_runs(p, text, size=9, italic=True)


def set_par_text(par, text):
    runs = par.runs
    if not runs:
        par.add_run(text)
        return
    runs[0].text = text
    for r in runs[1:]:
        r._element.getparent().remove(r._element)


# ----------------------------------------------------------------------------- main
def main():
    md = open(DRAFT, encoding="utf-8").read()
    doc = docx.Document(TEMPLATE)
    base_dir = os.path.dirname(DRAFT)

    # Cover page
    cover = {
        "Judul Inovasi (Tuliskan Judul Inovasi / Nama Produk)": TITLE,
        "Bidang Challenge (Pilih salah satu dari Focus Challenge)": CHALLENGE,
        "MAS NOPAN (Nama Tim Inovator)": TEAM,
        "Ketua Tim : MAS NOPAN LETSGO": f"Ketua Tim : {LEADER}",
        "Institusi (Nama Perguruan Tinggi / Lembaga / Startup)": INSTITUTION,
    }
    for i, (name, _) in enumerate(MEMBERS, 1):
        cover[f"Anggota Tim {i} : Nama Anggota {i}"] = f"Anggota Tim {i} : {name}"
    done = set()
    for p in doc.paragraphs:
        key = p.text.strip()
        if key in cover:
            set_par_text(p, cover[key])
            done.add(key)
    assert done == set(cover), set(cover) - done

    # Lembar pengesahan; NIM, HP, email stay blank for the team to fill outside the repo
    t0 = doc.tables[0]
    set_par_text(t0.cell(0, 1).paragraphs[0], f": {TITLE}")
    set_par_text(t0.cell(1, 1).paragraphs[0], f": {CHALLENGE}")
    set_par_text(t0.cell(3, 1).paragraphs[0], f": {LEADER}")
    set_par_text(t0.cell(5, 1).paragraphs[0], ": Teknologi Informasi, Institut Teknologi Sepuluh Nopember")
    set_par_text(t0.cell(6, 1).paragraphs[0], ": Mahasiswa")
    for p, (name, job) in zip(t0.cell(10, 1).paragraphs, MEMBERS):
        set_par_text(p, f": {name} / {job}")

    # Content table
    t1 = doc.tables[1]
    targets = [
        (1, "## 1. Executive Summary", "## 2. Substansi Inovasi"),
        (4, "### 2.1.", "### 2.2."),
        (6, "### 2.2.", "### 2.3."),
        (8, "### 2.3.", "### 2.4."),
        (10, "### 2.4.", "## 3. Business Model Canvas"),
        (12, "## 3. Business Model Canvas", "## 4. Rencana Kerja"),
        (15, "### 4.1.", "### 4.2."),
        (17, "### 4.2.", "### 4.3."),
        (20, "### 4.3.", "## 4. Profil Tim"),
        (24, "## 5. Lampiran", "## 6. Daftar Pustaka"),
    ]
    for row, start, end in targets:
        write_blocks(t1.cell(row, 0), parse_blocks(section(md, start, end)), doc, base_dir)

    # Profil tim: fill nested table, then notes after it
    prof = section(md, "## 4. Profil Tim", "## 5. Lampiran")
    blocks = parse_blocks(prof)
    team_rows = next(p for k, p in blocks if k == "table")[1:]
    cell = t1.cell(22, 0)
    nested = cell.tables[0]
    while len(nested.rows) < len(team_rows) + 1:
        nested._tbl.append(copy.deepcopy(nested.rows[-1]._tr))
    for ri, vals in enumerate(team_rows, 1):
        for ci, val in enumerate(vals):
            c = nested.cell(ri, ci)
            p = c.paragraphs[0]
            for extra in c.paragraphs[1:]:
                extra._element.getparent().remove(extra._element)
            for r in list(p.runs):
                r._element.getparent().remove(r._element)
            add_runs(p, val, size=TABLE_PT)
    after = [p for p in cell.paragraphs if p._p.getprevious() is not None and p._p.getprevious().tag == qn("w:tbl")]
    anchor = after[0] if after else cell.add_paragraph()
    # drop template paragraphs that follow the anchor so new content stays in order
    for p in cell.paragraphs:
        if p._p is not anchor._p and p._p.getprevious() is not None and anchor._p in list(p._p.itersiblings(preceding=True)):
            p._element.getparent().remove(p._element)
    for r in list(anchor.runs):
        r._element.getparent().remove(r._element)
    rest = [b for b in blocks if not (b[0] == "table" and b[1][1:] == team_rows)]
    first = True
    for kind, payload in rest:
        if kind == "table":
            write_table(cell, payload, doc)
            continue
        p = anchor if first else cell.add_paragraph()
        first = False
        if kind == "caption":
            write_caption(p, payload)
            continue
        if kind == "bullet":
            fmt_par(p, space_after=2)
            set_bullet(p)
        else:
            fmt_par(p, space_after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first=INDENT_CM)
        add_runs(p, payload)

    # Daftar pustaka
    refs_md = section(md, "## 6. Daftar Pustaka", "## Hitungan Kata")
    cell = t1.cell(26, 0)
    par = clear_cell(cell)
    first = True
    for ln in refs_md.split("\n"):
        if not re.match(r"\d+\. ", ln):
            continue
        p = par if first else cell.add_paragraph()
        first = False
        fmt_par(p, space_after=2, left=0.35, hanging=0.35)
        style_run(p.add_run(ln), REF_PT, False, False)

    doc.save(OUT)
    print("saved", OUT)


if __name__ == "__main__":
    main()
