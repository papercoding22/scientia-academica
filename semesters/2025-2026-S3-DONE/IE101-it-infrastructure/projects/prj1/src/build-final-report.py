#!/usr/bin/env python3
"""
build-final-report.py — Ghép các file chương của Nhóm 10 thành báo cáo cuối cùng.

    python3 src/build-final-report.py docs/ docs/FINAL_REPORT.docx

Đầu vào : docs/team-reports/*.docx  (mỗi thành viên một chương, KHÔNG sửa)
Khuôn   : docs/Reference_Report.docx — chỉ lấy styles, theme, khổ giấy;
          nội dung của nhóm khác không được đưa vào bản ghép.
Đầu ra  : một .docx giữ nguyên ảnh, bảng, danh sách của từng chương, đánh số
          lại toàn bộ Hình/Bảng theo thứ tự tài liệu, kèm trang bìa, trang
          nhận xét, bảng thành viên và ba mục lục tự sinh (MỤC LỤC, DANH MỤC
          HÌNH ẢNH, DANH MỤC BẢNG BIỂU).

Sửa một chương rồi chạy lại script là có bản ghép mới — không ghép tay.
Thứ tự chương nằm ở hằng SEGMENTS phía dưới.
"""
import zipfile, re, os, sys, copy, unicodedata
from xml.etree import ElementTree as ET

W   = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
R   = '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}'
A   = '{http://schemas.openxmlformats.org/drawingml/2006/main}'
WP  = '{http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing}'
PIC = '{http://schemas.openxmlformats.org/drawingml/2006/picture}'
VML = '{urn:schemas-microsoft-com:vml}'
W14 = '{http://schemas.microsoft.com/office/word/2010/wordml}'
XMLSP = '{http://www.w3.org/XML/1998/namespace}space'

IMGREL = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/image'
CONTENT_EMU = 468 * 12700     # 6.5" trang - 2x1" lề = 6.5" vùng chữ → 468pt

# =============================================================== tiện ích XML

def txt(p):
    return unicodedata.normalize(
        'NFC', ''.join(t.text or '' for t in p.iter(W+'t')))

def style_of(p):
    pPr = p.find(W+'pPr')
    if pPr is None: return ''
    s = pPr.find(W+'pStyle')
    return s.get(W+'val') if s is not None else ''

def set_style(p, val):
    pPr = p.find(W+'pPr')
    if pPr is None:
        pPr = ET.Element(W+'pPr'); p.insert(0, pPr)
    s = pPr.find(W+'pStyle')
    if s is None:
        s = ET.Element(W+'pStyle'); pPr.insert(0, s)
    s.set(W+'val', val)

def drop_pPr(p, *tags):
    pPr = p.find(W+'pPr')
    if pPr is None: return
    for t in tags:
        for e in pPr.findall(W+t): pPr.remove(e)

PPR_BEFORE_PBB = (W+'pStyle', W+'keepNext', W+'keepLines')

def add_page_break_before(p):
    pPr = p.find(W+'pPr')
    if pPr is None:
        pPr = ET.Element(W+'pPr'); p.insert(0, pPr)
    for e in pPr.findall(W+'pageBreakBefore'): pPr.remove(e)
    idx = 0
    for ch in list(pPr):
        if ch.tag in PPR_BEFORE_PBB: idx += 1
        else: break
    pPr.insert(idx, ET.Element(W+'pageBreakBefore'))


def has_numpr(p):
    pPr = p.find(W+'pPr')
    return pPr is not None and pPr.find(W+'numPr') is not None

def has_image(el):
    return (any(True for _ in el.iter(A+'blip')) or
            any(True for _ in el.iter(VML+'imagedata')))

def set_text(p, s):
    """Dồn toàn bộ chữ của paragraph vào run đầu tiên."""
    ts = list(p.iter(W+'t'))
    if not ts:
        r = ET.SubElement(p, W+'r'); t = ET.SubElement(r, W+'t'); ts = [t]
    ts[0].text = s
    ts[0].set(XMLSP, 'preserve')
    for t in ts[1:]:
        t.text = ''

# =============================================================== file nguồn

class Source:
    def __init__(self, path):
        self.path = path
        self.z = zipfile.ZipFile(path)
        raw = self.z.read('word/document.xml').decode('utf-8')
        self.nsmap = dict(re.findall(r'xmlns:([\w\d]+)="([^"]+)"', raw[:6000]))
        self.doc = ET.fromstring(raw)
        self.body = self.doc.find(W+'body')
        self.rels = {}
        try:
            for rel in ET.fromstring(self.z.read('word/_rels/document.xml.rels')):
                self.rels[rel.get('Id')] = (rel.get('Type'), rel.get('Target'))
        except KeyError:
            pass
        try:
            self.numbering = ET.fromstring(self.z.read('word/numbering.xml'))
        except KeyError:
            self.numbering = None
        try:
            self.styles_xml = self.z.read('word/styles.xml').decode('utf-8')
        except KeyError:
            self.styles_xml = ''

    def media_bytes(self, target):
        name = target.lstrip('/')
        for cand in ('word/' + name, name):
            try: return self.z.read(cand)
            except KeyError: pass
        raise KeyError(target)

    def slice(self, start=None, end=None):
        els = [e for e in self.body if e.tag in (W+'p', W+'tbl')]
        i0 = 0
        if start:
            i0 = next(i for i, e in enumerate(els)
                      if e.tag == W+'p' and txt(e).strip().startswith(start))
        i1 = len(els)
        if end:
            i1 = next(i for i, e in enumerate(els)
                      if i > i0 and e.tag == W+'p' and txt(e).strip().startswith(end))
        return [copy.deepcopy(e) for e in els[i0:i1]]

# =============================================================== bộ ghép

