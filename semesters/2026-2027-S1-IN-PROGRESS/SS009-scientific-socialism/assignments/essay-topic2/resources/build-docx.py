#!/usr/bin/env python3
"""Dựng file Word tiểu luận T039 từ step-8-full-draft.md theo quy cách giảng viên SS009.

Cách dùng (cần python-docx):
    python build-docx.py OUT.docx [--name "Họ tên" --id MSSV] [--toc toc-pages.json]

Không truyền --name/--id thì bìa để trống ô sinh viên (bản được commit, AGENTS.md § 12).
--toc: JSON {"tiêu đề": số trang} để điền số trang vào mục lục; thiếu thì để "…".
"""
import argparse, json, re, pathlib
from docx import Document
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT, WD_TAB_LEADER, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

HERE = pathlib.Path(__file__).parent
SRC = HERE / 'step-8-full-draft.md'
FONT = 'Times New Roman'
LECTURER = 'Trần Thị Hoài Thương'
CLASS = 'SS009.G11.CN1.CNTT'
COVER_DATE = 'Hồ Chí Minh, tháng 12 năm 2026'

ap = argparse.ArgumentParser()
ap.add_argument('out')
ap.add_argument('--name', default='')
ap.add_argument('--id', default='')
ap.add_argument('--toc')
a = ap.parse_args()
toc_pages = json.loads(pathlib.Path(a.toc).read_text()) if a.toc else {}

md = SRC.read_text()
title = re.search(r'\*\*Tên đề tài \(in hoa trên bìa\):\*\* (.+)', md).group(1).strip()
body = md[md.index('## A. MỞ ĐẦU'):]

doc = Document()
st = doc.styles['Normal']
st.font.name = FONT
st.font.size = Pt(13)
st.element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
pf = st.paragraph_format
pf.line_spacing = 1.3
pf.space_before = Pt(0)
pf.space_after = Pt(3)

def margins(sec):
    sec.page_height, sec.page_width = Cm(29.7), Cm(21)
    sec.top_margin = sec.bottom_margin = Cm(2)
    sec.left_margin, sec.right_margin = Cm(3), Cm(2)
    sec.header_distance = sec.footer_distance = Cm(1)
margins(doc.sections[0])

def run(p, text, bold=False, italic=False, size=None, underline=False):
    r = p.add_run(text)
    r.bold, r.italic, r.underline = bold, italic, underline
    r.font.name = FONT
    r._element.rPr.rFonts.set(qn('w:eastAsia'), FONT)
    if size: r.font.size = Pt(size)
    return r

def inline(p, text, **kw):
    # **đậm**, *nghiêng*
    for tok in re.split(r'(\*\*[^*]+\*\*|\*[^*]+\*)', text):
        if not tok: continue
        if tok.startswith('**'): run(p, tok[2:-2], bold=True, **kw)
        elif tok.startswith('*'): run(p, tok[1:-1], italic=True, **kw)
        else: run(p, tok, **kw)

def para(text='', align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=True, before=0, after=3, keep=False):
    p = doc.add_paragraph()
    p.alignment = align
    f = p.paragraph_format
    f.first_line_indent = Cm(1.27) if indent else Cm(0)
    f.space_before, f.space_after = Pt(before), Pt(after)
    if keep: f.keep_with_next = True
    if text: inline(p, text)
    return p

def center(text, bold=False, size=13, italic=False, underline=False, before=0, after=0):
    p = para(align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=before, after=after)
    run(p, text, bold=bold, size=size, italic=italic, underline=underline)
    return p

# ---------- Bìa (Phụ lục 1) ----------
center('TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN', bold=True)
center('TRUNG TÂM PHÁT TRIỂN CNTT', bold=True, after=90)
center('TIỂU LUẬN HỌC PHẦN', size=14)
center('CHỦ NGHĨA XÃ HỘI KHOA HỌC', bold=True, size=18, after=36)
center('Đề tài', bold=True, underline=True, after=6)
center(title, bold=True, size=14, after=90)
t = doc.add_table(rows=4, cols=2)
t.alignment = WD_TABLE_ALIGNMENT.CENTER
cells = [('GIÁO VIÊN HƯỚNG DẪN', 'SINH VIÊN THỰC HIỆN'),
         (f'GV. {LECTURER}', a.name or 'Họ và tên: ……………………'),
         ('', f'Mã sinh viên: {a.id or "……………"}'),
         ('', f'Lớp học phần: {CLASS}')]
