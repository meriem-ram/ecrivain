"""الأوامر على ذيل العريضة، الطلبات الإدارية، التصريحات."""

from .base import F, S

# ----------------------------------------------------------------------------
# أوامر على ذيل عريضة
# ----------------------------------------------------------------------------

ORDER_BAILIFF = {
    "key": "order_bailiff",
    "family": "order",
    "group": "أوامر على ذيل عريضة",
    "title": "أمر بتعيين محضر قضائي لإثبات حالة / معاينة",
    "description": "قبل رفع الدعوى: طلب أمر من رئيس المحكمة لتعيين محضر يعاين الوضع (المادة 310 ق.إ.م.إ).",
    "subtitle": "من أجل تعيين محضر قضائي لإثبات حالة طبقا لأحكام المادة 310 من قانون الإجراءات المدنية والإدارية",
    "fields": [
        F("purpose", "الغرض من المعاينة باختصار", required=True, width="full", placeholder="معاينة الحواجز والأغراس الموضوعة على الطريق المؤدي إلى مستثمرة الطالب"),
        F("place", "المكان المراد معاينته (المكان المسمى/القرية/البلدية/الدائرة/الولاية)", required=True, width="full"),
        F("situation", "وصف الوضعية الحالية", "textarea", required=True, placeholder="سد الطريق بحواجز وغرس أشجار عليه..."),
        F("mission", "مهمة المحضر بالتفصيل", "textarea", required=True, placeholder="معاينة الحواجز والقول إن كان هو الطريق الوحيد... وتدعيم المحضر بالصور وتحرير محضر إثبات حالة"),
        F("urgency", "سبب الاستعجال", placeholder="الأشغال جارية / الموسم الفلاحي"),
    ],
    "auto_facts": [
        {"text": "حيث أن {P.applicant} يحوز عقارا كائنا بـ{place}.", "when": "place"},
        {"text": "حيث أن {situation_inline}.", "when": "situation"},
        {"text": "حيث أن الوضعية تستدعي التدخل العاجل نظرا لـ{urgency}.", "when": "urgency"},
    ],
    "sentence_bank": [
        S("longuse", "حيث أن {P.applicant} يرتفق عبر الممر منذ أمد بعيد دون أية معارضة من أحد وبصفة علنية ومستمرة ودائمة.", "أستعمل الممر منذ أمد بعيد"),
        S("onlyway", "حيث أن هذا الطريق هو الوحيد وليس هناك أي ممر آخر يصل العقار بالطريق العام.", "هو الطريق الوحيد"),
        S("proof", "حيث أن {P.applicant} يرغب في إثبات هذه الحالة قبل اللجوء إلى قضاء الموضوع حفاظا على حقوقه.", "أريد إثبات الحالة قبل رفع الدعوى", default=True),
    ],
    "legal": [],
    "requests": "لذا فإن {P.applicant} {P.requests} من سيادتكم الموقرة استصدار أمر على ذيل العريضة بتعيين أي محضر قضائي مختص للانتقال إلى {place} من أجل {mission_inline}، وتدعيم المحضر بصور فوتوغرافية وتحرير محضر إثبات حالة بشأن ذلك.",
    "order_legal": ["بعد الاطلاع على أحكام المادة 310 وما يليها من قانون الإجراءات المدنية والإدارية.", "بعد الاطلاع على أحكام المادة 12 من القانون 06-03 المتضمن تنظيم مهنة المحضر القضائي."],
    "order_text": "نأمر بتعيين الأستاذ(ة): .............................. بصفته محضرا قضائيا لدى اختصاص {council} للانتقال إلى {place} من أجل {mission_inline}، وتدعيم المحضر بصور فوتوغرافية وتحرير محضر إثبات حالة بشأن ذلك.",
    "attachments": ["صورة من سند الملكية/الحيازة", "صورة من بطاقة التعريف الوطنية للطالب"],
}