class Builder:
    def __init__(self, ref_path):
        self.ref = zipfile.ZipFile(ref_path)
        self.ref_doc_raw = self.ref.read('word/document.xml').decode('utf-8')
        self.media = []                 # [(part_name, bytes, rId)]
        self._media_index = {}          # hash -> rId
        self.next_rid = 2000
        self.next_docpr = 1
        self.numbering_raw = self.ref.read('word/numbering.xml').decode('utf-8')
        self.numbering = ET.fromstring(self.numbering_raw)
        ids  = [int(n.get(W+'numId')) for n in self.numbering.findall(W+'num')]
        aids = [int(a.get(W+'abstractNumId')) for a in self.numbering.findall(W+'abstractNum')]
        self.next_num  = (max(ids)  if ids  else 0) + 1
        self.next_anum = (max(aids) if aids else 0) + 1
        self.ref_styles_xml = self.ref.read('word/styles.xml').decode('utf-8')
        self.style_ids = set(re.findall(r'w:styleId="([^"]+)"', self.ref_styles_xml))
        self.extra_styles = []
        self.nsmap = dict(re.findall(r'xmlns:([\w\d]+)="([^"]+)"', self.ref_doc_raw[:6000]))

    # -------- ảnh
    def add_image(self, src, rid):
        data = src.media_bytes(src.rels[rid][1])
        key = (len(data), data[:96])
        if key in self._media_index:
            return self._media_index[key]
        ext = (os.path.splitext(src.rels[rid][1])[1] or '.png').lower()
        if ext == '.jpeg': ext = '.jpeg'
        part = 'media/img%03d%s' % (len(self.media) + 1, ext)
        new_rid = 'rIdM%d' % self.next_rid; self.next_rid += 1
        self.media.append((part, data, new_rid))
        self._media_index[key] = new_rid
        return new_rid

    # -------- numbering
    def add_num(self, src, numid, cache):
        if numid in cache: return cache[numid]
        if src.numbering is None:
            cache[numid] = numid; return numid
        num = next((n for n in src.numbering.findall(W+'num')
                    if n.get(W+'numId') == numid), None)
        if num is None:
            cache[numid] = numid; return numid
        src_aid = num.find(W+'abstractNumId').get(W+'val')
        anum = next((a for a in src.numbering.findall(W+'abstractNum')
                     if a.get(W+'abstractNumId') == src_aid), None)
        new_aid = str(self.next_anum); self.next_anum += 1
        if anum is not None:
            a2 = copy.deepcopy(anum)
            a2.set(W+'abstractNumId', new_aid)
            for t in (W+'nsid', W+'tmpl'):
                for e in a2.findall(t): a2.remove(e)
            for e in a2.findall('{http://schemas.microsoft.com/office/word/2006/wordml}numStyleLink'):
                a2.remove(e)
            kids = list(self.numbering)
            last = -1
            for i, ch in enumerate(kids):
                if ch.tag == W+'abstractNum': last = i
            if last < 0:
                last = -1
                for i, ch in enumerate(kids):
                    if ch.tag == W+'numPicBullet': last = i
            self.numbering.insert(last + 1, a2)
        new_numid = str(self.next_num); self.next_num += 1
        n2 = ET.Element(W+'num'); n2.set(W+'numId', new_numid)
        ET.SubElement(n2, W+'abstractNumId').set(W+'val', new_aid)
        kids = list(self.numbering)
        last = -1
        for i, ch in enumerate(kids):
            if ch.tag in (W+'num', W+'abstractNum', W+'numPicBullet'): last = i
        self.numbering.insert(last + 1, n2)
        cache[numid] = new_numid
        return new_numid

    def ensure_style(self, src, sid):
        if not sid or sid in self.style_ids: return
        m = re.search(r'<w:style [^>]*w:styleId="%s"[ >].*?</w:style>' % re.escape(sid),
                      src.styles_xml, re.S)
        if m:
            self.extra_styles.append(m.group(0))
        self.style_ids.add(sid)

    # -------- nhận một phần tử từ nguồn
    def absorb(self, src, el, numcache):
        is_tbl = el.tag == W+'tbl'

        for parent in list(el.iter()):
            for ch in list(parent):
                if ch.tag in (W+'bookmarkStart', W+'bookmarkEnd', W+'proofErr',
                              W+'commentRangeStart', W+'commentRangeEnd',
                              W+'lastRenderedPageBreak', W+'sectPr',
                              W+'permStart', W+'permEnd'):
                    parent.remove(ch)
                elif ch.tag == W+'r' and ch.find(W+'commentReference') is not None:
                    parent.remove(ch)

        for e in el.iter():
            for k in list(e.attrib):
                if k.startswith(W+'rsid') or k in (W14+'paraId', W14+'textId'):
                    del e.attrib[k]

        for t in el.iter(W+'t'):
            if t.text:
                t.text = unicodedata.normalize('NFC', t.text)
        for t in el.iter(W+'instrText'):
            if t.text:
                t.text = unicodedata.normalize('NFC', t.text)

        drop = [W+'rFonts', W+'color', W+'lang', W+'highlight']
        if not is_tbl:
            drop += [W+'sz', W+'szCs']
        for rPr in el.iter(W+'rPr'):
            for t in drop:
                for e in rPr.findall(t): rPr.remove(e)

        for ps in el.iter(W+'pStyle'):   self.ensure_style(src, ps.get(W+'val'))
        for ts in el.iter(W+'tblStyle'): self.ensure_style(src, ts.get(W+'val'))

        for n in el.iter(W+'numId'):
            v = n.get(W+'val')
            if v and v != '0':
                n.set(W+'val', self.add_num(src, v, numcache))

        for blip in el.iter(A+'blip'):
            for attr in (R+'embed', R+'link'):
                rid = blip.get(attr)
                if rid and rid in src.rels and src.rels[rid][0] == IMGREL:
                    blip.set(attr, self.add_image(src, rid))
        for im in el.iter(VML+'imagedata'):
            rid = im.get(R+'id')
            if rid and rid in src.rels and src.rels[rid][0] == IMGREL:
                im.set(R+'id', self.add_image(src, rid))

        for dp in el.iter(WP+'docPr'):
            dp.set('id', str(self.next_docpr)); self.next_docpr += 1
        for cn in el.iter(PIC+'cNvPr'):
            cn.set('id', str(self.next_docpr)); self.next_docpr += 1

        self.clamp_images(el)
        return el

    def clamp_images(self, el):
        for ext in el.iter(WP+'extent'):
            try:
                cx, cy = int(ext.get('cx')), int(ext.get('cy'))
            except (TypeError, ValueError):
                continue
            if cx <= CONTENT_EMU: continue
            k = CONTENT_EMU / cx
            ext.set('cx', str(CONTENT_EMU)); ext.set('cy', str(int(cy * k)))
            for ae in el.iter(A+'ext'):
                try:
                    if int(ae.get('cx')) == cx:
                        ae.set('cx', str(CONTENT_EMU))
                        ae.set('cy', str(int(int(ae.get('cy')) * k)))
                except (TypeError, ValueError):
                    pass

