"""
المحرك المشترك لكل أنواع الوثائق.

كل نوع وثيقة (doctype) هو قاموس بيانات يصف: الحقول الخاصة، الجمل التلقائية،
مكتبة الجمل، الأساس القانوني، الطلبات الافتراضية، والمرفقات. أما البنية العامة
(الديباجة، الأطراف، الخاتمة...) فتبنيها "العائلة" التي ينتمي إليها النوع:
    complaint   : شكوى جزائية إلى وكيل الجمهورية
    petition    : عريضة افتتاح دعوى (مدني/عقاري/شؤون الأسرة/استعجالي)
    order       : عريضة لاستصدار أمر على ذيل عريضة + مشروع الأمر
    request     : طلب إداري (بلدية/دائرة/والي/مؤسسة...)
    declaration : تصريح شرفي/أبوي
"""

from __future__ import annotations

import re
import string
from dataclasses import dataclass, field
from typing import Any

from core.grammar import Forms, join_names, party_forms

# ----------------------------------------------------------------------------
# أدوات التعبئة
# ----------------------------------------------------------------------------


class _SafeFormatter(string.Formatter):
    """يملأ {المفاتيح} ويُرجع "" لأي مفتاح أو صفة غير موجودة."""

    def get_value(self, key, args, kwargs):
        if isinstance(key, int):
            return ""
        return kwargs.get(key, "")

    def get_field(self, field_name, args, kwargs):
        try:
            return super().get_field(field_name, args, kwargs)
        except (AttributeError, KeyError, IndexError, TypeError):
            return "", field_name


_fmt = _SafeFormatter()


def fill(template: str, ctx: dict) -> str:
    if not template:
        return ""
    out = _fmt.vformat(template, (), ctx)
    # تنظيف الفراغات المزدوجة الناتجة عن مفاتيح فارغة
    out = re.sub(r"[ \t]{2,}", " ", out)
    out = re.sub(r" +([،,.:؛])", r"\1", out)
    # دمج حروف الجر مع "ال": بـالمدعي → بالمدعي ، لـالمدعي → للمدعي
    out = out.replace("بـال", "بال").replace("لـال", "لل").replace("كـال", "كال").replace("فـال", "فال")
    out = out.replace("ـ", "")  # إزالة أي تطويل متبقٍ من مفاتيح فارغة
    return out.strip()


def fmt_money(value) -> str:
    """100000 → 100.000,00 دج"""
    if value in (None, "", 0, "0"):
        return ""
    try:
        v = float(str(value).replace(",", ".").replace(" ", ""))
    except ValueError:
        return str(value)
    whole = f"{int(v):,}".replace(",", ".")
    cents = f"{v - int(v):.2f}".split(".")[1]
    return f"{whole},{cents} دج"


# ----------------------------------------------------------------------------
# تعريف الحقول
# ----------------------------------------------------------------------------


def F(name, label, type="text", required=False, default="", help="", options=None, show_if=None, width="half", placeholder=""):
    """اختصار لتعريف حقل."""
    return {
        "name": name,
        "label": label,
        "type": type,  # text | textarea | date | number | money | select | checkbox
        "required": required,
        "default": default,
        "help": help,
        "options": options or [],
        "show_if": show_if,  # {"field": "x", "value": "y"}  أو {"field": "x"} (غير فارغ)
        "width": width,
        "placeholder": placeholder,
    }


def S(id, text, label=None, default=False, group="الوقائع"):
    """جملة في مكتبة الجمل. label هو ما يظهر للمستخدم، text هو ما يُدرج في الوثيقة."""
    return {"id": id, "text": text, "label": label or re.sub(r"\{[^}]+\}", "...", text), "default": default, "group": group}


# ----------------------------------------------------------------------------
# الكتل (blocks) — ما يُعرض في المعاينة ويُحوّل إلى Word
# ----------------------------------------------------------------------------


@dataclass
class Block:
    style: str  # court_header | date_right | recipient | title | subtitle | parties | party_role | subject | greeting | para | label_para | heading | closing | signature | reservations | attachments_title | attachment | page_break | order_center | order_line | note
    text: str = ""
    left: str = ""  # للرأس المزدوج (التاريخ على اليسار)
    label: str = ""  # للفقرات ذات العنوان الجانبي مثل "في الشكل:"
    editable: bool = True
    meta: dict = field(default_factory=dict)

    def as_dict(self):
        return {"style": self.style, "text": self.text, "left": self.left, "label": self.label, "editable": self.editable, "meta": self.meta}


