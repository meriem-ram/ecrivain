"""
تحويل الكتل (blocks) إلى ملف Word عربي من اليمين إلى اليسار بخط Traditional Arabic.
"""

from __future__ import annotations

import io

from django.conf import settings
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_BREAK
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

FONT = getattr(settings, "KATIB_DOCX_FONT", "Traditional Arabic")
SIZE = getattr(settings, "KATIB_DOCX_FONT_SIZE", 16)

# ملاحظة مهمة: في الفقرات ذات الاتجاه من اليمين إلى اليسار (w:bidi) يفسّر Word وLibreOffice
# القيمتين left/right منطقيا (بداية/نهاية السطر)، لذا "left" تعني يمين الصفحة و"right" تعني يسارها.
# المفاتيح هنا تعبّر عن الموضع الفعلي على الورقة.
ALIGN = {
    "right": WD_ALIGN_PARAGRAPH.LEFT,   # يمين الصفحة فعليا
    "left": WD_ALIGN_PARAGRAPH.RIGHT,   # يسار الصفحة فعليا
    "center": WD_ALIGN_PARAGRAPH.CENTER,
    "justify": WD_ALIGN_PARAGRAPH.JUSTIFY,
}


def _set_rtl_paragraph(p):
    pPr = p._p.get_or_add_pPr()
    bidi = pPr.find(qn("w:bidi"))
    if bidi is None:
        bidi = OxmlElement("w:bidi")
        pPr.append(bidi)
    bidi.set(qn("w:val"), "1")


def _style_run(run, bold=False, size=None, underline=False):
    run.font.name = FONT
    run.font.size = Pt(size or SIZE)
    run.font.bold = bold
    run.font.underline = underline
    rPr = run._r.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rFonts.set(qn(attr), FONT)
    # حجم الخط للنص المركب (العربية)
    szCs = rPr.find(qn("w:szCs"))
    if szCs is None:
        szCs = OxmlElement("w:szCs")
        rPr.append(szCs)
    szCs.set(qn("w:val"), str(int((size or SIZE) * 2)))
    if bold:
        bCs = rPr.find(qn("w:bCs"))
        if bCs is None:
            rPr.append(OxmlElement("w:bCs"))
    rtl = rPr.find(qn("w:rtl"))
    if rtl is None:
        rPr.append(OxmlElement("w:rtl"))


def _para(container, text="", align="right", bold=False, size=None, underline=False, first_indent=False, space_after=4, space_before=0, label=None):
    p = container.add_paragraph()
    _set_rtl_paragraph(p)
    p.alignment = ALIGN[align]
    pf = p.paragraph_format
    pf.space_after = Pt(space_after)
    pf.space_before = Pt(space_before)
    pf.line_spacing = 1.0
    if first_indent:
        pf.first_line_indent = Cm(1.25)
    if label:
        r = p.add_run(label + " ")
        _style_run(r, bold=True, size=size, underline=True)
    if text:
        r = p.add_run(text)
        _style_run(r, bold=bold, size=size, underline=underline)
    return p


def _multi(container, text, **kw):
    """نص متعدد الأسطر → فقرة لكل سطر."""
    lines = [l for l in (text or "").split("\n")]
    if not lines:
        lines = [""]
    for i, line in enumerate(lines):
        kw2 = dict(kw)
        if i > 0:
            kw2.pop("label", None)
            kw2["first_indent"] = kw.get("first_indent", False) and False
        _para(container, line, **kw2)


def _two_col_table(doc, right_text, left_text, right_align="right", left_align="left", bold_right=False, bold_left=False, size=None):
    table = doc.add_table(rows=1, cols=2)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    tblPr = table._tbl.tblPr
    bidi = OxmlElement("w:bidiVisual")
    tblPr.append(bidi)
    # بلا حدود
    borders = OxmlElement("w:tblBorders")
    for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
        el = OxmlElement(f"w:{edge}")
        el.set(qn("w:val"), "nil")
        borders.append(el)
    tblPr.append(borders)
    # عرض ثابت على كامل الصفحة حتى يظهر التاريخ في أقصى اليسار
    table.autofit = False
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    tblW = tblPr.find(qn("w:tblW"))
    if tblW is None:
        tblW = OxmlElement("w:tblW")
        tblPr.append(tblW)
    tblW.set(qn("w:type"), "dxa")
    tblW.set(qn("w:w"), str(int(17 * 567)))
    right_cell, left_cell = table.rows[0].cells
    for cell, w in ((right_cell, 9.5), (left_cell, 7.5)):
        cell.width = Cm(w)
        tcPr = cell._tc.get_or_add_tcPr()
        tcW = tcPr.find(qn("w:tcW"))
        if tcW is None:
            tcW = OxmlElement("w:tcW")
            tcPr.append(tcW)
        tcW.set(qn("w:type"), "dxa")
        tcW.set(qn("w:w"), str(int(w * 567)))
    # إزالة الفقرة الفارغة الافتراضية
    for cell, text, align, bold in ((right_cell, right_text, right_align, bold_right), (left_cell, left_text, left_align, bold_left)):
        cell.paragraphs[0]._p.getparent().remove(cell.paragraphs[0]._p)
        if text:
            for line in text.split("\n"):
                _para(cell, line, align=align, bold=bold, size=size, space_after=0)
        else:
            _para(cell, "", align=align, space_after=0)
    return table