# =============================================================== chuẩn hoá heading

RE_CHAP = re.compile(r'^\s*CHƯƠNG\s+\d+\b')
RE_NUM  = re.compile(r'^\s*(\d+(?:\.\d+)*)\s*\.?\s+(\S.*)$')

def normalize_headings(els):
    """Gán Heading1..4 cho các paragraph trông như tiêu đề có số."""
    for el in els:
        if el.tag != W+'p': continue
        t = txt(el).strip().lstrip('/').strip()
        if not t or len(t) > 150 or has_numpr(el): continue
        st = style_of(el)
        if st in ('Caption','CaptionFigure','CaptionTable'): continue
        if t.startswith(('Hình ', 'Bảng ')): continue
        if RE_CHAP.match(t):
            lvl = 1
        else:
            m = RE_NUM.match(t)
            if not m: continue
            lvl = len(m.group(1).split('.'))
            if lvl < 2 or lvl > 4: continue
            if m.group(2)[0].islower(): continue
        set_style(el, 'Heading%d' % lvl)
        drop_pPr(el, 'ind', 'jc', 'spacing', 'numPr')
        for r in el.iter(W+'r'):
            for ch in list(r):
                if ch.tag in (W+'br', W+'tab'): r.remove(ch)
        set_text(el, t)

# =============================================================== caption

RE_FIG = re.compile(r'^\s*Hình\s*(?:ảnh)?\s*(?:\d+(?:[.\-]\d+)*)?\s*[.:\-]?\s*(.*)$',
                    re.IGNORECASE | re.DOTALL)
RE_TBL = re.compile(r'^\s*Bảng\s*(?:\d+(?:[.\-]\d+)*)?\s*[.:\-]?\s*(.*)$',
                    re.IGNORECASE | re.DOTALL)

def _cap(text, kind, n):
    rest = (RE_FIG if kind == 'fig' else RE_TBL).match(text)
    rest = (rest.group(1) if rest else text).strip().lstrip('.:- ').strip()
    rest = re.sub(r'\s+', ' ', rest)
    if rest:
        rest = rest[0].upper() + rest[1:]
    return '%s %d. %s' % ('Hình' if kind == 'fig' else 'Bảng', n, rest)

def is_fig_caption(p, prev):
    t = txt(p).strip()
    if not t or has_image(p) or prev is None or not has_image(prev):
        return False
    return bool(re.match(r'^\s*Hình\b', t, re.I))


def split_image_captions(els):
    """Tách phần chữ 'Hình …' nằm chung paragraph với ảnh ra thành caption riêng."""
    out = []
    for el in els:
        out.append(el)
        if el.tag != W+'p' or not has_image(el):
            continue
        t = txt(el).strip()
        if not t or not re.match(r'^\s*(Hình|Bảng)\b', t, re.I):
            continue
        cap = ET.Element(W+'p')
        pPr = ET.SubElement(cap, W+'pPr')
        r = ET.SubElement(cap, W+'r')
        tt = ET.SubElement(r, W+'t'); tt.text = t; tt.set(XMLSP, 'preserve')
        for e in el.iter(W+'t'):
            e.text = ''
        out.append(cap)
    return out

def is_tbl_caption(p):
    t = txt(p).strip()
    return bool(t) and bool(re.match(r'^\s*Bảng\b', t, re.I))

def unwrap_caption_tables(els):
    """Bảng 1 dòng 1 ô chỉ chứa caption → biến thành paragraph caption."""
    out = []
    for el in els:
        if el.tag == W+'tbl':
            rows = el.findall(W+'tr')
            cells = rows[0].findall(W+'tc') if rows else []
            if len(rows) == 1 and len(cells) == 1:
                ps = cells[0].findall(W+'p')
                body = unicodedata.normalize('NFC', ' '.join(txt(p).strip() for p in ps)).strip()
                if body and re.match(r'^(Hình|Bảng)\b', body, re.I) and not has_image(el):
                    p = copy.deepcopy(ps[0])
                    set_text(p, body)
                    out.append(p)
                    continue
        out.append(el)
    return out