def blocks_to_dicts(blocks: list[Block]) -> list[dict]:
    return [b.as_dict() for b in blocks]


# ----------------------------------------------------------------------------
# بناء السياق المشترك
# ----------------------------------------------------------------------------


def _party_line(p: dict) -> str:
    """الاسم الكامل لطرف: 'عزيب مجيد ابن العياشي' أو 'مكري فاطمة زوجة بوفاسة مولود'."""
    name = (p.get("name") or "").strip()
    father = (p.get("father") or "").strip()
    spouse = (p.get("spouse") or "").strip()
    g = p.get("gender", "m")
    parts = [name]
    if father:
        parts.append(("ابنة " if g == "f" else "ابن ") + father)
    if spouse:
        parts.append(("زوجة " if g == "f" else "زوج ") + spouse)
    return " ".join(parts).strip()


def _party_full(p: dict) -> str:
    """الهوية الكاملة للمنطوق: الاسم لأبيه X وأمه Y المولود بتاريخ Z بـ W."""
    name = (p.get("name") or "").strip()
    g = p.get("gender", "m")
    out = name
    if p.get("father"):
        out += (" لأبيها " if g == "f" else " لأبيه ") + p["father"]
    if p.get("mother"):
        out += (" وأمها " if g == "f" else " وأمه ") + p["mother"]
    if p.get("birth_date"):
        out += (" المولودة بتاريخ " if g == "f" else " المولود بتاريخ ") + p["birth_date"]
        if p.get("birth_place"):
            out += " بـ" + p["birth_place"]
    return out


def _group_gender(parties: list[dict]) -> str:
    if not parties:
        return "m"
    return "f" if all(p.get("gender") == "f" for p in parties) else "m"


def build_context(doctype: dict, data: dict, office) -> dict:
    """يحوّل بيانات النموذج إلى سياق تعبئة موحّد."""
    plaintiffs = [p for p in data.get("plaintiffs", []) if (p.get("name") or "").strip()]
    defendants = [p for p in data.get("defendants", []) if (p.get("name") or "").strip()]
    thirds = [p for p in data.get("third_parties", []) if (p.get("name") or "").strip()]

    P = party_forms(_group_gender(plaintiffs), len(plaintiffs) or 1)
    D = party_forms(_group_gender(defendants), len(defendants) or 1)

    ctx: dict[str, Any] = {
        "P": P,
        "D": D,
        "office": office,
        "city": data.get("city") or office.city,
        "court_short": data.get("court_short") or office.court_short,
        "court": f"محكمة {data.get('court_short') or office.court_short}",
        "council": data.get("council") or office.council,
        "wilaya": office.wilaya,
        "doc_date": data.get("doc_date", ""),
        "section": data.get("section", ""),
        "plaintiffs": plaintiffs,
        "defendants": defendants,
        "third_parties": thirds,
        "plaintiff_names": join_names(_party_line(p) for p in plaintiffs),
        "defendant_names": join_names(_party_line(p) for p in defendants),
        "plaintiff_full": join_names(_party_full(p) for p in plaintiffs),
        "defendant_full": join_names(_party_full(p) for p in defendants),
        "first_plaintiff": plaintiffs[0] if plaintiffs else {},
        "first_defendant": defendants[0] if defendants else {},
        "p_name": plaintiffs[0]["name"] if plaintiffs else "",
        "d_name": defendants[0]["name"] if defendants else "",
        "p_address": plaintiffs[0].get("address", "") if plaintiffs else "",
        "d_address": defendants[0].get("address", "") if defendants else "",
    }
    # الحقول الخاصة بالنوع
    for f in doctype.get("fields", []):
        val = data.get(f["name"], f.get("default", ""))
        if f["type"] == "money":
            ctx[f["name"]] = fmt_money(val)
            ctx[f["name"] + "_raw"] = val
        elif f["type"] == "checkbox":
            ctx[f["name"]] = bool(val)
        else:
            ctx[f["name"]] = val if val is not None else ""
    # أي بيانات أخرى (نصوص حرة)
    for k, v in data.items():
        ctx.setdefault(k, v)
    return ctx


# ----------------------------------------------------------------------------
# الوقائع
# ----------------------------------------------------------------------------