def _dotted(n=18):
    return "." * n


def build_docx(blocks: list[dict]) -> bytes:
    doc = Document()
    # صفحة A4 وهوامش
    for s in doc.sections:
        s.page_width = Cm(21)
        s.page_height = Cm(29.7)
        s.top_margin = Cm(1.5)
        s.bottom_margin = Cm(1.5)
        s.left_margin = Cm(2)
        s.right_margin = Cm(2)
    # الخط الافتراضي
    normal = doc.styles["Normal"]
    normal.font.name = FONT
    normal.font.size = Pt(SIZE)
    rpr = normal.element.get_or_add_rPr()
    rf = rpr.find(qn("w:rFonts"))
    if rf is None:
        rf = OxmlElement("w:rFonts")
        rpr.insert(0, rf)
    for attr in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
        rf.set(qn(attr), FONT)

    for b in blocks:
        style = b.get("style")
        text = (b.get("text") or "").strip("\n")
        left = (b.get("left") or "").strip("\n")
        label = b.get("label") or ""

        if style == "court_header":
            _two_col_table(doc, text, left, right_align="right", left_align="left", bold_right=True, bold_left=True)
            _para(doc, "", space_after=2)
        elif style == "two_cols":
            _two_col_table(doc, text, left, right_align="right", left_align="left", bold_right=True, bold_left=True)
        elif style == "date_left":
            _para(doc, text, align="left", bold=True, space_after=6)
        elif style == "recipient":
            _multi(doc, text, align="left", bold=True, space_after=10)
        elif style == "title":
            _para(doc, text, align="center", bold=True, size=SIZE + 4, underline=True, space_before=6, space_after=10)
        elif style == "subtitle":
            _multi(doc, text, align="center", bold=True, space_after=8)
        elif style == "party":
            # «لفائدة: فلان .......... شاكي»
            t = text + ("  " + _dotted() + " " + label if label else "")
            _para(doc, t, align="right", bold=True, space_after=0)
        elif style == "party_name":
            _para(doc, text, align="right", bold=True, space_after=0)
        elif style == "party_line":
            _para(doc, text, align="right", space_after=0)
        elif style == "party_role":
            _para(doc, f"{_dotted(22)} {text} {_dotted(22)}", align="center", bold=True, space_after=4)
        elif style == "subject":
            lines = text.split("\n")
            for i, line in enumerate(lines):
                _para(doc, line, align="center", bold=True, underline=(i == 0), space_before=8 if i == 0 else 0, space_after=0 if i < len(lines) - 1 else 10)
        elif style == "greeting":
            _para(doc, text, align="right", bold=True, space_before=4, space_after=6)
        elif style == "heading":
            _para(doc, text, align="center", bold=True, underline=True, space_before=8, space_after=8)
        elif style == "label_para":
            _multi(doc, text, align="justify", first_indent=False, label=label, space_after=4)
        elif style == "para":
            if text.startswith(("- ", "• ")):
                _para(doc, text, align="justify", first_indent=False, space_after=2)
            else:
                _multi(doc, text, align="justify", first_indent=True, space_after=4)
        elif style == "closing":
            _para(doc, text, align="justify", first_indent=True, space_after=8)
        elif style == "reservations":
            _para(doc, text, align="left", bold=True, space_before=6, space_after=0)
        elif style == "signature":
            _para(doc, text, align="left", bold=True, space_before=6, space_after=14)
        elif style == "attachments_title":
            _para(doc, text, align="right", bold=True, underline=True, space_before=6, space_after=2)
        elif style == "attachment":
            t = text if text.startswith(("-", "•")) or text[:2].strip().isdigit() else "- " + text
            _para(doc, t, align="right", space_after=0)
        elif style == "order_center":
            _para(doc, text, align="center", bold=True, space_after=0)
        elif style == "order_line":
            _para(doc, text, align="right", space_after=4)
        elif style == "page_break":
            p = doc.add_paragraph()
            p.add_run().add_break(WD_BREAK.PAGE)
        elif style == "note":
            continue
        else:
            _multi(doc, text, align="right")

    buf = io.BytesIO()
    doc.save(buf)
    return buf.getvalue()