def fix_captions(els, state, log):
    """Đánh số lại Hình/Bảng theo thứ tự tài liệu, chuẩn style Caption,
    đưa caption bảng lên trước bảng và caption hình xuống sau hình."""
    out = []
    i = 0
    n = len(els)
    while i < n:
        el = els[i]

        # caption bảng đứng ngay TRƯỚC một bảng -> giữ nguyên vị trí, đánh số
        if el.tag == W+'p' and is_tbl_caption(el) and i + 1 < n and els[i+1].tag == W+'tbl':
            state['tbl'] += 1
            old = txt(el).strip()
            new = _cap(old, 'tbl', state['tbl'])
            log.append(('tbl', old, new))
            set_text(el, new); set_style(el, 'CaptionTable')
            drop_pPr(el, 'numPr', 'ind')
            out.append(el); out.append(els[i+1]); i += 2; continue

        # caption bảng đứng ngay SAU một bảng -> chuyển lên trước bảng
        if el.tag == W+'tbl' and i + 1 < n and els[i+1].tag == W+'p' and is_tbl_caption(els[i+1]):
            cap = els[i+1]
            state['tbl'] += 1
            old = txt(cap).strip()
            new = _cap(old, 'tbl', state['tbl'])
            log.append(('tbl', old, new))
            set_text(cap, new); set_style(cap, 'CaptionTable')
            drop_pPr(cap, 'numPr', 'ind')
            out.append(cap); out.append(el); i += 2; continue

        # bảng không có caption -> tự thêm
        if el.tag == W+'tbl':
            state['tbl'] += 1
            cap = ET.Element(W+'p')
            set_style(cap, 'CaptionTable')
            r = ET.SubElement(cap, W+'r'); t = ET.SubElement(r, W+'t')
            t.text = 'Bảng %d. ❓ CẦN BỔ SUNG TÊN BẢNG' % state['tbl']
            t.set(XMLSP, 'preserve')
            log.append(('tbl', '(không có)', t.text))
            out.append(cap); out.append(el); i += 1; continue

        # caption hình
        if el.tag == W+'p' and is_fig_caption(el, els[i-1] if i else None):
            state['fig'] += 1
            old = txt(el).strip()
            new = _cap(old, 'fig', state['fig'])
            log.append(('fig', old, new))
            set_text(el, new); set_style(el, 'CaptionFigure')
            drop_pPr(el, 'numPr', 'ind')
            out.append(el); i += 1; continue

        out.append(el); i += 1
    return out

def fix_figure_order(els):
    """Nếu caption hình nằm TRƯỚC paragraph chứa ảnh thì đổi chỗ."""
    out = list(els)
    for i in range(len(out) - 1):
        a, b = out[i], out[i+1]
        if (a.tag == W+'p' and style_of(a) == 'CaptionFigure'
                and txt(a).strip().startswith('Hình ')
                and b.tag == W+'p' and has_image(b)):
            out[i], out[i+1] = b, a
    return out

PPR_AFTER_JC = (W+'textDirection', W+'textAlignment', W+'textboxTightWrap',
                W+'outlineLvl', W+'divId', W+'cnfStyle', W+'rPr', W+'sectPr',
                W+'pPrChange')

def add_pPr_jc(p, val='center'):
    pPr = p.find(W+'pPr')
    if pPr is None:
        pPr = ET.Element(W+'pPr'); p.insert(0, pPr)
    for e in pPr.findall(W+'jc'): pPr.remove(e)
    jc = ET.Element(W+'jc'); jc.set(W+'val', val)
    idx = len(list(pPr))
    for i, ch in enumerate(list(pPr)):
        if ch.tag in PPR_AFTER_JC:
            idx = i; break
    pPr.insert(idx, jc)


def center_image_paragraphs(els):
    for el in els:
        if el.tag == W+'p' and has_image(el) and txt(el).strip() == '':
            drop_pPr(el, 'ind')
            add_pPr_jc(el, 'center')

def drop_empty(els):
    out = []
    for el in els:
        if (el.tag == W+'p' and not has_image(el)
                and txt(el).strip().strip('/').strip() == ''
                and el.find(W+'pPr/'+W+'numPr') is None):
            continue
        out.append(el)
    return out

RE_OLDLABEL = re.compile(r'^\s*(?:Hình|Bảng)\s*(?:ảnh)?\s*(\d+(?:[.\-]\d+)*)', re.I)

def old_label(text):
    m = RE_OLDLABEL.match(text)
    return m.group(1) if m else None

def remap_refs(els, fmap, tmap):
    """Sửa các câu dẫn chiếu kiểu 'tại Hình 13' trong thân bài."""
    def sub(mo):
        kind, lab = mo.group(1), mo.group(2)
        m = fmap if kind.lower() == 'hình' else tmap
        return '%s %s' % (kind, m[lab]) if lab in m else mo.group(0)
    for el in els:
        if el.tag != W+'p': continue
        if style_of(el) in ('Caption', 'CaptionFigure', 'CaptionTable'): continue
        for t in el.iter(W+'t'):
            if not t.text: continue
            n = re.sub(r'\b(Hình|Bảng)\s+(\d+(?:[.\-]\d+)*)\b', sub, t.text)
            if n != t.text:
                t.text = n; t.set(XMLSP, 'preserve')

# =============================================================== phần đầu báo cáo

NSDECL = ('xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main" '
          'xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships" '
          'xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" '
          'xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing" '
          'xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture"')

def frag(xml):
    """Phân tích một đoạn XML gồm nhiều paragraph, trả về list phần tử."""
    root = ET.fromstring('<root %s>%s</root>' % (NSDECL, xml))
    return list(root)

def esc(s):
    return (s.replace('&', '&amp;').replace('<', '&lt;').replace('>', '&gt;'))

def P(text='', bold=False, size=None, align='center', space_after=0,
      space_before=0, style=None, caps=False, pbb=False):
    rpr = ''
    if bold: rpr += '<w:b/><w:bCs/>'
    if size: rpr += '<w:sz w:val="%d"/><w:szCs w:val="%d"/>' % (size, size)
    if caps: rpr += '<w:caps/>'
    rpr = '<w:rPr>%s</w:rPr>' % rpr if rpr else ''
    ppr = ''
    if style: ppr += '<w:pStyle w:val="%s"/>' % style
    if pbb: ppr += '<w:pageBreakBefore/>'
    ppr += '<w:spacing w:before="%d" w:after="%d"/>' % (space_before, space_after)
    ppr += '<w:ind w:firstLine="0"/>'
    ppr += '<w:jc w:val="%s"/>' % align
    if rpr: ppr += rpr
    run = ''
    if text:
        run = '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r>' % (rpr, esc(text))
    return '<w:p><w:pPr>%s</w:pPr>%s</w:p>' % (ppr, run)

def PAGEBREAK():
    return '<w:p><w:pPr><w:spacing w:before="0" w:after="0"/></w:pPr><w:r><w:br w:type="page"/></w:r></w:p>'