def _cond_ok(cond, ctx: dict) -> bool:
    """شرط ظهور جملة تلقائية: None → دائمًا؛ str → الحقل غير فارغ؛ dict → مساواة."""
    if cond is None:
        return True
    if isinstance(cond, str):
        v = ctx.get(cond)
        return bool(v) and str(v).strip() not in ("", "False", "0")
    if isinstance(cond, dict):
        v = ctx.get(cond.get("field"))
        if "value" in cond:
            return str(v) == str(cond["value"])
        if "in" in cond:
            return str(v) in [str(x) for x in cond["in"]]
        return bool(v)
    if callable(cond):
        return bool(cond(ctx))
    return True


def collect_facts(doctype: dict, data: dict, ctx: dict) -> list[str]:
    """يجمع فقرات الوقائع بالترتيب: التلقائية ← المختارة من المكتبة ← الحرة."""
    out: list[str] = []
    # 1) الجمل التلقائية المبنية على الحقول
    for item in doctype.get("auto_facts", []):
        if _cond_ok(item.get("when"), ctx):
            t = fill(item["text"], ctx)
            if t and not _is_hollow(t):
                out.append(t)
    # 2) الجمل المختارة من المكتبة (مع القيم المُدخلة بجانبها)
    chosen = set(data.get("bank_selected", []))
    bank_values = data.get("bank_values", {})
    for s in doctype.get("sentence_bank", []):
        if s["id"] in chosen:
            local = dict(ctx)
            local.update({k: v for k, v in bank_values.get(s["id"], {}).items()})
            t = fill(s["text"], local)
            if t:
                out.append(t)
    # 3) الفقرات الحرة
    free = data.get("facts_free", "") or ""
    for line in free.splitlines():
        line = line.strip()
        if not line:
            continue
        if not line.startswith(("حيث", "وحيث", "لكن", "إلا", "ضف", "كما", "-", "•")):
            line = "حيث أن " + line
        out.append(line)
    hook = doctype.get("_post_facts")
    if hook:
        out = hook(doctype, data, ctx, out)
    return out


def _is_hollow(t: str) -> bool:
    """جملة تلقائية بقيت فارغة المعنى (كل مفاتيحها فارغة)."""
    return bool(re.fullmatch(r"[\sحيثأنإ:،.]*", t))


def collect_legal(doctype: dict, data: dict, ctx: dict) -> list[str]:
    chosen = data.get("legal_selected")
    out = []
    for s in doctype.get("legal", []):
        if chosen is None:
            take = s.get("default", True)
        else:
            take = s["id"] in chosen
        if take:
            t = fill(s["text"], ctx)
            if t:
                out.append(t)
    return out


def collect_attachments(doctype: dict, data: dict, ctx: dict) -> list[str]:
    out = []
    text = data.get("attachments_text")
    if text is not None and str(text).strip():
        for line in str(text).splitlines():
            if line.strip():
                out.append(line.strip())
        return out
    for a in doctype.get("attachments", []):
        t = fill(a, ctx)
        if t:
            out.append(t)
    return out


def default_attachments_text(doctype: dict, ctx: dict) -> str:
    return "\n".join(fill(a, ctx) for a in doctype.get("attachments", []) if fill(a, ctx))


def default_requests_text(doctype: dict, ctx: dict) -> str:
    return fill(doctype.get("requests", ""), ctx)


# ----------------------------------------------------------------------------
# بناء الكتل لكل عائلة
# ----------------------------------------------------------------------------


def _parties_blocks_complaint(ctx: dict) -> list[Block]:
    P, D = ctx["P"], ctx["D"]
    blocks = []
    pls = ctx["plaintiffs"]
    if pls:
        addrs = {p.get("address", "") for p in pls}
        if len(addrs) == 1:
            names = " - ".join(_party_line(p) for p in pls)
            blocks.append(Block("party", f"لفائدة: {names}", label=P.complainant))
            blocks.append(Block("party_line", f"{P.resident}: {pls[0].get('address', '')}"))
        else:
            for i, p in enumerate(pls):
                prefix = "لفائدة: " if i == 0 else ""
                blocks.append(Block("party_name", f"{prefix}{_party_line(p)}"))
                r = "الساكنة" if p.get("gender") == "f" else "الساكن"
                blocks.append(Block("party_line", f"{r}: {p.get('address', '')}"))
            blocks.append(Block("party_role", P.complainant))
        phone = pls[0].get("phone", "")
        if phone:
            blocks.append(Block("party_line", f"رقم الهاتف: {phone}"))
    dfs = ctx["defendants"]
    if dfs:
        addrs = {p.get("address", "") for p in dfs}
        if len(addrs) == 1:
            names = " - ".join(_party_line(p) for p in dfs)
            blocks.append(Block("party", f"ضد: {names}", label=D.accused_label))
            blocks.append(Block("party_line", f"{D.resident}: {dfs[0].get('address', '')}"))
        else:
            for i, p in enumerate(dfs):
                prefix = "ضد: " if i == 0 else ""
                blocks.append(Block("party_name", f"{prefix}{_party_line(p)}"))
                r = "الساكنة" if p.get("gender") == "f" else "الساكن"
                blocks.append(Block("party_line", f"{r}: {p.get('address', '')}"))
            blocks.append(Block("party_role", D.accused_label))
    return blocks