for i, (l, r) in enumerate(cells):
    for j, txt in enumerate((l, r)):
        c = t.cell(i, j); c.text = ''
        p = c.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER if j == 0 else WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.first_line_indent = Cm(0)
        if txt: run(p, txt, bold=(i == 0 or (j == 1 and i == 1 and bool(a.name))))
center(COVER_DATE, bold=True, italic=True, before=110)

# ---------- Mục lục (Phụ lục 2) ----------
doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE)
center('MỤC LỤC', bold=True, size=14, after=12)
heads = re.findall(r'^(#{2,4}) (.+)$', body, flags=re.M)
for lv, h in heads:
    p = para(indent=False, align=WD_ALIGN_PARAGRAPH.LEFT, after=2)
    tw = doc.sections[0].page_width - doc.sections[0].left_margin - doc.sections[0].right_margin
    p.paragraph_format.tab_stops.add_tab_stop(tw, WD_TAB_ALIGNMENT.RIGHT, WD_TAB_LEADER.DOTS)
    p.paragraph_format.left_indent = Cm({2: 0, 3: 0.6, 4: 1.2}[len(lv)])
    p.paragraph_format.line_spacing = 1.15
    run(p, h, bold=len(lv) <= 3, size=12.5)
    run(p, '\t' + str(toc_pages.get(h, '…')), size=12.5)

# ---------- Thân bài: section mới, số trang từ 1 ----------
sec = doc.add_section(WD_SECTION.NEW_PAGE)
margins(sec)
sec.footer.is_linked_to_previous = False
pg = OxmlElement('w:pgNumType'); pg.set(qn('w:start'), '1'); sec._sectPr.append(pg)
fp = sec.footer.paragraphs[0]; fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r = fp.add_run()
for tag, val in (('begin', None), ('instr', ' PAGE '), ('end', None)):
    if tag == 'instr':
        it = OxmlElement('w:instrText'); it.set(qn('xml:space'), 'preserve'); it.text = val; r._r.append(it)
    else:
        fc = OxmlElement('w:fldChar'); fc.set(qn('w:fldCharType'), tag); r._r.append(fc)
r.font.name = FONT; r.font.size = Pt(13)
# section 1 (bìa, mục lục) không có số trang
doc.sections[0].footer.paragraphs[0].text = ''

in_refs = False
for block in re.split(r'\n\s*\n', body):
    b = block.strip()
    if not b or b == '---': continue
    m = re.match(r'^(#{2,4}) (.+)$', b)
    if m:
        lv, h = len(m.group(1)), m.group(2)
        in_refs = h.startswith('TÀI LIỆU')
        if lv == 2:
            if h.startswith(('C.', 'TÀI LIỆU')):
                doc.add_paragraph().add_run().add_break(WD_BREAK.PAGE) if h.startswith('TÀI') else None
            p = para(align=WD_ALIGN_PARAGRAPH.CENTER, indent=False, before=6, after=6, keep=True)
            run(p, h, bold=True)
        elif lv == 3:
            p = para(align=WD_ALIGN_PARAGRAPH.LEFT, indent=False, before=6, after=4, keep=True)
            run(p, h, bold=True)
        else:
            p = para(align=WD_ALIGN_PARAGRAPH.JUSTIFY, indent=False, before=4, after=3, keep=True)
            run(p, h, bold=True)
        continue
    for line in (b.split('\n') if in_refs else [' '.join(b.split('\n'))]):
        line = line.strip()
        if not line: continue
        if in_refs:
            p = para(align=WD_ALIGN_PARAGRAPH.LEFT, indent=False, after=4)
            p.paragraph_format.left_indent = Cm(0.9)
            p.paragraph_format.first_line_indent = Cm(-0.9)
            inline(p, line)
        elif re.fullmatch(r'\*\*[^*]+\*\*', line):
            para(line, indent=False, before=4, keep=True)
        else:
            para(line)

doc.save(a.out)
print('wrote', a.out, '·', len(heads), 'mục trong mục lục')