def LOGO(rid, cx, cy):
    return ('<w:p><w:pPr><w:spacing w:before="120" w:after="120"/><w:ind w:firstLine="0"/>'
            '<w:jc w:val="center"/></w:pPr><w:r><w:drawing>'
            '<wp:inline distT="0" distB="0" distL="0" distR="0">'
            '<wp:extent cx="%d" cy="%d"/><wp:effectExtent l="0" t="0" r="0" b="0"/>'
            '<wp:docPr id="9001" name="Logo UIT"/>'
            '<wp:cNvGraphicFramePr><a:graphicFrameLocks noChangeAspect="1"/></wp:cNvGraphicFramePr>'
            '<a:graphic><a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">'
            '<pic:pic><pic:nvPicPr><pic:cNvPr id="9002" name="logo"/><pic:cNvPicPr/></pic:nvPicPr>'
            '<pic:blipFill><a:blip r:embed="%s"/><a:stretch><a:fillRect/></a:stretch></pic:blipFill>'
            '<pic:spPr><a:xfrm><a:off x="0" y="0"/><a:ext cx="%d" cy="%d"/></a:xfrm>'
            '<a:prstGeom prst="rect"><a:avLst/></a:prstGeom></pic:spPr></pic:pic>'
            '</a:graphicData></a:graphic></wp:inline></w:drawing></w:r></w:p>'
            % (cx, cy, rid, cx, cy))

def TOCFIELD(instr, hint):
    # dấu kết đoạn để cỡ 1pt: nếu Word để lại một đoạn rỗng sau khi sinh mục lục
    # thì nó cũng không đủ cao để đẩy sang trang mới
    return ('<w:p><w:pPr><w:spacing w:before="0" w:after="0" w:line="240" '
            'w:lineRule="auto"/><w:ind w:firstLine="0"/>'
            '<w:jc w:val="left"/><w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>'
            '<w:r><w:fldChar w:fldCharType="begin" w:dirty="true"/></w:r>'
            '<w:r><w:instrText xml:space="preserve"> %s </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
            '<w:r><w:rPr><w:i/><w:color w:val="808080"/></w:rPr>'
            '<w:t xml:space="preserve">%s</w:t></w:r>'
            '<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>' % (instr, esc(hint)))

MEMBERS = [
    ('1',  '25730081', 'Nguyễn Quốc Trung',      ''),
    ('2',  '25730091', 'Phạm Thị Thanh Tuyền',   ''),
    ('3',  '25730092', 'Nguyễn Thị Thu Uyên',    ''),
    ('4',  '25730080', 'Nguyễn Đức Trung',       ''),
    ('5',  '25730093', 'Kiều Quang Việt',        ''),
    ('6',  '25730009', 'Phạm Anh',               ''),
    ('7',  '25730074', 'Nguyễn Trần Minh Thuận', ''),
    ('8',  '25730007', 'Đồng Nguyễn Vũ Anh',     ''),
    ('9',  '26210180', 'Nguyễn Nhân Thịnh',      ''),
]

def MEMBER_TABLE():
    widths = [900, 1900, 4100, 2460]
    def cell(text, bold=False, w=0):
        rpr = '<w:rPr><w:b/><w:bCs/></w:rPr>' if bold else ''
        return ('<w:tc><w:tcPr><w:tcW w:w="%d" w:type="dxa"/>'
                '<w:vAlign w:val="center"/></w:tcPr>'
                '<w:p><w:pPr><w:spacing w:before="40" w:after="40"/>'
                '<w:ind w:firstLine="0"/><w:jc w:val="center"/>%s</w:pPr>'
                '<w:r>%s<w:t xml:space="preserve">%s</w:t></w:r></w:p></w:tc>'
                % (w, rpr, rpr, esc(text)))
    rows = ['<w:tr><w:trPr><w:tblHeader/></w:trPr>' +
            ''.join(cell(h, True, w) for h, w in
                    zip(['STT', 'MSSV', 'Họ và tên', 'Chức vụ'], widths)) + '</w:tr>']
    for stt, mssv, ten, chucvu in MEMBERS:
        rows.append('<w:tr>' + ''.join(cell(v, False, w) for v, w in
                    zip([stt, mssv, ten, chucvu], widths)) + '</w:tr>')
    borders = ''.join('<w:%s w:val="single" w:sz="4" w:space="0" w:color="auto"/>' % b
                      for b in ('top', 'left', 'bottom', 'right', 'insideH', 'insideV'))
    return ('<w:tbl><w:tblPr><w:tblW w:w="9360" w:type="dxa"/>'
            '<w:jc w:val="center"/><w:tblBorders>%s</w:tblBorders>'
            '<w:tblLayout w:type="fixed"/></w:tblPr>'
            '<w:tblGrid>%s</w:tblGrid>%s</w:tbl>'
            % (borders, ''.join('<w:gridCol w:w="%d"/>' % w for w in widths), ''.join(rows)))

SECT_FRONT = ('<w:sectPr><w:pgSz w:w="12240" w:h="15840"/>'
              '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" '
              'w:header="720" w:footer="720" w:gutter="0"/>'
              '<w:pgBorders w:display="firstPage" w:offsetFrom="page">'
              '<w:top w:val="thinThickSmallGap" w:sz="24" w:space="24" w:color="auto"/>'
              '<w:left w:val="thinThickSmallGap" w:sz="24" w:space="24" w:color="auto"/>'
              '<w:bottom w:val="thickThinSmallGap" w:sz="24" w:space="24" w:color="auto"/>'
              '<w:right w:val="thickThinSmallGap" w:sz="24" w:space="24" w:color="auto"/>'
              '</w:pgBorders><w:cols w:space="720"/><w:titlePg/></w:sectPr>')

SECT_BODY = ('<w:sectPr><w:headerReference w:type="default" r:id="rIdHdr"/>'
             '<w:footerReference w:type="default" r:id="rIdFtr"/>'
             '<w:pgSz w:w="12240" w:h="15840"/>'
             '<w:pgMar w:top="1440" w:right="1440" w:bottom="1440" w:left="1440" '
             'w:header="567" w:footer="567" w:gutter="0"/>'
             '<w:pgNumType w:start="1"/><w:cols w:space="720"/></w:sectPr>')