def _parties_blocks_petition(ctx: dict, roles=("plaintiff", "defendant")) -> list[Block]:
    P, D = ctx["P"], ctx["D"]
    role_p = getattr(P, roles[0])
    role_d = getattr(D, roles[1])
    blocks = []
    pls = ctx["plaintiffs"]
    for i, p in enumerate(pls):
        prefix = "لفائدة: " if i == 0 else ""
        blocks.append(Block("party_name", f"{prefix}{_party_line(p)}"))
        r = "الساكنة" if p.get("gender") == "f" else "الساكن"
        blocks.append(Block("party_line", f"{r}: {p.get('address', '')}"))
    if pls:
        blocks.append(Block("party_role", role_p))
    dfs = ctx["defendants"]
    for i, p in enumerate(dfs):
        prefix = "ضد: " if i == 0 else ""
        if p.get("entity"):
            blocks.append(Block("party_name", f"{prefix}{p['name']}"))
            blocks.append(Block("party_line", f"الممثلة في شخص {p.get('representative') or 'مديرها'}."))
            blocks.append(Block("party_line", f"الكائن مقرها: {p.get('address', '')}"))
        else:
            blocks.append(Block("party_name", f"{prefix}{_party_line(p)}"))
            r = "الساكنة" if p.get("gender") == "f" else "الساكن"
            blocks.append(Block("party_line", f"{r}: {p.get('address', '')}"))
    if dfs:
        blocks.append(Block("party_role", role_d))
    for p in ctx["third_parties"]:
        blocks.append(Block("party_name", f"وكذا: {p['name']}"))
        if p.get("entity"):
            blocks.append(Block("party_line", f"الممثلة في شخص {p.get('representative') or 'مديرها'}."))
            blocks.append(Block("party_line", f"الكائن مقرها: {p.get('address', '')}"))
        else:
            blocks.append(Block("party_line", f"الساكن: {p.get('address', '')}"))
        blocks.append(Block("party_role", "مدخل في الخصام"))
    return blocks


def render_complaint(doctype: dict, data: dict, ctx: dict) -> list[Block]:
    P, D = ctx["P"], ctx["D"]
    b: list[Block] = []
    b.append(Block("date_left", f"{ctx['city']} في {ctx['doc_date']}"))
    b.append(Block("recipient", fill(doctype.get("recipient", "إلى السيد: وكيل الجمهورية لدى {court}"), ctx)))
    b += _parties_blocks_complaint(ctx)
    subject = fill(doctype.get("subject", ""), ctx)
    legal_ref = fill(doctype.get("subject_ref", ""), ctx)
    b.append(Block("subject", f"الموضوع: {subject}" + (f"\n{legal_ref}" if legal_ref else "")))
    b.append(Block("greeting", fill(doctype.get("greeting", "سيدي وكيل الجمهورية،"), ctx)))
    b.append(Block("para", fill(doctype.get("opening", "{P.i_honored} بالتقدم أمام سيادتكم المحترمة بهذه الشكوى لعرض الوقائع التالية:"), ctx)))
    for t in collect_facts(doctype, data, ctx):
        b.append(Block("para", t))
    for t in collect_legal(doctype, data, ctx):
        b.append(Block("para", t))
    req = data.get("requests_text")
    if req is None or not str(req).strip():
        req = default_requests_text(doctype, ctx)
    for line in str(req).splitlines():
        if line.strip():
            b.append(Block("para", line.strip()))
    b.append(Block("para", fill(doctype.get("closing", "وفي الأخير تقبلوا {P.from_me} أسمى عبارات التقدير والاحترام."), ctx)))
    b.append(Block("signature", P.signature_label))
    atts = collect_attachments(doctype, data, ctx)
    if atts:
        b.append(Block("attachments_title", "الوثائق المرفقة:"))
        for a in atts:
            b.append(Block("attachment", a))
    return b