ORDER_VISIT = {
    "key": "order_visit",
    "family": "order",
    "group": "أوامر على ذيل عريضة",
    "title": "أمر بحق الزيارة مؤقتا (لحين الفصل في الدعوى)",
    "description": "الأب يطلب زيارة ابنه الموجود عند الأم مؤقتا إلى غاية الفصل في دعوى شؤون الأسرة (المادة 57 مكرر ق.أ).",
    "subtitle": "من أجل حق الزيارة مؤقتا",
    "order_office": "قسم شؤون الأسرة - مكتب الرئيس",
    "order_we": "نحن رئيس قسم شؤون الأسرة بمحكمة {court_short}",
    "fields": [
        F("marriage_date", "تاريخ عقد الزواج", "date", required=True),
        F("marriage_commune", "بلدية التسجيل", required=True),
        F("marriage_number", "رقم العقد"),
        F("child_name", "اسم الطفل", required=True),
        F("child_birth", "تاريخ ميلاده", "date", required=True),
        F("left_date", "تاريخ مغادرة الأم لبيت الزوجية", "date"),
        F("main_case", "الدعوى المرفوعة (رقمها وجلستها)", required=True, placeholder="رقم 1168/25 مجدولة لجلسة 26/10/2025"),
        F("main_case_object", "موضوع الدعوى", default="إلزامها بالرجوع إلى بيت الزوجية"),
        F("visit_schedule", "برنامج الزيارة المطلوب", width="full", default="خلال يومي الجمعة والسبت والأعياد الدينية والوطنية من الساعة التاسعة صباحا إلى غاية الساعة الخامسة مساء"),
    ],
    "auto_facts": [
        {"text": "حيث أن {P.applicant} تزوج بـ{D.respondent} بموجب عقد رسمي مسجل بالحالة المدنية لبلدية {marriage_commune} بتاريخ {marriage_date} {marriage_number_clause}.", "when": "marriage_date"},
        {"text": "حيث أن العلاقة الزوجية نتج عنها ازدياد الطفل {child_name} بتاريخ {child_birth}.", "when": "child_name"},
        {"text": "حيث أن {D.respondent} غادرت بيت الزوجية بتاريخ {left_date} ورفضت الرجوع، مما اضطر {P.applicant} إلى مقاضاتها ملتمسا {main_case_object}، والقضية مسجلة تحت {main_case} (نسخة من عريضة افتتاح الدعوى مرفقة).", "when": "main_case"},
        {"text": "حيث أن الابن المشترك يتواجد لدى {D.respondent}.", "when": "child_name"},
    ],
    "sentence_bank": [
        S("denied", "حيث أن {D.respondent} تمنع {P.applicant} من رؤية ابنه رغم محاولاته الودية المتكررة.", "تمنعني من رؤية ابني"),
    ],
    "legal": [],
    "requests": "لذا فإن {P.applicant} {P.requests} من سيادتكم المحترمة استصدار أمر بحق زيارة الابن {child_name} {visit_schedule}، لحين الفصل في الدعوى المسجلة أمام محكمة الحال قسم شؤون الأسرة تحت {main_case}.",
    "order_legal": ["بعد الاطلاع على أحكام المادة 57 مكرر من قانون الأسرة والمواد 310 وما يليها من قانون الإجراءات المدنية والإدارية."],
    "order_text": "نأمر {D.respondent} {d_name} بتمكين {P.applicant} {p_name} من حق زيارة الابن {child_name} {visit_schedule}، لحين الفصل في الدعوى المسجلة أمام محكمة الحال قسم شؤون الأسرة تحت {main_case}.",
    "attachments": ["نسخة من عقد الزواج", "بطاقة عائلية", "نسخة من عريضة افتتاح الدعوى"],
}

ORDER_GENERIC = {
    "key": "order_generic",
    "family": "order",
    "group": "أوامر على ذيل عريضة",
    "title": "أمر على ذيل عريضة (موضوع حر)",
    "description": "أي طلب آخر يقدم لرئيس المحكمة بأمر على عريضة.",
    "subtitle": "من أجل {purpose}",
    "fields": [
        F("purpose", "الغرض", required=True, width="full"),
        F("order_request", "نص الأمر المطلوب", "textarea", required=True, width="full"),
    ],
    "auto_facts": [],
    "sentence_bank": [],
    "legal": [],
    "requests": "لذا فإن {P.applicant} {P.requests} من سيادتكم الموقرة استصدار أمر على ذيل العريضة بـ{order_request_inline}.",
    "order_text": "نأمر بـ{order_request_inline}.",
    "attachments": [],
}

# ----------------------------------------------------------------------------
# طلبات إدارية
# ----------------------------------------------------------------------------

_RECIPIENTS = [
    ("رئيس المجلس الشعبي البلدي لبلدية {commune}", "رئيس المجلس الشعبي البلدي"),
    ("رئيس دائرة {daira}", "رئيس الدائرة"),
    ("والي ولاية {wilaya}", "الوالي"),
    ("مندوب وسيط الجمهورية لولاية {wilaya}", "مندوب وسيط الجمهورية"),
    ("وكيل الجمهورية لدى محكمة {court_short}", "وكيل الجمهورية"),
    ("مدير وكالة الجزائرية للمياه بـ{commune}", "مدير الجزائرية للمياه"),
    ("مدير شركة توزيع الكهرباء والغاز (سونلغاز) وحدة {wilaya}", "مدير سونلغاز"),
    ("مدير الوكالة الولائية للصندوق الوطني للتأمينات الاجتماعية لولاية {wilaya}", "مدير CNAS"),
    ("مدير الوكالة الولائية للصندوق الوطني للضمان الاجتماعي لغير الأجراء لولاية {wilaya}", "مدير CASNOS"),
    ("مدير النشاط الاجتماعي والتضامن لولاية {wilaya}", "مدير النشاط الاجتماعي"),
    ("مدير السكن لولاية {wilaya}", "مدير السكن"),
    ("مدير التربية لولاية {wilaya}", "مدير التربية"),
    ("other", "جهة أخرى (تُكتب يدويا)"),
]