def front_matter(logo_rid, logo_cx, logo_cy):
    xml = []
    # --- trang bìa
    xml += [P('ĐẠI HỌC QUỐC GIA THÀNH PHỐ HỒ CHÍ MINH', True, 26, space_before=240),
            P('TRƯỜNG ĐẠI HỌC CÔNG NGHỆ THÔNG TIN', True, 26),
            P('TRUNG TÂM PHÁT TRIỂN CÔNG NGHỆ THÔNG TIN', True, 26),
            LOGO(logo_rid, logo_cx, logo_cy),
            P('BÁO CÁO ĐỒ ÁN CUỐI KỲ', True, 32, space_before=240),
            P('MÔN CƠ SỞ HẠ TẦNG CÔNG NGHỆ THÔNG TIN', True, 28, space_after=240),
            P('ĐỀ TÀI:', True, 26),
            P('KHẢO SÁT CƠ SỞ HẠ TẦNG CÔNG NGHỆ THÔNG TIN', True, 30),
            P('PHỤC VỤ CÔNG TÁC KHÁM CHỮA BỆNH TẠI', True, 30),
            P('BỆNH VIỆN NGUYỄN TRI PHƯƠNG (TP. HỒ CHÍ MINH)', True, 30, space_after=360),
            P('MÃ LỚP: IE101.F31.CN1.CNTT', True, 26),
            P('GVHD: ThS. ĐỖ MINH TIẾN', True, 26),
            P('Nhóm sinh viên thực hiện: NHÓM 10', True, 26, space_after=360),
            P('TP. Hồ Chí Minh, tháng 10 năm 2026', False, 26)]
    # --- nhận xét của giảng viên
    xml += [P('NHẬN XÉT CỦA GIẢNG VIÊN HƯỚNG DẪN', True, 28, space_after=240, pbb=True)]
    xml += [P('.' * 92, False, 26, align='both', space_before=0, space_after=120)
            for _ in range(14)]
    xml += [P('TP. Hồ Chí Minh, ngày ….. tháng ….. năm ………', False, 26,
              align='right', space_before=360),
            P('Giảng viên hướng dẫn', True, 26, align='right'),
            P('(Ký và ghi rõ họ tên)', False, 24, align='right')]
    # --- thành viên nhóm
    xml += [P('THÀNH VIÊN NHÓM 10', True, 28, space_after=240, pbb=True),
            MEMBER_TABLE()]
    # --- mục lục
    xml += [P('MỤC LỤC', True, 28, space_after=240, pbb=True),
            TOCFIELD('TOC \\h \\u \\z \\t "Heading 1,1,Heading 2,2,Heading 3,3,Heading 4,4"',
                     'Bấm chuột phải vào đây → Update Field để sinh mục lục '
                     '(hoặc Ctrl/Cmd + A rồi F9).')]
    # --- danh mục hình ảnh
    xml += [P('DANH MỤC HÌNH ẢNH', True, 28, space_after=240, pbb=True),
            TOCFIELD('TOC \\h \\z \\t "Caption Figure,1"',
                     'Bấm chuột phải vào đây → Update Field để sinh danh mục hình.')]
    # --- danh mục bảng biểu
    xml += [P('DANH MỤC BẢNG BIỂU', True, 28, space_after=240, pbb=True),
            TOCFIELD('TOC \\h \\z \\t "Caption Table,1"',
                     'Bấm chuột phải vào đây → Update Field để sinh danh mục bảng.')]
    els = frag(''.join(xml))
    # gắn sectPr của phần đầu vào paragraph cuối
    last = els[-1]
    pPr = last.find(W+'pPr')
    pPr.append(ET.fromstring('<root %s>%s</root>' % (NSDECL, SECT_FRONT))[0]
               if False else ET.fromstring(SECT_FRONT.replace('<w:sectPr>',
                   '<w:sectPr %s>' % NSDECL)))
    return els

# =============================================================== đóng gói

CT = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
<Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
<Default Extension="xml" ContentType="application/xml"/>
<Default Extension="png" ContentType="image/png"/>
<Default Extension="jpeg" ContentType="image/jpeg"/>
<Default Extension="jpg" ContentType="image/jpeg"/>
<Default Extension="gif" ContentType="image/gif"/>
<Default Extension="emf" ContentType="image/x-emf"/>
<Default Extension="wmf" ContentType="image/x-wmf"/>
<Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
<Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
<Override PartName="/word/numbering.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.numbering+xml"/>
<Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
<Override PartName="/word/webSettings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.webSettings+xml"/>
<Override PartName="/word/fontTable.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.fontTable+xml"/>
<Override PartName="/word/footnotes.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml"/>
<Override PartName="/word/endnotes.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.endnotes+xml"/>
<Override PartName="/word/header2.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.header+xml"/>
<Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>
<Override PartName="/word/theme/theme1.xml" ContentType="application/vnd.openxmlformats-officedocument.theme+xml"/>
<Override PartName="/docProps/core.xml" ContentType="application/vnd.openxmlformats-package.core-properties+xml"/>
<Override PartName="/docProps/app.xml" ContentType="application/vnd.openxmlformats-officedocument.extended-properties+xml"/>
</Types>'''

PKG_RELS = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
<Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
<Relationship Id="rId2" Type="http://schemas.openxmlformats.org/package/2006/relationships/metadata/core-properties" Target="docProps/core.xml"/>
<Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/extended-properties" Target="docProps/app.xml"/>
</Relationships>'''