def render_petition(doctype: dict, data: dict, ctx: dict) -> list[Block]:
    P, D = ctx["P"], ctx["D"]
    b: list[Block] = []
    section = ctx.get("section") or doctype.get("section", "القسم المدني")
    header_lines = [f"محكمة {ctx['court_short']}", section]
    header_lines += ["قدمت يوم: ....................", "قضية رقم: ....................", "جلسة يوم: ....................", "على الساعة: ....................",]
    b.append(Block("court_header", "\n".join(header_lines), left=f"{ctx['city']} في {ctx['doc_date']}"))
    b.append(Block("title", fill(doctype.get("title_doc", "عريضة افتتاح دعوى"), ctx)))
    sub = fill(doctype.get("subtitle", ""), ctx)
    if sub:
        b.append(Block("subtitle", sub))
    b += _parties_blocks_petition(ctx)
    # النيابة العامة
    if data.get("against_prosecutor"):
        b.append(Block("party_name", f"ضد السيد: وكيل الجمهورية لدى محكمة {ctx['court_short']}، مدعيا باسم الحق العام"))
    elif data.get("with_prosecutor") or doctype.get("with_prosecutor"):
        b.append(Block("party_name", f"بحضور السيد: وكيل الجمهورية لدى محكمة {ctx['court_short']}، مدعيا باسم الحق العام"))
    b.append(Block("heading", "ليطب لهيئة المحكمة الموقرة"))
    b.append(Block("para", fill(doctype.get("opening", "{P.honored} {P.plaintiff} بالتقدم أمام هيئة المحكمة الموقرة لعرض دعوى الحال على رقابتها {P.requesting} تحديد جلسة مناسبة {D.defendant_for} للإجابة عما يلي:"), ctx)))
    # في الشكل
    shape = data.get("shape_text") or fill(doctype.get("shape", "حيث أن دعوى الحال ترد وفق ما نصت عليه أحكام المواد 13، 14 و15 وما يليها من قانون الإجراءات المدنية والإدارية، مما يلتمس معه قبول الدعوى شكلا ونظرها موضوعا."), ctx)
    b.append(Block("label_para", shape, label="في الشكل:"))
    facts = collect_facts(doctype, data, ctx)
    legal = collect_legal(doctype, data, ctx)
    first = True
    for t in facts + legal:
        if first:
            b.append(Block("label_para", t, label="في الموضوع / موجز الوقائع:"))
            first = False
        else:
            b.append(Block("para", t))
    if first:
        b.append(Block("label_para", "", label="في الموضوع / موجز الوقائع:"))
    # الفقرة الانتقالية إلى الطلبات
    trans = data.get("transition_text")
    if trans is None or not str(trans).strip():
        trans = fill(doctype.get("transition", ""), ctx)
    if trans:
        b.append(Block("para", trans))
    b.append(Block("heading", "لهذه الأسباب ومن أجلها"))
    b.append(Block("para", fill("{P.requests} {P.plaintiff} من هيئة المحكمة الموقرة:", ctx)))
    b.append(Block("label_para", fill(doctype.get("requests_shape", "التصريح بقبول الدعوى شكلا ونظرها موضوعا."), ctx), label="في الشكل:"))
    req = data.get("requests_text")
    if req is None or not str(req).strip():
        req = default_requests_text(doctype, ctx)
    lines = [l.strip() for l in str(req).splitlines() if l.strip()]
    for i, line in enumerate(lines):
        if i == 0:
            b.append(Block("label_para", line, label="في الموضوع:"))
        else:
            b.append(Block("para", line))
    subs = data.get("subsidiary_text", "")
    if subs and str(subs).strip():
        b.append(Block("label_para", str(subs).strip(), label="بصفة احتياطية:"))
    costs = data.get("costs_text") or fill(doctype.get("costs", "{D.charge_costs}."), ctx)
    if costs:
        b.append(Block("para", costs))
    b.append(Block("reservations", "مع كافة التحفظات"))
    b.append(Block("signature", P.plaintiff))
    atts = collect_attachments(doctype, data, ctx)
    if atts:
        b.append(Block("attachments_title", "الوثائق المرفقة:"))
        for a in atts:
            b.append(Block("attachment", a))
    if data.get("with_receipt"):
        b.append(Block("page_break", ""))
        b.append(Block("order_center", "الجمهورية الجزائرية الديمقراطية الشعبية"))
        b.append(Block("order_center", f"محكمة {ctx['court_short']}"))
        b.append(Block("order_center", section))
        b.append(Block("court_header", "قدمت يوم: ....................\nقضية رقم: ....................\nجلسة يوم: ....................\nعلى الساعة: ....................", left=""))
        b.append(Block("title", "وصل تسليم وجرد المستندات"))
        b.append(Block("two_cols", P.plaintiff, left="أمين الضبط"))
        for i, a in enumerate(atts, 1):
            b.append(Block("attachment", f"{i:02d} - {a}"))
    return b