REQUEST_ADMIN = {
    "key": "request_admin",
    "family": "request",
    "group": "طلبات إدارية",
    "title": "طلب إداري (بلدية / دائرة / والي / وسيط الجمهورية / مؤسسة)",
    "description": "تهيئة طريق، ربط بالماء أو الكهرباء، سكن، منحة، استرداد رخصة... بصيغة الطلب الرسمي.",
    "fields": [
        F("recipient_choice", "الجهة الموجه إليها الطلب", "select", required=True, options=_RECIPIENTS),
        F("recipient_other", "الجهة (إن اخترت «جهة أخرى»)", width="full", show_if={"field": "recipient_choice", "value": "other"}),
        F("subject", "موضوع الطلب", required=True, width="full", placeholder="طلب تهيئة وتعبيد مسلك ترابي بالخرسانة"),
        F("salutation", "صيغة المخاطبة", "select", options=[("سيدي الرئيس،", "سيدي الرئيس،"), ("سيدي الوالي،", "سيدي الوالي،"), ("سيدي المدير،", "سيدي المدير،"), ("سيدي وكيل الجمهورية،", "سيدي وكيل الجمهورية،"), ("سيدي المحترم،", "سيدي المحترم،")], default="سيدي الرئيس،"),
        F("request_verb", "ماذا تطلب (تُدرج بعد «راجيا منكم»)", required=True, width="full", placeholder="الموافقة عليه والنظر في وضعية المسلك الترابي المؤدي إلى مساكننا..."),
        F("situation", "وصف الوضعية الحالية (تبدأ بـ«وأفيد سيادتكم علما بأن»)", "textarea", required=True, width="full"),
        F("impact", "الضرر/الأثر على المعني", "textarea", width="full", placeholder="صعوبة التنقل خاصة للمتمدرسين وكبار السن، تعذر وصول سيارات الإسعاف..."),
        F("final_request", "الالتماس النهائي (يبدأ بـ«ألتمس من سيادتكم»)", "textarea", required=True, width="full", placeholder="إدراج هذا المسلك ضمن برامج التهيئة وتزويده بطبقة من الخرسانة"),
        F("meter_number", "رقم العداد (للماء/الكهرباء)"),
        F("file_ref", "مرجع الملف/الرقم (إن وُجد)"),
        F("recipient_place", "البلدية / الدائرة المعنية (إن اختلفت عن إعدادات المكتب)", placeholder="درقينة"),
        F("copy_to", "نسخة موجهة إلى (سطر لكل جهة)", "textarea", width="full"),
    ],
    "extra_party_lines": ["رقم العداد: {meter_number}", "مرجع الملف: {file_ref}"],
    "recipient": "إلى السيد: {recipient_text}",
    "subject": "{subject}",
    "greeting": "{salutation}",
    "auto_facts": [
        {"text": "{P.i_honored} بالتقدم أمام سيادتكم المحترمة بهذا الطلب {P.hoping} منكم {request_verb}.", "when": "request_verb"},
        {"text": "{P.i_inform} سيادتكم علما بأن {situation_inline}.", "when": "situation"},
        {"text": "ونظرا للضرر الكبير الذي يلحق بـ{me_or_us} جراء هذه الوضعية، والمتمثل في {impact_inline}.", "when": "impact"},
    ],
    "sentence_bank": [
        S("care", "ونظرا لحرصكم على فك العزلة وتحسين الإطار المعيشي للمواطنين،", "ونظرا لحرصكم على تحسين الإطار المعيشي..."),
        S("urgent", "ونظرا للطابع الاستعجالي لهذه الوضعية،", "الوضعية مستعجلة"),
    ],
    "legal": [],
    "requests": "{P.i_request} من سيادتكم {final_request_inline}.\n{P.hope_accept}",
    "closing": "وفي انتظار ذلك تقبلوا {P.from_me} أسمى عبارات التقدير والاحترام.",
    "attachments": [],
}