HEADER_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:hdr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:p><w:pPr><w:pBdr><w:bottom w:val="single" w:sz="4" w:space="1" w:color="auto"/></w:pBdr>
<w:spacing w:before="0" w:after="0"/><w:ind w:firstLine="0"/><w:jc w:val="left"/>
<w:rPr><w:i/><w:iCs/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr></w:pPr>
<w:r><w:rPr><w:i/><w:iCs/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr>
<w:t xml:space="preserve">IE101.F31.CN1.CNTT – Cơ sở hạ tầng Công nghệ thông tin</w:t></w:r>
<w:r><w:rPr><w:i/><w:iCs/><w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr><w:tab/>
<w:t xml:space="preserve">Đồ án môn học – Nhóm 10</w:t></w:r></w:p>
</w:hdr>'''

FOOTER_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
<w:p><w:pPr><w:spacing w:before="0" w:after="0"/><w:ind w:firstLine="0"/>
<w:jc w:val="center"/><w:rPr><w:sz w:val="22"/></w:rPr></w:pPr>
<w:r><w:fldChar w:fldCharType="begin"/></w:r>
<w:r><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>
<w:r><w:fldChar w:fldCharType="separate"/></w:r>
<w:r><w:rPr><w:sz w:val="22"/></w:rPr><w:t>1</w:t></w:r>
<w:r><w:fldChar w:fldCharType="end"/></w:r></w:p>
</w:ftr>'''

EXTRA_STYLE_DEFS = (
    '<w:style w:type="paragraph" w:customStyle="1" w:styleId="CaptionFigure">'
    '<w:name w:val="Caption Figure"/><w:basedOn w:val="Caption"/>'
    '<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext w:val="0"/>'
    '<w:spacing w:before="60" w:after="240"/><w:ind w:firstLine="0"/>'
    '<w:jc w:val="center"/></w:pPr></w:style>'
    '<w:style w:type="paragraph" w:customStyle="1" w:styleId="CaptionTable">'
    '<w:name w:val="Caption Table"/><w:basedOn w:val="Caption"/>'
    '<w:next w:val="Normal"/><w:qFormat/><w:pPr><w:keepNext/>'
    '<w:spacing w:before="240" w:after="60"/><w:ind w:firstLine="0"/>'
    '<w:jc w:val="center"/></w:pPr></w:style>'
)

def xml_bytes(el, extra_ns=''):
    for pfx, uri in [('w', W), ('r', R), ('a', A), ('wp', WP), ('pic', PIC)]:
        pass
    return ET.tostring(el, encoding='utf-8')

def write_package(out_path, builder, body_els, logo_bytes):
    ref = builder.ref

    # ---- document.xml
    for pfx, uri in builder.nsmap.items():
        ET.register_namespace(pfx, uri)
    body = ET.Element(W+'body')
    for e in body_els:
        body.append(e)
    body.append(ET.fromstring(SECT_BODY.replace('<w:sectPr>', '<w:sectPr %s>' % NSDECL)))

    body_xml = ET.tostring(body, encoding='unicode')
    m = re.match(r'(<w:document\b[^>]*>)', builder.ref_doc_raw.split('?>', 1)[1].lstrip())
    root_open = m.group(1)
    doc_xml = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
               + root_open + body_xml + '</w:document>')

    # ---- rels của document
    rels = ['<?xml version="1.0" encoding="UTF-8" standalone="yes"?>',
            '<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">']
    base = 'http://schemas.openxmlformats.org/officeDocument/2006/relationships/'
    for rid, typ, tgt in [('rId1', 'styles', 'styles.xml'),
                          ('rId2', 'numbering', 'numbering.xml'),
                          ('rId3', 'settings', 'settings.xml'),
                          ('rId4', 'webSettings', 'webSettings.xml'),
                          ('rId5', 'fontTable', 'fontTable.xml'),
                          ('rId6', 'footnotes', 'footnotes.xml'),
                          ('rId7', 'endnotes', 'endnotes.xml'),
                          ('rId8', 'theme', 'theme/theme1.xml'),
                          ('rIdHdr', 'header', 'header2.xml'),
                          ('rIdFtr', 'footer', 'footer1.xml')]:
        rels.append('<Relationship Id="%s" Type="%s%s" Target="%s"/>' % (rid, base, typ, tgt))
    rels.append('<Relationship Id="rIdLogo" Type="%simage" Target="media/logo.png"/>' % base)
    for part, data, rid in builder.media:
        rels.append('<Relationship Id="%s" Type="%simage" Target="%s"/>' % (rid, base, part))
    rels.append('</Relationships>')

    # ---- styles.xml
    styles = builder.ref_styles_xml
    extra = EXTRA_STYLE_DEFS + ''.join(builder.extra_styles)
    styles = styles.replace('</w:styles>', extra + '</w:styles>')

    # ---- settings.xml: bật tự cập nhật field khi mở
    settings = ref.read('word/settings.xml').decode('utf-8')
    settings = re.sub(r'<w:updateFields[^/]*/>', '', settings)
    anchor = None
    for tag in ('<w:hdrShapeDefaults', '<w:footnotePr', '<w:endnotePr',
                '<w:compat', '<w:docVars', '<w:rsids', '<w:themeFontLang',
                '<w:clrSchemeMapping', '</w:settings>'):
        i = settings.find(tag)
        if i >= 0:
            anchor = i; break
    settings = settings[:anchor] + '<w:updateFields w:val="true"/>' + settings[anchor:]
    for part in ('rsids',):
        settings = re.sub(r'<w:%s>.*?</w:%s>' % (part, part), '', settings, flags=re.S)

    core = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
            '<cp:coreProperties '
            'xmlns:cp="http://schemas.openxmlformats.org/package/2006/metadata/core-properties" '
            'xmlns:dc="http://purl.org/dc/elements/1.1/" '
            'xmlns:dcterms="http://purl.org/dc/terms/" '
            'xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance">'
            '<dc:title>Khảo sát cơ sở hạ tầng CNTT phục vụ công tác khám chữa bệnh '
            'tại Bệnh viện Nguyễn Tri Phương</dc:title>'
            '<dc:creator>Nhóm 10 – IE101.F31.CN1.CNTT</dc:creator>'
            '<cp:lastModifiedBy>Nhóm 10</cp:lastModifiedBy>'
            '<cp:revision>1</cp:revision></cp:coreProperties>')
    app = ('<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
           '<Properties xmlns="http://schemas.openxmlformats.org/officeDocument/2006/'
           'extended-properties" xmlns:vt="http://schemas.openxmlformats.org/'
           'officeDocument/2006/docPropsVTypes"><Application>Microsoft Office Word'
           '</Application><Company></Company></Properties>')

    with zipfile.ZipFile(out_path, 'w', zipfile.ZIP_DEFLATED) as z:
        z.writestr('[Content_Types].xml', CT)
        z.writestr('_rels/.rels', PKG_RELS)
        z.writestr('word/document.xml', doc_xml)
        z.writestr('word/_rels/document.xml.rels', '\n'.join(rels))
        z.writestr('word/styles.xml', styles)
        num_body = ET.tostring(builder.numbering, encoding='unicode')
        num_open = re.match(r'(<w:numbering\b[^>]*>)',
                            builder.numbering_raw.split('?>', 1)[1].lstrip()).group(1)
        num_inner = num_body[num_body.index('>') + 1: num_body.rindex('</')]
        z.writestr('word/numbering.xml',
                   '<?xml version="1.0" encoding="UTF-8" standalone="yes"?>\n'
                   + num_open + num_inner + '</w:numbering>')
        z.writestr('word/settings.xml', settings)
        z.writestr('word/header2.xml', HEADER_XML)
        z.writestr('word/footer1.xml', FOOTER_XML)
        for p in ('word/webSettings.xml', 'word/fontTable.xml',
                  'word/footnotes.xml', 'word/endnotes.xml', 'word/theme/theme1.xml'):
            z.writestr(p, ref.read(p))
        z.writestr('docProps/core.xml', core)
        z.writestr('docProps/app.xml', app)
        z.writestr('word/media/logo.png', logo_bytes)
        for part, data, rid in builder.media:
            z.writestr('word/' + part, data)