def render_order(doctype: dict, data: dict, ctx: dict) -> list[Block]:
    P, D = ctx["P"], ctx["D"]
    b: list[Block] = []
    header = [ctx["council"], f"محكمة {ctx['court_short']}", "مكتب الرئيس", "ورد في: ....................", "رقم: ...................."]
    b.append(Block("court_header", "\n".join(header), left=f"{ctx['city']} في {ctx['doc_date']}"))
    b.append(Block("title", "عريضة لاستصدار أمر على ذيل العريضة"))
    b.append(Block("subtitle", fill(doctype.get("subtitle", "من أجل {purpose}"), ctx)))
    b += _parties_blocks_petition(ctx, roles=("applicant", "respondent"))
    b.append(Block("heading", "ليطب للسيد الرئيس"))
    b.append(Block("para", fill("{P.honored} {P.applicant} بالتقدم أمام سيادتكم المحترمة بهذه العريضة وذلك للأسباب التالية:", ctx)))
    for t in collect_facts(doctype, data, ctx):
        b.append(Block("para", t))
    for t in collect_legal(doctype, data, ctx):
        b.append(Block("para", t))
    req = data.get("requests_text")
    if req is None or not str(req).strip():
        req = default_requests_text(doctype, ctx)
    for line in str(req).splitlines():
        if line.strip():
            b.append(Block("para", line.strip()))
    b.append(Block("para", "وفي الأخير تقبلوا مني أسمى عبارات التقدير والاحترام."))
    b.append(Block("signature", P.applicant))
    atts = collect_attachments(doctype, data, ctx)
    if atts:
        b.append(Block("attachments_title", "الوثائق المرفقة:"))
        for a in atts:
            b.append(Block("attachment", a))
    # --- مشروع الأمر ---
    b.append(Block("page_break", ""))
    for line in ["الجمهورية الجزائرية الديمقراطية الشعبية", "وزارة العدل", ctx["council"], f"محكمة {ctx['court_short']}", fill(doctype.get("order_office", "مكتب الرئيس"), ctx), "رقم: ...................."]:
        b.append(Block("order_center", line))
    b.append(Block("title", "أمـــــر"))
    b.append(Block("order_line", fill(doctype.get("order_we", "نحن رئيس محكمة {court_short}"), ctx)))
    b.append(Block("order_line", "بعد الاطلاع على العريضة المقدمة من الطالب والأسباب الواردة فيها."))
    for t in doctype.get("order_legal", ["بعد الاطلاع على أحكام المادة 310 وما يليها من قانون الإجراءات المدنية والإدارية."]):
        b.append(Block("order_line", fill(t, ctx)))
    order_text = data.get("order_text")
    if order_text is None or not str(order_text).strip():
        order_text = fill(doctype.get("order_text", ""), ctx)
    b.append(Block("para", order_text))
    b.append(Block("order_line", "وفي حالة وجود إشكال الرجوع إلينا."))
    b.append(Block("two_cols", "", left=f"{ctx['city']} في: ....................\nالرئيس:"))
    return b