REQUEST_LICENCE = {
    "key": "request_licence",
    "family": "request",
    "group": "طلبات إدارية",
    "title": "طلب استرداد رخصة السياقة (بعد انقضاء مدة التعليق)",
    "description": "موجه إلى وكيل الجمهورية بعد حكم جزائي علّق الرخصة.",
    "recipient": "إلى السيد: وكيل الجمهورية لدى محكمة {court_short}",
    "subject": "طلب استرداد رخصة السياقة",
    "greeting": "سيدي وكيل الجمهورية،",
    "fields": [
        F("judgment_date", "تاريخ الحكم الجزائي", "date", required=True),
        F("judgment_refs", "رقم الحكم وفهرسه", placeholder="رقم 00388/26 فهرس 1396/26"),
        F("offence", "الجنحة", default="القيادة في حالة سكر"),
        F("sentence", "العقوبة المحكوم بها", placeholder="ستة أشهر حبس نافذ و50.000,00 دج غرامة"),
        F("seizure_date", "تاريخ محضر حجز الرخصة", "date"),
        F("suspension", "مدة التعليق", default="سنة"),
        F("appeal", "قرار المجلس (إن وُجد)", "textarea", placeholder="القرار الصادر عن مجلس قضاء بجاية بتاريخ ... بتأييد الحكم مع استبدال الحبس بالعمل للنفع العام"),
    ],
    "auto_facts": [
        {"text": "أتشرف بالتقدم أمام سيادتكم المحترمة بهذا الطلب ملتمسا منكم الموافقة على استرداد رخصة السياقة التي سُحبت مني بموجب الحكم الجزائي الصادر عن محكمة {court_short} قسم الجنح بتاريخ {judgment_date} {judgment_refs}، الذي قضى بإدانتي بجنحة {offence} ومعاقبتي بـ{sentence}، مع الأمر بتعليق رخصة السياقة محل محضر الحجز المحرر في {seizure_date} لمدة {suspension}.", "when": "judgment_date"},
        {"text": "حيث أن الحكم تم تعديله بموجب {appeal_inline}.", "when": "appeal"},
    ],
    "sentence_bank": [
        S("final", "حيث أن الحكم أصبح نهائيا ولم يسجل فيه أي استئناف من أي طرف.", "الحكم نهائي", default=True),
        S("expired", "حيث أن مدة تعليق رخصة السياقة قد انقضت.", "مدة التعليق انقضت", default=True),
    ],
    "legal": [],
    "requests": "{P.hope_accept}",
    "attachments": ["أصل الحكم الجزائي الصادر في {judgment_date}", "قرار المجلس القضائي", "محضر حجز الرخصة"],
}

# ----------------------------------------------------------------------------
# تصريحات
# ----------------------------------------------------------------------------

DECL_HONOR = {
    "key": "decl_honor",
    "family": "declaration",
    "group": "تصريحات",
    "title": "تصريح شرفي",
    "description": "تصريح بالشرف يصادق عليه بالبلدية (استغلال أرض، سكن، تكفل، ترخيص أبوي...).",
    "title_doc": "{decl_title}",
    "fields": [
        F("decl_title", "عنوان التصريح", default="تصريح شرفي", required=True),
        F("statement", "نص التعهد (يبدأ بـ«أتعهد بشرفي بأنني»)", "textarea", required=True, width="full", placeholder="أستغل القطعة الأرضية المسماة ... منذ سنة ... / رخصت لابني ... للانخراط في ..."),
    ],
    "auto_facts": [],
    "sentence_bank": [],
    "legal": [],
    "requests": "أتعهد بشرفي بأنني {statement_inline}.",
    "attachments": [],
}

DOCTYPES = [ORDER_BAILIFF, ORDER_VISIT, ORDER_GENERIC, REQUEST_ADMIN, REQUEST_LICENCE, DECL_HONOR]


def _inline(text) -> str:
    if not text:
        return ""
    parts = [p.strip().rstrip("،,.") for p in str(text).splitlines() if p.strip()]
    return "، ".join(parts)


def enrich_context(doctype: dict, data: dict, ctx: dict) -> None:
    for f in doctype.get("fields", []):
        if f["type"] == "textarea":
            ctx[f["name"] + "_inline"] = _inline(ctx.get(f["name"], ""))
    key = doctype["key"]
    if key == "order_visit":
        ctx["marriage_number_clause"] = f"تحت رقم {ctx['marriage_number']}" if ctx.get("marriage_number") else ""
    elif key == "request_admin":
        choice = ctx.get("recipient_choice", "")
        office = ctx["office"]
        if choice == "other":
            ctx["recipient_text"] = ctx.get("recipient_other", "")
        else:
            place = ctx.get("recipient_place") or ""
            ctx["recipient_text"] = choice.format(commune=place or office.commune, daira=place or office.daira, wilaya=office.wilaya, court_short=ctx["court_short"])
        ctx["me_or_us"] = "ي وعائلتي" if not ctx["P"].is_plural else "نا وعائلاتنا"
        if ctx.get("copy_to") and not data.get("copy_to"):
            data["copy_to"] = ctx["copy_to"]