# =============================================================== main

TR = 'team-reports/'
SEGMENTS = [
    ('CHƯƠNG 1', TR+'Chương 1 & Chương 5.docx',  'CHƯƠNG 1.', 'CHƯƠNG 5.'),
    ('CHƯƠNG 2', TR+'Chương 2 - Mục 2.1 2.2.docx', 'CHƯƠNG 2.', None),
    ('  2.3',    TR+'Chương 2 - Mục 2.3.docx',   '2.3. Hạ tầng phần mềm', 'PHẦN D.'),
    ('  2.4',    TR+'Chương 2 - Mục 2.4.docx',   '2.4. Giải pháp hạ tầng mạng', None),
    ('  2.5',    TR+'Chương 2 - Mục 2.5.docx',   '2.5. Công tác quản trị', None),
    ('CHƯƠNG 3', TR+'Chương 3.docx',             'CHƯƠNG 3.', None),
    ('CHƯƠNG 4', TR+'Chương 4.docx',             'CHƯƠNG 4.', None),
    ('CHƯƠNG 5', TR+'Chương 1 & Chương 5.docx',  'CHƯƠNG 5.', None),
]

REFS_TAIL = (
    P('TÀI LIỆU THAM KHẢO', True, 28, align='left', space_before=0, space_after=240,
      style='Heading1', pbb=True)
    + P('❓ CẦN BỔ SUNG — không file chương nào của nhóm có mục tài liệu tham khảo, '
        'nên phần này để trống. Mỗi thành viên bổ sung nguồn đã dùng cho phần mình viết '
        '(văn bản pháp quy, website bệnh viện, tài liệu nhà cung cấp), đánh số [1], [2]… '
        'và đối chiếu với các trích dẫn trong thân bài.',
        False, 26, align='both', space_after=120)
)

def main():
    here = os.path.dirname(os.path.abspath(__file__))
    docs = sys.argv[1]
    out  = sys.argv[2]
    b = Builder(os.path.join(docs, 'Reference_Report.docx'))

    logo_bytes = zipfile.ZipFile(os.path.join(docs, TR+'Chương 2 - Mục 2.4.docx')) \
                        .read('word/media/image1.png')
    LOGO_CX = int(2.1 * 914400)
    LOGO_CY = int(LOGO_CX * 473 / 853)

    state = {'fig': 0, 'tbl': 0}
    all_els = []
    report = []

    for name, rel, start, end in SEGMENTS:
        src = Source(os.path.join(docs, rel))
        els = src.slice(start, end)
        numcache = {}
        els = [b.absorb(src, e, numcache) for e in els]
        els = unwrap_caption_tables(els)
        els = split_image_captions(els)
        els = drop_empty(els)
        normalize_headings(els)
        center_image_paragraphs(els)
        f0, t0 = state['fig'], state['tbl']
        log = []
        els = fix_captions(els, state, log)
        fmap, tmap = {}, {}
        for kind, old, new in log:
            lab = old_label(old)
            num = int(re.match(r'^(?:Hình|Bảng)\s+(\d+)', new).group(1))
            if lab:
                (fmap if kind == 'fig' else tmap)[lab] = num
        remap_refs(els, fmap, tmap)
        # ngắt trang trước mỗi chương
        if name.startswith('CHƯƠNG') and all_els and els:
            add_page_break_before(els[0])
        all_els += els
        report.append((name, os.path.basename(rel), len(els),
                       state['fig'] - f0, state['tbl'] - t0, log))

    all_els += frag(REFS_TAIL)

    front = front_matter('rIdLogo', LOGO_CX, LOGO_CY)
    write_package(out, b, front + all_els, logo_bytes)

    # ---- báo cáo ra màn hình
    print('=' * 78)
    for name, f, n, nf, nt, log in report:
        print('%-10s %-34s %3d phần tử  %2d hình  %2d bảng' % (name, f[:34], n, nf, nt))
    print('=' * 78)
    print('Tổng: %d hình, %d bảng' % (state['fig'], state['tbl']))
    print('Ảnh nhúng: %d  ·  numbering: %d danh sách' %
          (len(b.media), b.next_num - 1))
    print('\n--- ĐÁNH SỐ LẠI ---')
    for name, f, n, nf, nt, log in report:
        if not log: continue
        print('\n[%s]' % name)
        for kind, old, new in log:
            print('   %-62s -> %s' % (old[:62], new[:70]))

if __name__ == '__main__':
    main()