def render_request(doctype: dict, data: dict, ctx: dict) -> list[Block]:
    P = ctx["P"]
    b: list[Block] = []
    b.append(Block("date_left", f"{ctx['city']} في {ctx['doc_date']}"))
    b.append(Block("recipient", fill(doctype.get("recipient", "إلى السيد: {recipient}"), ctx)))
    pls = ctx["plaintiffs"]
    if pls:
        names = " - ".join(_party_line(p) for p in pls)
        b.append(Block("party", f"{P.mr}: {names}"))
        b.append(Block("party_line", f"{P.resident}: {pls[0].get('address', '')}"))
        if pls[0].get("phone"):
            b.append(Block("party_line", f"رقم الهاتف: {pls[0]['phone']}"))
    for extra in doctype.get("extra_party_lines", []):
        t = fill(extra, ctx)
        if t and not t.endswith(":"):
            b.append(Block("party_line", t))
    b.append(Block("subject", f"الموضوع: {fill(doctype.get('subject', '{subject}'), ctx)}"))
    b.append(Block("greeting", fill(doctype.get("greeting", "{salutation}"), ctx) or "سيدي المحترم،"))
    for t in collect_facts(doctype, data, ctx):
        b.append(Block("para", t))
    req = data.get("requests_text")
    if req is None or not str(req).strip():
        req = default_requests_text(doctype, ctx)
    for line in str(req).splitlines():
        if line.strip():
            b.append(Block("para", line.strip()))
    b.append(Block("para", fill(doctype.get("closing", "وفي انتظار ذلك تقبلوا مني أسمى عبارات التقدير والاحترام."), ctx)))
    b.append(Block("signature", P.signature_label))
    cc = data.get("copy_to", "")
    if cc and str(cc).strip():
        b.append(Block("attachments_title", "نسخة موجهة إلى:"))
        for line in str(cc).splitlines():
            if line.strip():
                b.append(Block("attachment", line.strip()))
    atts = collect_attachments(doctype, data, ctx)
    if atts:
        b.append(Block("attachments_title", "المرفقات:"))
        for a in atts:
            b.append(Block("attachment", a))
    return b


def render_declaration(doctype: dict, data: dict, ctx: dict) -> list[Block]:
    b: list[Block] = []
    b.append(Block("title", fill(doctype.get("title_doc", "تصريح شرفي"), ctx)))
    b.append(Block("para", "أنا الموقع أدناه:"))
    p = ctx["first_plaintiff"]
    ident = f"{'السيدة' if p.get('gender') == 'f' else 'السيد'}: {_party_full(p)}"
    if p.get("id_number"):
        ident += f"، الحامل{'ة' if p.get('gender') == 'f' else ''} لبطاقة التعريف الوطنية رقم: {p['id_number']}"
        if p.get("id_issued"):
            ident += f" الصادرة عن {p['id_issued']}"
    if p.get("address"):
        ident += f"، {'الساكنة' if p.get('gender') == 'f' else 'الساكن'} بـ{p['address']}"
    b.append(Block("para", ident))
    for t in collect_facts(doctype, data, ctx):
        b.append(Block("para", t))
    body = data.get("requests_text") or fill(doctype.get("requests", ""), ctx)
    for line in str(body).splitlines():
        if line.strip():
            b.append(Block("para", line.strip()))
    b.append(Block("para", "أدليت بهذا التصريح بمحض إرادتي للاستظهار به عند الحاجة."))
    b.append(Block("two_cols", f"{ctx['city']} في {ctx['doc_date']}\nإمضاء المعني بالأمر:", left="مصادقة البلدية:"))
    return b


RENDERERS = {
    "complaint": render_complaint,
    "petition": render_petition,
    "order": render_order,
    "request": render_request,
    "declaration": render_declaration,
}


def make_context(doctype: dict, data: dict, office) -> dict:
    """السياق الكامل بعد الإثراء (يُستعمل للمعاينة وللقيم الافتراضية في النماذج)."""
    ctx = build_context(doctype, data, office)
    enrich = doctype.get("_enrich")
    if enrich:
        enrich(doctype, data, ctx)
        if ctx.get("_rebuild"):
            ctx = build_context(doctype, data, office)
            enrich(doctype, data, ctx)
    return ctx


def render_blocks(doctype: dict, data: dict, office) -> list[Block]:
    ctx = make_context(doctype, data, office)
    # صيغة "للمدعى عليه" في فقرة الافتتاح
    D = ctx["D"]
    D.defendant_for = {"المدعى عليه": "للمدعى عليه", "المدعى عليها": "للمدعى عليها", "المدعى عليهما": "للمدعى عليهما", "المدعى عليهم": "للمدعى عليهم", "المدعى عليهن": "للمدعى عليهن"}.get(D.defendant, "للمدعى عليه")
    if not ctx["defendants"]:
        D.defendant_for = ""
    return RENDERERS[doctype["family"]](doctype, data, ctx)
