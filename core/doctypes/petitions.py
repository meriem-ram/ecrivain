"""عرائض افتتاح الدعوى: عقاري، مدني، استعجالي، شؤون الأسرة."""

from .base import F, S

# ----------------------------------------------------------------------------
# عقاري
# ----------------------------------------------------------------------------

PETITION_PASSAGE = {
    "key": "petition_passage",
    "family": "petition",
    "group": "عرائض عقارية",
    "section": "القسم العقاري",
    "title": "عريضة إزالة عوائق عن ممر (حق الارتفاق / الحصر)",
    "description": "الجار يسد الممر الوحيد المؤدي إلى المسكن أو الأرض (المواد 693، 875، 124 ق.م).",
    "shape": "حيث أن الدعوى الحالية عقارية، تخص إزالة مضار الجوار، مما يتعين معه قبولها طبقا للمادة 13 وما يليها من قانون الإجراءات المدنية والإدارية.",
    "fields": [
        F("property_desc", "عقار المدعي (مسكن/قطعة أرضية واسمها)", required=True, placeholder="مسكن عائلي / قطعة أرضية تسمى ..."),
        F("property_place", "موقعه (المكان المسمى/القرية/البلدية)", required=True),
        F("passage_type", "نوع الممر", "select", options=[("vehicles", "ممر للمركبات"), ("pedestrian", "ممر للراجلين"), ("both", "ممر للراجلين والمركبات")], default="vehicles"),
        F("passage_from", "يتفرع من", default="الطريق البلدي", placeholder="الطريق العام / الطريق البلدي"),
        F("relationship", "علاقة الطرفين", "select", options=[("", "—"), ("cousins", "أبناء عمومة متجاورون"), ("neighbors", "جيران"), ("relatives", "أقارب")]),
        F("obstacle_date", "تاريخ وضع العوائق", "date"),
        F("obstacles", "العوائق الموضوعة (وصفها)", "textarea", required=True, placeholder="سياج بأسلاك شائكة / أحجار وأتربة / أنقاض / أعمدة خشبية..."),
        F("report_date", "تاريخ محضر المعاينة", "date"),
        F("bailiff", "المحضر القضائي", placeholder="الأستاذ ..."),
        F("photos", "عدد الصور", "number"),
        F("compensation", "التعويض المطلوب (دج)", "money", default="100000"),
        F("penalty", "غرامة تهديدية عن كل يوم تأخير (دج) — للاستعجالي", "money"),
    ],
    "auto_facts": [
        {"text": "حيث أن كلا من {P.plaintiff} و{D.defendant} {relationship_clause}، كما هو ثابت من خلال العنوان أعلاه.", "when": "relationship"},
        {"text": "حيث أن {P.plaintiff} يحوز {property_desc} كائن بـ{property_place}.", "when": "property_desc"},
        {"text": "حيث أن {P.plaintiff} يحوز على {passage_label} منذ أمد بعيد يتفرع من {passage_from} ويصل إلى عقاره، ويرتفق عبره {passage_use} دون معارضة من أحد، ويشق جزء منه حيازة {D.defendant}.", "when": "passage_type"},
        {"text": "حيث أن {D.defendant} {obstacle_date_clause}سمح لنفسه بوضع العوائق التالية على مستوى الممر: {obstacles_inline}، مما حال دون استعماله.", "when": "obstacles"},
    ],
    "sentence_bank": [
        S("only_way", "حيث أن هذا الطريق هو الوحيد الذي يصل عقار {P.plaintiff} بالطريق العام، وبدونه فهو في حالة حصر وعزلة تامة.", "هو الممر الوحيد (حالة حصر)", default=True),
        S("report", "حيث أن هذه الواقعة تمت معاينتها من قبل المحضر القضائي {bailiff} بتاريخ {report_date} وأعد محضرا بشأن ذلك مدعما بـ{photos} صور فوتوغرافية (محضر مرفق).", "عاينها المحضر القضائي", default=True),
        S("hatred", "حيث أن {D.defendant} ونظرا لما يكنه من حقد وغل لـ{P.plaintiff} بادر إلى سد الممر عمدا.", "فعل ذلك حقدا وعمدا"),
        S("amicable", "حيث أن {P.plaintiff} سعى إزاء {D.defendant} بالطرق الودية من أجل رفع العوائق إلا أنه {D.he_refused}.", "حاول وديا فرفض", default=True),
        S("danger", "حيث أن العوائق الموضوعة تشكل خطرا على مستعملي الممر خاصة الأطفال وكبار السن.", "تشكل خطرا على المارة"),
        S("built", "حيث أن هذا الطريق أنجزه {P.plaintiff} بماله وجهده الخاص بترخيص من ملاك الأراضي التي يمر بها.", "أنجزته بمالي وبترخيص الملاك"),
        S("protection", "حيث أن {P.plaintiff} أضحى مخولا اللجوء إلى الحماية القانونية لدرء الاعتداء وحماية حقه في الارتفاق.", "اللجوء للحماية القانونية", default=True),
    ],
    "legal": [
        {"id": "l693", "text": "حيث أن عقار {P.plaintiff} محصور وليس له أي ممر آخر يصله بالطريق العام حسب مفهوم المادة 693 من القانون المدني."},
        {"id": "l875", "text": "حيث أنه لا يجوز لمالك العقار المرتفق به القيام بعمل يؤدي إلى الإنقاص من حق الارتفاق أو جعله أكثر مشقة عملا بالمادة 875 من القانون المدني."},
        {"id": "l124", "text": "حيث أن {P.plaintiff} {P.harmed} ماديا ومعنويا من جراء هذه الوضعية، وعليه وجب تعويضه عملا بنص المادة 124 من القانون المدني."},
    ],
    "transition": "وبناء عليه فإن {P.plaintiff} يلجأ إلى الحماية القانونية {P.requesting} التصريح بإلزام {D.defendant} {D.successor} بإزالة جميع العوائق الموضوعة على الممر الواصل بين {passage_from} وعقار {P.plaintiff} محل محضر المعاينة المحرر من قبل {bailiff} بتاريخ {report_date}، وجعله خاليا من كل ما يعيق استعماله {passage_use}، وهذا دون قيد أو شرط، مع إلزامه بأن يؤدي {P.to_him} ما لا يقل عن {compensation} تعويضا عن المقاومة التعسفية وما لحقه من ضرر مادي ومعنوي.",
    "requests": "التصريح بإلزام {D.defendant} {D.successor} بإزالة جميع العوائق الموضوعة على الممر الواصل بين {passage_from} وعقار {P.plaintiff} محل محضر المعاينة المحرر من قبل {bailiff} بتاريخ {report_date}، وجعله خاليا من كل ما يعيق استعماله {passage_use}، وهذا دون قيد أو شرط.\nإلزام {D.defendant} بأن يؤدي {P.to_him} مبلغ {compensation} تعويضا عن المقاومة التعسفية وما لحقه من ضرر مادي ومعنوي.",
    "attachments": ["صورة من محضر معاينة بأمر مؤرخ في {report_date}", "{photos} صور فوتوغرافية"],
}

PETITION_PROPERTY = {
    "key": "petition_property",
    "family": "petition",
    "group": "عرائض عقارية",
    "section": "القسم العقاري",
    "title": "عريضة حماية الملكية (إخلاء / إزالة بناء / جدار إسناد)",
    "description": "الغير يبني أو يحتل أو يضر بملكية المدعي (المواد 674 إلى 677 ق.م).",
    "fields": [
        F("land_name", "اسم القطعة (المكان المسمى)", required=True),
        F("land_area", "المساحة", placeholder="61 آر 46 سنتيار"),
        F("land_place", "الموقع (قرية/بلدية/ولاية)", required=True),
        F("land_ref", "مراجع السند", placeholder="مجموعة ملكية رقم 231 قسم 21 من مخطط مسح الأراضي لبلدية ..."),
        F("origin", "كيف آلت الملكية للمدعي", "select", options=[("deed", "بموجب عقد رسمي"), ("inherit", "عن سلفه (الإرث)"), ("father", "تنازل له والده عنها"), ("daftar", "دفتر عقاري"), ("hiyaza", "شهادة حيازة")], default="deed"),
        F("origin_ref", "تفاصيل السند", placeholder="عقد رسمي مؤرخ في 10/09/1901 / المرحوم ..."),
        F("violation", "ما فعله المدعى عليه", "textarea", required=True, placeholder="شرع في البناء فوقها / احتل شريطا منها / حفر دون بناء جدار إسناد..."),
        F("report_date", "تاريخ محضر المعاينة", "date"),
        F("bailiff", "المحضر القضائي", placeholder="الأستاذ ..."),
        F("order_ref", "أمر المعاينة (تاريخ/قيد/فهرس)", placeholder="بتاريخ 25/05/2026 قيد رقم 245/26 فهرس 837/26"),
        F("photos", "عدد الصور", "number"),
        F("demand", "المطلوب من المدعى عليه", "textarea", required=True, placeholder="إخلاء وإزالة كل ما أقامه فوق القطعة / بناء جدار الإسناد للجزء المتبقي..."),
        F("compensation", "التعويض المطلوب (دج)", "money", default="1000000"),
    ],
    "auto_facts": [
        {"text": "حيث أن {P.plaintiff} {origin_clause} قطعة أرضية تسمى \"{land_name}\" {land_area_clause}كائنة بـ{land_place} {land_ref_clause}(سند مرفق).", "when": "land_name"},
        {"text": "حيث أن {D.defendant} {violation_inline}.", "when": "violation"},
    ],
    "sentence_bank": [
        S("built_house", "حيث أن {P.plaintiff} شيد فوقها بناية يشغلها هو وعائلته.", "شيدت فوقها مسكني"),
        S("neighbors", "حيث أن الطرفين متجاوران في السكن والملكية.", "الطرفان متجاوران", default=True),
        S("no_right", "حيث أن {D.defendant} لا تربطه أية علاقة بالقطعة الأرضية لا من قريب ولا من بعيد.", "لا علاقة له بالقطعة إطلاقا"),
        S("report", "حيث أن هذه الواقعة كانت محل معاينة من قبل المحضر القضائي {bailiff} {order_ref_clause}بتاريخ {report_date} (محضر معاينة + الصور الفوتوغرافية مرفقة).", "عاينها المحضر القضائي", default=True),
        S("amicable", "حيث أن {P.plaintiff} سعى إزاء {D.defendant} بالطرق الودية إلا أنه {D.he_refused}.", "حاول وديا فرفض", default=True),
        S("fait_accompli", "حيث أن {D.defendant} وبغرض وضع {P.plaintiff} أمام الأمر الواقع شرع في الأشغال دون وجه حق.", "يريد فرض الأمر الواقع"),
        S("agreement", "حيث أن {D.defendant} وبدلا من تنفيذ الاتفاق المبرم بين الطرفين أخل به ورفض إتمامه.", "أخلّ بالاتفاق المبرم بيننا"),
    ],
    "legal": [
        {"id": "l674", "text": "حيث أن الملكية محمية دستوريا وكذا بنص أحكام المواد 674، 675، 676 و677 من القانون المدني."},
    ],
    "transition": "حيث أن {P.plaintiff} وأمام هذا الموقف لـ{D.defendant} فإنه يتقدم أمام عدالتكم الموقرة {P.requesting} التصريح بإلزام {D.defendant} {D.successor} بـ{demand_inline} دون قيد أو شرط، مع إلزامه بأن يؤدي {P.to_him} ما لا يقل عن {compensation} تعويضا عن الأضرار اللاحقة به والمقاومة التعسفية.",
    "requests": "التصريح بإلزام {D.defendant} {D.successor} بـ{demand_inline} بالمكان المسمى \"{land_name}\" بـ{land_place}، دون قيد أو شرط.\nإلزام {D.defendant} بأن يؤدي {P.to_him} ما لا يقل عن {compensation} تعويضا عن الأضرار اللاحقة به والمقاومة التعسفية.",
    "attachments": ["صورة من سند الملكية", "صورة من محضر معاينة بأمر مؤرخ في {report_date}", "{photos} صور فوتوغرافية"],
}

PETITION_URGENT_STOP = {
    "key": "petition_urgent_stop",
    "family": "petition",
    "group": "عرائض عقارية",
    "section": "القسم الاستعجالي",
    "title": "عريضة استعجالية: وقف أشغال / إزالة عوائق تحت غرامة تهديدية",
    "description": "إجراء تحفظي مستعجل بالتوازي مع دعوى الموضوع.",
    "title_doc": "عريضة افتتاح دعوى استعجالية",
    "shape": "حيث أن الدعوى الحالية استعجالية، تخص إجراء تحفظيا لا يمس بأصل الحق، مما يتعين معه قبولها طبقا للمواد 13 وما يليها و299 وما يليها من قانون الإجراءات المدنية والإدارية.",
    "fields": [
        F("object_desc", "محل النزاع (قطعة/ممر) ووصفه", required=True, width="full"),
        F("object_place", "موقعه", required=True),
        F("acts", "ما يقوم به المدعى عليه حاليا", "textarea", required=True, placeholder="شرع في البناء فوق القطعة / سد الممر بالأحجار..."),
        F("report_date", "تاريخ محضر المعاينة", "date"),
        F("bailiff", "المحضر القضائي", placeholder="الأستاذ ..."),
        F("main_case", "دعوى الموضوع المرفوعة (رقم/تاريخ)", placeholder="مسجلة بتاريخ ... تحت رقم ..."),
        F("demand", "المطلوب أمره به", "textarea", required=True, placeholder="وقف أشغال البناء التي شرع فيها فوق القطعة / إزالة كل العوائق وإعادة الممر إلى حالته الأصلية"),
        F("penalty", "الغرامة التهديدية عن كل يوم تأخير (دج)", "money", default="10000", required=True),
    ],
    "auto_facts": [
        {"text": "حيث أن {P.plaintiff} يحوز {object_desc} الكائن بـ{object_place}.", "when": "object_desc"},
        {"text": "حيث أن {D.defendant} {acts_inline}.", "when": "acts"},
        {"text": "حيث أن هذه الواقعة تمت معاينتها من قبل المحضر القضائي {bailiff} بتاريخ {report_date} وأعد محضرا بشأن ذلك (محضر مرفق).", "when": "report_date"},
        {"text": "حيث أن {P.plaintiff} رفع دعوى في الموضوع لحماية حقه، {main_case} (نسخة من عريضة افتتاح دعوى الموضوع مرفقة).", "when": "main_case"},
    ],
    "sentence_bank": [
        S("irreparable", "حيث أن النزاع الحالي لا يمكن تداركه أمام القضاء العادي نظرا لحالة الحصر والضرر المستمر المفروضين على {P.plaintiff}.", "لا يمكن تداركه أمام قضاء الموضوع", default=True),
        S("urgent_comp", "حيث أن وقف الأشغال ورفع التعدي من اختصاص القضاء المستعجل.", "من اختصاص القضاء المستعجل", default=True),
        S("urgent", "حيث أن قضية الحال ذات طابع استعجالي بامتياز.", "طابع استعجالي بامتياز", default=True),
        S("conservatory", "حيث أن الإجراء الحالي إجراء تحفظي لحين الفصل في دعوى الموضوع ولا يمس بأصل الحق.", "إجراء تحفظي لا يمس أصل الحق", default=True),
    ],
    "legal": [],
    "transition": "حيث أن {P.plaintiff} وأمام إصرار {D.defendant} على موقفه فإنه يتقدم أمام عدالتكم الموقرة {P.requesting} الأمر بإلزام {D.defendant} {D.successor} بـ{demand_inline}، وهذا دون قيد أو شرط وتحت غرامة تهديدية قدرها {penalty} عن كل يوم تأخير تسري ابتداء من تاريخ صدور الأمر المنتظر صدوره إلى غاية التنفيذ الفعلي.",
    "requests_shape": "التصريح بقبول الدعوى شكلا.",
    "requests": "الأمر بإلزام {D.defendant} {D.successor} بـ{demand_inline}، وهذا دون قيد أو شرط وتحت غرامة تهديدية قدرها {penalty} عن كل يوم تأخير تسري ابتداء من تاريخ صدور الأمر المنتظر صدوره إلى غاية التنفيذ الفعلي.",
    "attachments": ["صورة من محضر إثبات حالة مؤرخ في {report_date}", "نسخة من عريضة افتتاح دعوى الموضوع"],
}

PETITION_RESUME_EXPERT = {
    "key": "petition_resume_expert",
    "family": "petition",
    "group": "عرائض عقارية",
    "section": "القسم العقاري",
    "title": "عريضة إعادة السير في الدعوى بعد الخبرة",
    "description": "بعد إيداع الخبير تقريره: طلب المصادقة على الخبرة والفصل في الموضوع.",
    "title_doc": "عريضة إعادة السير في الدعوى بعد الخبرة",
    "opening": "{P.honored} {P.plaintiff} بالتقدم أمام هيئة المحكمة الموقرة ليعيد السير في الدعوى بعد الخبرة المأمور بها بموجب الحكم الصادر عن محكمة الحال {section} بتاريخ {judgment_date} تحت رقم {judgment_number} فهرس رقم {judgment_index}.",
    "shape": "حيث أن رجوع الدعوى بعد إجراء الخبرة جاء مستوفيا لكافة الشروط الشكلية المستوجبة قانونا، مما يلتمس معه قبوله شكلا.",
    "fields": [
        F("original_date", "تاريخ رفع الدعوى الأصلية", "date", required=True),
        F("original_number", "رقمها", placeholder="658/23"),
        F("original_object", "ما التمسه المدعي في الدعوى الأصلية", "textarea", required=True),
        F("judgment_date", "تاريخ الحكم التمهيدي بتعيين الخبير", "date", required=True),
        F("judgment_number", "رقم الحكم", placeholder="658/2023"),
        F("judgment_index", "فهرس رقم", placeholder="1062/23"),
        F("expert", "اسم الخبير وتخصصه ومقره", required=True, width="full", placeholder="الخبير العقاري سعيدي مهدي الكائن مقره بـ..."),
        F("expert_mission", "المهام المسندة إليه (باختصار)", "textarea"),
        F("report_deposit_date", "تاريخ إيداع تقرير الخبرة", "date", required=True),
        F("report_number", "رقم الإيداع / الفهرس", placeholder="307/2023 فهرس 1400/2023"),
        F("findings", "ما خلص إليه الخبير", "textarea", required=True),
        F("approval", "المصادقة المطلوبة", "select", options=[("full", "المصادقة الكلية على الخبرة"), ("partial", "المصادقة الجزئية")], default="full"),
        F("final_demand", "الطلب النهائي بعد المصادقة", "textarea", required=True, placeholder="إلزام المرجع ضده بعدم التعرض للمرجع في استعمال الطريق..."),
        F("compensation", "التعويض (دج)", "money"),
    ],
    "auto_facts": [
        {"text": "حيث أن المرجع أقام دعوى ضد المرجع ضده بتاريخ {original_date} مسجلة تحت رقم {original_number} التمس من خلالها {original_object_inline}.", "when": "original_date"},
        {"text": "حيث أنه بتاريخ {judgment_date} صدر حكم تحت رقم {judgment_number} فهرس رقم {judgment_index} قضت فيه المحكمة الموقرة بتعيين {expert} للقيام بالمهام التالية: {expert_mission_inline}", "when": "judgment_date"},
        {"text": "حيث أنه تم تمكين السيد الخبير من الحكم فأنجز المهمة المسندة إليه وأفرغها في تقرير الخبرة الذي أودعه بكتابة ضبط المحكمة بتاريخ {report_deposit_date} تحت رقم {report_number}.", "when": "report_deposit_date"},
        {"text": "وعليه المناقشة:\nحيث أنه بالرجوع إلى الخبرة محل الترجيع نجد أن السيد الخبير قام بالمهمة المسندة إليه على أحسن وجه وأن خبرته لا تشوبها أية شائبة، بحيث أكد ما يلي: {findings_inline}", "when": "findings"},
    ],
    "sentence_bank": [
        S("no_reply", "حيث أن {D.defendant} لم يقدم أي رد في الدعوى الأصلية.", "المدعى عليه لم يرد"),
        S("confirm", "حيث أن السيد الخبير أكد بما لا يدع مجالا للشك قيام الاعتداء على حق المرجع، مما يخول له المطالبة بالتعويض عن الأضرار طبقا لنص المادة 124 من القانون المدني.", "أكد الخبير الاعتداء ويحق لي التعويض", default=True),
    ],
    "legal": [],
    "transition": "",
    "requests_shape": "قبول رجوع الدعوى بعد الخبرة شكلا.",
    "requests": "إفراغا للحكم الصادر عن محكمة {court_short} بتاريخ {judgment_date} تحت رقم {judgment_number} فهرس رقم {judgment_index}، التصريح بـ{approval_label} على الخبرة المنجزة من قبل {expert} المودعة لدى كتابة ضبط المحكمة بتاريخ {report_deposit_date} تحت رقم {report_number} فيما خلصت إليه، ومن ثمة:\n{final_demand_inline}\n{compensation_clause}",
    "costs": "تحميل المرجع ضده المصاريف القضائية طبقا لأحكام المادة 418 من قانون الإجراءات المدنية والإدارية بما فيها مصاريف الخبرة.",
    "attachments": ["أصل الحكم الصادر في {judgment_date}", "أصل تقرير الخبرة", "وصل إيداع الخبرة مؤرخ في {report_deposit_date}", "أمر بتحديد أتعاب الخبير", "وصل تسديد أتعاب الخبير"],
}

PETITION_LAPSE = {
    "key": "petition_lapse",
    "family": "petition",
    "group": "عرائض عقارية",
    "section": "القسم العقاري",
    "title": "عريضة سقوط الخصومة",
    "description": "المدعي الأصلي ترك الإجراءات أكثر من سنتين بعد الحكم التمهيدي (المواد 220 إلى 223 ق.إ.م.إ).",
    "fields": [
        F("orig_date", "تاريخ رفع الدعوى الأصلية من المدعى عليه", "date", required=True),
        F("orig_number", "رقمها", required=True),
        F("orig_object", "موضوعها (ما التمسه)", "textarea", required=True),
        F("interim_date", "تاريخ الحكم التمهيدي", "date", required=True),
        F("interim_index", "فهرس رقم", required=True),
        F("expert", "الخبير المعين", placeholder="الخبير ... المختص في ..."),
        F("last_act", "آخر إجراء وتاريخه", placeholder="إيداع الخبرة بتاريخ ... / لم يقم بأي إجراء"),
        F("lapse_date", "تاريخ انقضاء السنتين", "date"),
    ],
    "auto_facts": [
        {"text": "حيث أن {D.defendant} بتاريخ {orig_date} بادر إلى إقامة دعوى أمام محكمة الحال {section} سجلت تحت رقم {orig_number} ضد المدعي الحالي والتمس من خلالها {orig_object_inline}.", "when": "orig_date"},
        {"text": "حيث أن هيئة المحكمة الموقرة بعد دراستها للملف أصدرت بتاريخ {interim_date} حكما مفهرسا تحت رقم {interim_index} قضت فيه بتعيين {expert} للقيام بمهمة الخبرة.", "when": "interim_date"},
        {"text": "حيث أن آخر إجراء في الدعوى هو {last_act}.", "when": "last_act"},
    ],
    "sentence_bank": [
        S("no_pursuit", "حيث أن {D.defendant} لم يسعَ إلى مواصلة الإجراءات منذ ذلك التاريخ ولم يقم بأي إجراء.", "لم يواصل الإجراءات", default=True),
    ],
    "legal": [
        {"id": "l220", "text": "حيث أن المادة 220 وما يليها من قانون الإجراءات المدنية والإدارية واضحة من حيث وجوب مواصلة الإجراءات، وتنص على سقوط الخصومة بمضي سنتين كاملتين من تاريخ صدور الحكم دون القيام بالمساعي المكلف بها، وأن مدة السنتين انقضت بتاريخ {lapse_date}."},
    ],
    "transition": "",
    "requests_shape": "قبول الدعوى شكلا.",
    "requests": "الإشهاد بأن المدعي الأصلي ({D.defendant}) انقطع عن الإجراءات منذ صدور الحكم التمهيدي بتاريخ {interim_date} ولم يستمر في دعواه، وأن ذلك الانقطاع دام أكثر من سنتين، ونتيجة لذلك:\nالحكم بسقوط الخصومة في الدعوى رقم {orig_number} والحكم التمهيدي الصادر بتاريخ {interim_date} فهرس رقم {interim_index}، طبقا لأحكام المواد 220 إلى 223 من قانون الإجراءات المدنية والإدارية.",
    "attachments": ["حكم صادر في {interim_date} فهرس {interim_index}", "وصل إيداع الخبرة"],
}

# ----------------------------------------------------------------------------
# مدني
# ----------------------------------------------------------------------------

PETITION_CIVIL_GENERIC = {
    "key": "petition_civil_generic",
    "family": "petition",
    "group": "عرائض مدنية",
    "section": "القسم المدني",
    "title": "عريضة مدنية (موضوع حر): تعويض / إلزام بعمل / كهرباء...",
    "description": "تعويض عن ضرر (المادة 124 ق.م)، إلزام الجار بعدم التعرض، نزاع مع شركة...",
    "fields": [
        F("object", "موضوع النزاع باختصار", required=True, width="full"),
        F("demand", "المطلوب من المحكمة (في الموضوع)", "textarea", required=True, width="full"),
        F("compensation", "التعويض المطلوب (دج)", "money"),
        F("penalty", "غرامة تهديدية عن كل يوم تأخير (دج)", "money"),
        F("expert_request", "طلب احتياطي بتعيين خبير (اختياري)", "textarea", width="full", placeholder="تعيين خبير للانتقال إلى عين المكان و..."),
    ],
    "auto_facts": [],
    "sentence_bank": [
        S("neighbors", "حيث أن كلا من {P.plaintiff} و{D.defendant} متجاوران في السكن كما هو ثابت من خلال العنوان أعلاه.", "الطرفان متجاوران"),
        S("report", "حيث أن هذه الواقعة كانت محل معاينة بأمر من قبل المحضر القضائي (انظر المحضر المرفق والصور الفوتوغرافية).", "عاينها المحضر القضائي"),
        S("abuse", "حيث أن تصرف {D.defendant} يعد تعسفا في استعمال الحق ومخالفة صريحة لالتزامه السابق، ويشكل عرقلة غير مشروعة.", "تعسف في استعمال الحق"),
        S("amicable", "حيث أن {P.plaintiff} سعى إزاء {D.defendant} بالطرق الودية إلا أنه {D.he_refused}.", "حاول وديا فرفض"),
        S("l124", "حيث أن {P.plaintiff} {P.harmed} ماديا ومعنويا من جراء هذه الوضعية، وعليه وجب تعويضه عملا بنص المادة 124 من القانون المدني.", "يحق لي التعويض (المادة 124 ق.م)", default=True),
    ],
    "legal": [],
    "transition": "وعليه فإن {P.plaintiff} يتقدم أمام عدالتكم الموقرة {P.requesting} {demand_inline}{penalty_clause}{compensation_clause}.",
    "requests": "{demand_inline}{penalty_clause}.\n{compensation_request}",
    "attachments": [],
}

# ----------------------------------------------------------------------------
# شؤون الأسرة
# ----------------------------------------------------------------------------

_FAMILY_SHAPE = (
    "حيث أن دعوى الحال ترد وفق ما نصت عليه أحكام المواد 13، 14 و15 و423 وما يليها من قانون الإجراءات المدنية والإدارية، "
    "بما في ذلك إدراج النيابة العامة طرفا في القضية حسب المادة 3 مكرر من قانون الأسرة المعدل والمتمم بالأمر 05-02 المؤرخ في 27/02/2005، "
    "مما يلتمس معه قبول الدعوى شكلا ونظرها موضوعا."
)

PETITION_CUSTODY = {
    "key": "petition_custody",
    "family": "petition",
    "group": "عرائض شؤون الأسرة",
    "section": "قسم شؤون الأسرة",
    "with_prosecutor": True,
    "shape": _FAMILY_SHAPE,
    "title": "عريضة إسناد الحضانة والنفقة وحق الزيارة",
    "description": "بعد الطلاق أو الانفصال: إسناد الحضانة للأم على نفقة الأب مع تنظيم الزيارة.",
    "fields": [
        F("divorce_judgment", "حكم الطلاق (المحكمة/التاريخ/الفهرس)", width="full", placeholder="الحكم الصادر عن قسم شؤون الأسرة لمحكمة ... بتاريخ ... فهرس رقم ..."),
        F("divorce_summary", "ما قضى به الحكم باختصار", "textarea", placeholder="المصادقة على الطلاق بالتراضي / التطليق..."),
        F("children", "الأبناء (الاسم وتاريخ الميلاد لكل واحد)", "textarea", required=True, placeholder="بن عرعور أروى المولودة بتاريخ 10/05/2023"),
        F("children_word", "صيغة الأبناء", "select", options=[("البنت المشتركة", "البنت المشتركة"), ("الابن المشترك", "الابن المشترك"), ("البنتين المشتركتين", "البنتين المشتركتين"), ("الابنين المشتركين", "الابنين المشتركين"), ("الأبناء المشتركين", "الأبناء المشتركين")], default="البنت المشتركة"),
        F("pregnant_at_divorce", "كانت الأم حاملا عند الطلاق", "checkbox"),
        F("father_pays", "الأب ينفق حاليا ويزور", "checkbox", default=True),
        F("alimony", "النفقة الشهرية المطلوبة لكل طفل (دج)", "money", required=True, default="10000"),
        F("visit", "تنظيم الزيارة", width="full", default="خلال أيام العطل الأسبوعية والأعياد الدينية والوطنية من الساعة التاسعة صباحا إلى غاية الخامسة مساء أخذا وردا، وجعل العطل المدرسية مناصفة بينهما"),
        F("housing", "طلب السكن/بدل الإيجار (دج) إن وُجد", "money"),
        F("joint", "دعوى مشتركة (الطرفان مدعيان معا)", "checkbox"),
    ],
    "auto_facts": [
        {"text": "حيث أن الطرفين بموجب {divorce_judgment} قضت المحكمة الموقرة: {divorce_summary_inline} (حكم مرفق).", "when": "divorce_judgment"},
        {"text": "حيث أن المدعية أثناء وقوع الطلاق كانت حاملا.", "when": "pregnant_at_divorce"},
        {"text": "حيث أنه نتج عن تلك العلاقة الزوجية ازدياد {children_word}: {children_inline} (عقد ميلاد مرفق).", "when": "children"},
        {"text": "حيث أن الأب منذ الازدياد وهو يقوم بالإنفاق والزيارة.", "when": "father_pays"},
    ],
    "sentence_bank": [
        S("formalize", "حيث أن الطرفين ولأجل إعطاء صبغة رسمية للنفقة والزيارة يتقدمان أمام هيئة المحكمة الموقرة بطلبهما الحالي.", "لإضفاء الصبغة الرسمية على النفقة والزيارة"),
        S("mother_care", "حيث أن {children_word} تحت الكفالة المادية والأدبية للأم منذ الانفصال.", "الأطفال في كفالة الأم", default=True),
    ],
    "legal": [],
    "transition": "حيث أن {P.plaintiff} {P.requests} الحكم بإسناد حضانة {children_word} {children_inline} لأمها ومنحها الولاية عليها تحت نفقة أبيها بواقع {alimony} للشهر لكل واحد منهم تسري ابتداء من تاريخ النطق بالحكم إلى غاية سقوطها شرعا أو قانونا، مع منح الأب حق الزيارة {visit}{housing_clause}.",
    "requests_shape": "قبول الدعوى شكلا.",
    "requests": "الحكم بإسناد حضانة {children_word} {children_inline} لأمها ومنحها الولاية عليها تحت نفقة أبيها بواقع {alimony} للشهر لكل واحد منهم تسري ابتداء من تاريخ النطق بالحكم إلى غاية سقوطها شرعا أو قانونا.\nمنح الأب حق زيارة {children_word} {visit}.{housing_request}",
    "costs": "الحكم بما هو قانوني فيما يتعلق بالمصاريف القضائية.",
    "attachments": ["حكم شؤون الأسرة", "عقد ميلاد {children_word}", "بطاقة عائلية"],
}

PETITION_ALIMONY_REVIEW = {
    "key": "petition_alimony_review",
    "family": "petition",
    "group": "عرائض شؤون الأسرة",
    "section": "قسم شؤون الأسرة",
    "with_prosecutor": True,
    "shape": _FAMILY_SHAPE,
    "title": "عريضة مراجعة النفقة وبدل الإيجار (رفع المبلغ)",
    "description": "مضى أكثر من سنة على الحكم وارتفعت المصاريف (المواد 72، 75، 78 إلى 80 ق.أ).",
    "fields": [
        F("judgment_date", "تاريخ حكم الطلاق/النفقة", "date", required=True),
        F("judgment_index", "فهرس رقم", required=True),
        F("judgment_summary", "ما قضى به الحكم (الحضانة/النفقة/الزيارة/السكن)", "textarea", required=True),
        F("children", "الأبناء المحضونون (الأسماء وتواريخ الميلاد)", "textarea", required=True),
        F("current_alimony", "النفقة الحالية لكل طفل (دج)", "money", required=True),
        F("new_alimony", "النفقة المطلوبة لكل طفل (دج)", "money", required=True),
        F("current_rent", "بدل الإيجار الحالي (دج)", "money"),
        F("new_rent", "بدل الإيجار المطلوب (دج)", "money"),
        F("appeal_ref", "قرار المجلس المعدِّل (إن وُجد)", placeholder="قرار غرفة شؤون الأسرة لمجلس قضاء بجاية بتاريخ ..."),
        F("not_remarried", "المدعية لم تعد الزواج", "checkbox", default=True),
        F("renting", "المدعية تستأجر سكنا لممارسة الحضانة", "checkbox"),
    ],
    "auto_facts": [
        {"text": "حيث أن المدعية {P.divorced_of} {D.defendant} بموجب الحكم الصادر عن محكمة الحال قسم شؤون الأسرة بتاريخ {judgment_date} فهرس رقم {judgment_index}، وهو الحكم الذي قضى بـ{judgment_summary_inline}.", "when": "judgment_date"},
        {"text": "حيث أنه بموجب {appeal_ref} تم تعديل المبالغ المحكوم بها.", "when": "appeal_ref"},
        {"text": "حيث أن الأبناء {children_inline} يعيشون تحت الكفالة المادية والأدبية للمدعية.", "when": "children"},
        {"text": "حيث أن المدعية لم تعد الزواج بعد.", "when": "not_remarried"},
        {"text": "حيث أن المدعية مستأجرة لسكن لممارسة الحضانة بأجر شهري يفوق بكثير المبلغ المحكوم به كبدل إيجار.", "when": "renting"},
    ],
    "sentence_bank": [
        S("year", "حيث أن الحكم الذي قضى بالنفقة والإيجار مضى عليه أكثر من سنة.", "مضت سنة على الحكم", default=True),
        S("insufficient", "حيث أن الثابت من الوقائع وظروف المعاش والمتطلبات اليومية أن مبلغ النفقة والإيجار لم يعودا كافيين لتغطية المتطلبات اليومية، خاصة وأن الأبناء يزاولون دراستهم وقد كبروا وكبرت معهم مصاريفهم.", "المبلغ لم يعد كافيا", default=True),
        S("prices", "حيث أن ارتفاع أسعار جميع المواد من مأكل وملبس وعلاج وتمدرس يجعل المبالغ المحكوم بها غير متناسبة مع المستوى المعيشي الحالي.", "ارتفاع الأسعار", default=True),
    ],
    "legal": [
        {"id": "l72", "text": "حيث أن أحكام المواد 72، 75، 78، 79 و80 من قانون الأسرة تمنح المدعية حق المطالبة بمراجعة هذه المبالغ تماشيا مع المستوى المعيشي الحالي."},
    ],
    "transition": "حيث أن المدعية تلتمس من هيئة المحكمة الموقرة رفع مبلغ النفقة الغذائية المحكوم بها للأبناء من {current_alimony} إلى {new_alimony} لكل واحد منهم{rent_transition}، تسري من تاريخ رفع الدعوى إلى غاية سقوطها شرعا أو قانونا.",
    "requests_shape": "التصريح بقبول الدعوى شكلا.",
    "requests": "الحكم بمراجعة النفقة الغذائية المحكوم بها لفائدة الأبناء المحضونين {children_inline} من مبلغ {current_alimony} إلى {new_alimony} للشهر لكل واحد منهم{rent_request}، تسري من تاريخ رفع الدعوى إلى غاية سقوطها شرعا أو قانونا.",
    "attachments": ["حكم شؤون الأسرة صادر في {judgment_date}", "{appeal_ref}", "عقود ميلاد الأبناء", "شهادات مدرسية"],
}

PETITION_DROP_ALIMONY = {
    "key": "petition_drop_alimony",
    "family": "petition",
    "group": "عرائض شؤون الأسرة",
    "section": "قسم شؤون الأسرة",
    "with_prosecutor": True,
    "shape": _FAMILY_SHAPE,
    "title": "عريضة إسقاط النفقة / الحضانة / بدل الإيجار",
    "description": "الابن بلغ سن الرشد أو أصبح قادرا على الكسب، أو زالت أسباب بدل الإيجار.",
    "fields": [
        F("judgment_date", "تاريخ الحكم الذي قضى بالحضانة والنفقة", "date", required=True),
        F("judgment_index", "فهرس رقم", required=True),
        F("judgment_summary", "ما قضى به الحكم", "textarea", required=True),
        F("child_name", "اسم الابن المعني", required=True),
        F("child_birth", "تاريخ ميلاده", "date", required=True),
        F("child_age", "عمره الآن", "number"),
        F("reasons", "أسباب الإسقاط", "select", required=True, options=[("adult", "بلغ سن الرشد"), ("adult_earn", "بلغ سن الرشد وأصبح قادرا على الكسب"), ("stopped_school", "بلغ سن الرشد وتوقف عن الدراسة وقادر على الكسب"), ("married", "تزوجت البنت"), ("other", "سبب آخر (يُكتب في الوقائع)")]),
        F("drop_rent", "إسقاط بدل الإيجار أيضا", "checkbox"),
    ],
    "auto_facts": [
        {"text": "حيث أن {D.defendant} {D.divorced_of} المدعي بموجب الحكم الصادر عن محكمة الحال قسم شؤون الأسرة بتاريخ {judgment_date} فهرس رقم {judgment_index}، وهو الحكم الذي قضى بـ{judgment_summary_inline}.", "when": "judgment_date"},
        {"text": "حيث أن الابن {child_name} من مواليد {child_birth} ويبلغ من العمر {child_age} سنة، وبالتالي فقد وصل سن الرشد.", "when": "child_age"},
        {"text": "حيث أن الابن {child_name} توقف عن الدراسة.", "when": {"field": "reasons", "value": "stopped_school"}},
        {"text": "حيث أن الابن {child_name} أصبح قادرا على الكسب.", "when": {"field": "reasons", "in": ["adult_earn", "stopped_school"]}},
        {"text": "حيث أن البنت {child_name} تزوجت وانتقلت إلى بيت الزوجية.", "when": {"field": "reasons", "value": "married"}},
    ],
    "sentence_bank": [],
    "legal": [],
    "transition": "حيث أن المدعي يلتمس من هيئة المحكمة الموقرة إسقاط نفقة الابن {child_name} المولود بتاريخ {child_birth} {reasons_label}{drop_rent_clause}.",
    "requests_shape": "التصريح بقبول الدعوى شكلا.",
    "requests": "الحكم بإسقاط نفقة الابن {child_name} المولود بتاريخ {child_birth} {reasons_label}{drop_rent_clause}.",
    "attachments": ["حكم شؤون الأسرة صادر في {judgment_date}", "عقد ميلاد الابن {child_name}"],
}

PETITION_INTERDICTION = {
    "key": "petition_interdiction",
    "family": "petition",
    "group": "عرائض شؤون الأسرة",
    "section": "قسم شؤون الأسرة",
    "with_prosecutor": True,
    "shape": _FAMILY_SHAPE,
    "title": "عريضة الحجر وتعيين مقدم",
    "description": "قريب فاقد الأهلية (إعاقة ذهنية/تقدم في السن) يحتاج إلى مقدم (المادتان 102 و104 ق.أ).",
    "fields": [
        F("relation", "صلة المدعي بالمطلوب الحجر عليه", "select", required=True, options=[("parent", "الأب/الأم"), ("child", "الابن/الابنة"), ("sibling", "الشقيق/الشقيقة"), ("spouse", "الزوج/الزوجة"), ("other", "قريب آخر")]),
        F("relation_text", "الصلة بالحروف (كما تُكتب في النص)", required=True, placeholder="ابنة / شقيق / زوجة"),
        F("condition", "حالة المطلوب الحجر عليه", "textarea", required=True, placeholder="إعاقة ذهنية بنسبة 100% / اضطرابات معرفية مع التقدم في السن..."),
        F("disability_card", "بطاقة الإعاقة (الجهة/التاريخ/الرقم) إن وُجدت", width="full"),
        F("reason", "الحاجة العملية للحجر", placeholder="فتح حساب بريدي لصرف المنحة / التصرف في شؤونه الإدارية"),
        F("no_objection", "باقي الأقارب لا يعارضون", "checkbox", default=True),
        F("expert_subsidiary", "طلب احتياطي بتعيين خبير طبي", "checkbox", default=True),
    ],
    "auto_facts": [
        {"text": "حيث أن {P.plaintiff} {relation_text} {D.defendant}.", "when": "relation_text"},
        {"text": "حيث أن {D.defendant} {condition_inline}، مما حال دون قدرته على إدارة شؤونه المدنية والإدارية بمفرده وأصبح بحاجة إلى مساعدة الغير.", "when": "condition"},
        {"text": "حيث أن ذلك ثابت من خلال بطاقة الإعاقة {disability_card} (صورة مرفقة).", "when": "disability_card"},
        {"text": "حيث أن {P.plaintiff} يصادف عراقيل جراء عدم استطاعة {D.defendant} التصرف في شؤونه، خاصة {reason}.", "when": "reason"},
        {"text": "حيث أن باقي الأقارب لا يعارضون تعيين {P.plaintiff} مقدما على {D.defendant}.", "when": "no_objection"},
    ],
    "sentence_bank": [
        S("care", "حيث أن {D.defendant} يعيش تحت الكفالة المادية والأدبية لـ{P.plaintiff} ويقيم عنده بنفس العنوان ويضمن له أحسن رعاية.", "يعيش في كفالتي وبعنواني", default=True),
    ],
    "legal": [
        {"id": "l102", "text": "حيث أنه وطبقا لنص المادة 102 من قانون الأسرة فإن الحجر يكون بناء على طلب أحد الأقارب أو من له مصلحة أو من النيابة العامة."},
        {"id": "l104", "text": "حيث أن المادة 104 من قانون الأسرة توجب تعيين مقدم في نفس الحكم القاضي بالحجر للقيام برعاية شؤون ومصالح المحجور عليه."},
    ],
    "transition": "حيث أن {P.plaintiff} وبدعوى الحال يتقدم أمام عدالتكم الموقرة {P.requesting} التصريح بالحجر على {D.defendant} وتعيينه مقدما عليه للقيام مقامه في جميع أموره المدنية والإدارية.",
    "requests": "التصريح بالحجر على {defendant_full}، وتعيين {plaintiff_full} مقدما عليه للقيام مقامه في جميع أموره المدنية والإدارية، مع الأمر بنشر منطوق الحكم بلوحة إعلانات المحكمة والبلدية مقر سكن المحجور عليه بسعي من المقدم.",
    "costs": "جعل المصاريف القضائية كما يجب قانونا.",
    "attachments": ["عقد ميلاد المدعي", "عقد ميلاد المطلوب الحجر عليه", "بطاقة عائلية", "صورة من بطاقة الإعاقة", "صورة من بطاقة التعريف الوطنية للطرفين"],
}

PETITION_REPLACE_GUARDIAN = {
    "key": "petition_replace_guardian",
    "family": "petition",
    "group": "عرائض شؤون الأسرة",
    "section": "قسم شؤون الأسرة",
    "with_prosecutor": True,
    "shape": _FAMILY_SHAPE,
    "title": "عريضة استبدال المقدم (بعد وفاته أو تنازله)",
    "description": "صدر حكم بالحجر سابقا وتوفي المقدم أو تنازل، ويطلب قريب آخر تعيينه مكانه.",
    "fields": [
        F("ward_name", "اسم المحجور عليه", required=True),
        F("ward_full", "هويته الكاملة (لأبيه/لأمه/تاريخ ومكان الميلاد)", width="full", required=True),
        F("ward_relation", "صلة المدعي بالمحجور عليه", required=True, placeholder="شقيقة / زوجها"),
        F("old_judgment", "حكم الحجر السابق (التاريخ/الرقم/الفهرس)", width="full", required=True),
        F("old_guardian", "اسم المقدم السابق", required=True),
        F("old_guardian_relation", "صلته بالمحجور عليه", placeholder="والده / شقيقه"),
        F("replace_reason", "سبب الاستبدال", "select", required=True, options=[("death", "وفاة المقدم"), ("waiver", "تنازل المقدم لتقدمه في السن"), ("other", "سبب آخر")]),
        F("death_date", "تاريخ وفاة المقدم (إن كان السبب الوفاة)", "date"),
    ],
    "auto_facts": [
        {"text": "حيث أن {P.plaintiff} {ward_relation} للمحجور عليه المسمى {ward_name}.", "when": "ward_name"},
        {"text": "حيث أن {old_guardian} ({old_guardian_relation}) سبق وأن استصدر حكما بالحجر على {ward_name} عن محكمة الحال قسم شؤون الأسرة {old_judgment}، قضت فيه المحكمة بتعيينه مقدما عليه (صورة من الحكم مرفقة).", "when": "old_judgment"},
        {"text": "حيث أن المقدم {old_guardian} وافته المنية بتاريخ {death_date} (شهادة وفاة مرفقة).", "when": {"field": "replace_reason", "value": "death"}},
        {"text": "حيث أن المقدم {old_guardian} ونظرا لتقدمه في السن لا يعارض تعيين {P.plaintiff} مقدما مكانه.", "when": {"field": "replace_reason", "value": "waiver"}},
    ],
    "sentence_bank": [
        S("care", "حيث أن المحجور عليه بقي يعيش تحت الكفالة المادية والأدبية لـ{P.plaintiff} ويقيم عنده بنفس العنوان ويضمن له أحسن رعاية.", "يعيش في كفالتي", default=True),
        S("no_objection", "حيث أن باقي الأقارب لا يعارضون تعيين {P.plaintiff} مقدما على المحجور عليه.", "الأقارب لا يعارضون", default=True),
        S("obstacles", "حيث أن {P.plaintiff} يصادف عراقيل جراء عدم استطاعة المحجور عليه التصرف في شؤونه المدنية والإدارية وغياب المقدم.", "أصادف عراقيل إدارية", default=True),
    ],
    "legal": [],
    "transition": "حيث أن {P.plaintiff} وبدعوى الحال يتقدم أمام عدالتكم الموقرة {P.requesting} تعيينه مقدما على أعمال والشؤون اليومية للمحجور عليه {ward_name} للقيام مقامه في جميع أموره المدنية والإدارية.",
    "requests": "الحكم باستبدال المقدم {old_guardian} بسبب {replace_reason_label}، وتعيين {plaintiff_full} مقدما على المحجور عليه {ward_full} للقيام بشؤونه المالية والإدارية، مع الأمر بنشر منطوق الحكم بلوحة إعلانات المحكمة والبلدية مقر سكن المحجور عليه بسعي من المقدم.",
    "costs": "الحكم بما هو قانوني فيما يتعلق بالمصاريف القضائية.",
    "attachments": ["صورة من حكم الحجر الصادر {old_judgment} ممهور بالصيغة التنفيذية", "شهادة وفاة المقدم السابق", "عقد ميلاد المدعي", "عقد ميلاد المحجور عليه", "بطاقة عائلية", "صورة من بطاقة التعريف الوطنية للمدعي وللمحجور عليه"],
}

PETITION_CIVIL_STATUS = {
    "key": "petition_civil_status",
    "family": "petition",
    "group": "عرائض شؤون الأسرة",
    "section": "قسم شؤون الأسرة",
    "shape": _FAMILY_SHAPE,
    "title": "عريضة إثبات زواج / تسجيل طلاق / إلغاء عقد (الحالة المدنية)",
    "description": "تسوية وضعية قديمة غير مسجلة بالحالة المدنية؛ ترفع ضد وكيل الجمهورية أو بحضوره.",
    "fields": [
        F("kind", "نوع الطلب", "select", required=True, options=[("marriage", "إثبات/تثبيت زواج غير مسجل"), ("divorce", "تسجيل طلاق رضائي قديم"), ("annul", "إلغاء عقد زواج خاطئ وإعادة تسجيله")]),
        F("spouse1", "الزوج (الهوية الكاملة: لأبيه وأمه، تاريخ ومكان الميلاد)", "textarea", required=True),
        F("spouse2", "الزوجة (الهوية الكاملة)", "textarea", required=True),
        F("event_date", "تاريخ/سنة الزواج أو الطلاق", required=True, placeholder="خلال سنة 1920 / 30/10/1917"),
        F("event_place", "مكانه (بلدية)", required=True),
        F("registration_commune", "بلدية التسجيل المطلوبة", required=True),
        F("relation_to_plaintiff", "صلة المدعي بالزوجين", required=True, placeholder="جداه من ناحية الأب / والداه / هو الزوج نفسه"),
        F("children", "الأبناء الناتجون عن الزواج (الأسماء وتواريخ الميلاد)", "textarea"),
        F("deaths", "تواريخ وفاة الزوجين (إن توفيا)", placeholder="الجد توفي بتاريخ ... والجدة بتاريخ ..."),
        F("remarriages", "زواج لاحق لأحد الطرفين (للطلاق)", placeholder="أعاد الزوج الزواج بـ... بتاريخ ..."),
        F("obstacle", "العراقيل الناتجة عن عدم التسجيل", default="استحالة تصحيح بعض الأخطاء الإدارية الواردة في وثائق الحالة المدنية للعائلة"),
    ],
    "auto_facts": [
        {"text": "حيث أن {relation_to_plaintiff}: المرحوم {spouse1_inline}، والمرحومة {spouse2_inline}، قد تزوجا على سنة الله ورسوله وذلك {event_date} بـ{event_place}.", "when": {"field": "kind", "value": "marriage"}},
        {"text": "حيث أن هذا الزواج لم يتم تسجيله على دفاتر الحالة المدنية لغاية يومنا هذا بسبب الإغفال وعدم التصريح.", "when": {"field": "kind", "value": "marriage"}},
        {"text": "حيث أن {relation_to_plaintiff}: {spouse1_inline}، و{spouse2_inline}، تزوجا بموجب عقد رسمي مسجل بالحالة المدنية لبلدية {event_place}.", "when": {"field": "kind", "in": ["divorce", "annul"]}},
        {"text": "حيث أن العلاقة الزوجية نتج عنها ازدياد: {children_inline}.", "when": "children"},
        {"text": "حيث أنه وقع طلاق رضائي بين الطرفين {event_date}، ولم يتم تسجيله بالحالة المدنية لغاية يومنا هذا.", "when": {"field": "kind", "value": "divorce"}},
        {"text": "حيث أن {remarriages}.", "when": "remarriages"},
        {"text": "حيث أن {deaths}.", "when": "deaths"},
        {"text": "حيث أن عدم تسجيل هذا {kind_word} نتج عنه عدة عراقيل منها {obstacle}.", "when": "obstacle"},
    ],
    "sentence_bank": [
        S("interest", "حيث أن مصلحة الفروع تقتضي تسوية الوضعية الإدارية للعائلة.", "مصلحة الفروع تقتضي التسوية", default=True),
    ],
    "legal": [],
    "transition": "حيث أن {P.plaintiff} وبدعوى الحال يتقدم أمام عدالتكم الموقرة {P.requesting} التصريح بـ{kind_request} {event_date} بـ{event_place} بين {spouse1_inline} و{spouse2_inline}، مع الأمر بتسجيله على دفاتر الحالة المدنية لبلدية {registration_commune} والتأشير به على هامش عقدي ميلاد الطرفين.",
    "requests": "التصريح بـ{kind_request} {event_date} بـ{event_place} بين {spouse1_inline} و{spouse2_inline}، مع الأمر بتسجيله على دفاتر الحالة المدنية لبلدية {registration_commune} والتأشير به على هامش عقدي ميلاد الطرفين.",
    "costs": "إبقاء المصاريف القضائية كما يجب قانونا.",
    "attachments": ["عقد ميلاد الزوج + شهادة وفاته", "عقد ميلاد الزوجة + شهادة وفاتها", "عقود ميلاد الأبناء", "عقد ميلاد المدعي", "صورة من بطاقة التعريف الوطنية للمدعي"],
}

PETITION_DIVORCE_MUTUAL = {
    "key": "petition_divorce_mutual",
    "family": "petition",
    "group": "عرائض شؤون الأسرة",
    "section": "قسم شؤون الأسرة",
    "with_prosecutor": True,
    "title": "عريضة الطلاق بالتراضي",
    "description": "الزوجان معا يطلبان فك الرابطة الزوجية (المادة 48 ق.أ والمادة 427 ق.إ.م.إ).",
    "subtitle": "طلب الطلاق بالتراضي {before_after} طبقا للمادة 48 من قانون الأسرة والمادة 427 من قانون الإجراءات المدنية والإدارية",
    "shape": "حيث أن دعوى الحال ترد وفق ما نصت عليه أحكام المواد 13، 14 و15 و427 وما يليها من قانون الإجراءات المدنية والإدارية، بما في ذلك إدراج النيابة العامة طرفا في القضية حسب المادة 3 مكرر من قانون الأسرة، مما يلتمس معه قبول الدعوى شكلا ونظرها موضوعا.",
    "opening": "يتشرف المدعيان بالتقدم أمام هيئة المحكمة الموقرة لعرض دعوى الحال على رقابتها وهذا لما سيلي عرضه من أسباب:",
    "fields": [
        F("marriage_date", "تاريخ عقد الزواج", "date", required=True),
        F("marriage_commune", "بلدية التسجيل", required=True),
        F("marriage_number", "رقم العقد"),
        F("consummated", "هل تم الدخول؟", "select", options=[("no", "لم يتم الدخول بعد"), ("yes", "تم الدخول")], default="no"),
        F("children", "الأبناء (إن وُجدوا) وترتيبات الحضانة", "textarea"),
        F("reason", "سبب الطلاق", default="لاستحالة مواصلة هذا الزواج لاختلاف الطرفين في الرؤية للحياة الزوجية"),
        F("husband_full", "هوية الزوج الكاملة (لأبيه وأمه، المزداد بـ... في ...)", "textarea", required=True),
        F("wife_full", "هوية الزوجة الكاملة", "textarea", required=True),
        F("agreement", "اتفاقات أخرى (نفقة العدة/المتعة/السكن...)", "textarea"),
    ],
    "auto_facts": [
        {"text": "حيث أن المدعيين تزوجا على سنة الله ورسوله بموجب عقد رسمي مسجل على دفاتر الحالة المدنية لبلدية {marriage_commune} في {marriage_date} {marriage_number_clause}(نسخة من عقد الزواج مرفقة).", "when": "marriage_date"},
        {"text": "حيث أنه لم يتم الدخول بالمدعية بعد.", "when": {"field": "consummated", "value": "no"}},
        {"text": "حيث أن العلاقة الزوجية نتج عنها ازدياد: {children_inline}.", "when": "children"},
        {"text": "حيث أن الطرفين وبإرادتهما المنفردة ودون أي إكراه قررا فك هذا الزواج بينهما رضائيا {before_after} {reason}.", "when": "reason"},
        {"text": "حيث أن الطرفين اتفقا على ما يلي: {agreement_inline}.", "when": "agreement"},
    ],
    "sentence_bank": [],
    "legal": [
        {"id": "l48", "text": "حيث أنه وطبقا لأحكام المادة 48 من قانون الأسرة والمادة 427 من قانون الإجراءات المدنية والإدارية يلتمس الطرفان التصريح بفك الرابطة الزوجية {before_after} بين المدعية {wife_full_inline} والمدعي {husband_full_inline}، مع الأمر بتسجيله بالحالة المدنية لبلدية {marriage_commune} وعلى هامش عقدي ميلاد الطرفين."},
    ],
    "transition": "",
    "requests": "الإشهاد للطرفين برغبتهما في حل الرابطة الزوجية بالتراضي {before_after} طبقا لأحكام المادة 48 من قانون الأسرة والمادة 427 من قانون الإجراءات المدنية والإدارية.\nالتصريح بتحميل الطرفين مسؤولية حل الرابطة الزوجية ومن ثمة التصريح بفك الرابطة الزوجية {before_after} بين المدعية {wife_full_inline} والمدعي {husband_full_inline}، مع الأمر بتسجيله بالحالة المدنية لبلدية {marriage_commune} وعلى هامش عقدي ميلاد الطرفين.{children_request}",
    "costs": "الحكم بالمصاريف القضائية كما يجب قانونا.",
    "attachments": ["نسخة من عقد الزواج مسجل بتاريخ {marriage_date}", "بطاقة عائلية", "عقدا ميلاد الطرفين"],
}

PETITION_TATLIQ = {
    "key": "petition_tatliq",
    "family": "petition",
    "group": "عرائض شؤون الأسرة",
    "section": "قسم شؤون الأسرة",
    "with_prosecutor": True,
    "shape": _FAMILY_SHAPE,
    "title": "عريضة التطليق للضرر (بطلب من الزوجة)",
    "description": "الزوجة تطلب التطليق لضرر معتبر شرعا (المادة 53 ق.أ) مع النفقة والحضانة والتعويض.",
    "opening": "تتشرف المدعية بالتقدم أمام هيئة المحكمة الموقرة لعرض دعوى الحال على رقابتها وهذا لما سيلي عرضه من أسباب:",
    "fields": [
        F("marriage_date", "تاريخ عقد الزواج", "date", required=True),
        F("marriage_commune", "بلدية التسجيل", required=True),
        F("marriage_number", "رقم العقد"),
        F("children", "الأبناء (الأسماء وتواريخ الميلاد)", "textarea"),
        F("ground", "سبب التطليق (المادة 53 ق.أ)", "select", required=True, options=[
            ("10", "كل ضرر معتبر شرعا (الفقرة 10)"), ("1", "عدم الإنفاق بعد صدور الحكم بوجوبه (الفقرة 1)"), ("5", "الغيبة بعد مضي سنة بدون عذر ولا نفقة (الفقرة 5)"), ("6", "الهجر في المضجع فوق أربعة أشهر (الفقرة 6)"), ("8", "ارتكاب فاحشة مبينة (الفقرة 8)"), ("9", "الشقاق المستمر بين الزوجين (الفقرة 9)"),
        ]),
        F("harm_facts", "الوقائع المسببة للضرر", "textarea", required=True, placeholder="هجرها هي وابنها لمدة تفوق 7 أشهر دون إنفاق..."),
        F("penal_judgment", "حكم جزائي ضد الزوج (إن وُجد: التاريخ/الرقم/التهمة/العقوبة)", "textarea", placeholder="حكم جنح صادر في 28/10/2026 رقم ... بإدانته بجنحة الإهمال العائلي و..."),
        F("maintenance", "نفقة الإهمال الشهرية المطلوبة (دج)", "money"),
        F("maintenance_from", "تسري من", placeholder="الفاتح جانفي 2026"),
        F("compensation", "التعويض عن الضرر (دج)", "money"),
        F("idda", "نفقة العدة (دج)", "money"),
        F("custody_alimony", "نفقة الأبناء الشهرية لكل طفل (دج)", "money"),
        F("rent", "بدل الإيجار الشهري (دج)", "money"),
    ],
    "auto_facts": [
        {"text": "حيث أن المدعى عليه تزوج بالمدعية على سنة الله ورسوله بموجب عقد رسمي مسجل بالحالة المدنية لبلدية {marriage_commune} بتاريخ {marriage_date} {marriage_number_clause}(نسخة من عقد الزواج مرفقة).", "when": "marriage_date"},
        {"text": "حيث أن ذات العلاقة الزوجية نتج عنها ازدياد: {children_inline} (بطاقة عائلية مرفقة).", "when": "children"},
        {"text": "حيث أن العلاقة الزوجية في بدايتها كانت هادئة يسودها الاحترام المتبادل، لكن مع مرور الوقت {harm_facts_inline}.", "when": "harm_facts"},
        {"text": "حيث أن المدعية أمام هذا الوضع اضطرت إلى اللجوء إلى القضاء الجزائي لإنصافها، أين صدر {penal_judgment_inline}.", "when": "penal_judgment"},
    ],
    "sentence_bank": [
        S("abandon", "حيث أن المدعى عليه تخلى عن كافة واجباته الزوجية والعائلية وترك المدعية بدون نفقة ولا سند مادي أو معنوي.", "تخلى عن واجباته وتركها دون نفقة", default=True),
        S("penal_proof", "حيث أن الحكم الجزائي يعد دليلا قاطعا وحجة ثابتة في إلحاق الضرر بالمدعية، وهو ما استقر عليه الاجتهاد القضائي للمحكمة العليا من أن إدانة الزوج بجنحة الإهمال العائلي تشكل ضررا محققا يبرر التطليق.", "الحكم الجزائي حجة على الضرر"),
        S("cant_continue", "حيث أن المدعية تضررت كثيرا من هذا السلوك ولم يعد بمقدورها استمرار الحياة الزوجية.", "لم يعد بمقدورها الاستمرار", default=True),
    ],
    "legal": [
        {"id": "l53", "text": "حيث أن المادة 53 من قانون الأسرة في فقرتها {ground} تجيز للزوجة طلب التطليق {ground_label}."},
    ],
    "transition": "",
    "requests": "التصريح بتطليق المدعية من المدعى عليه للضرر المعتبر شرعا وقانونا وفك الرابطة الزوجية بينهما، مع الأمر بتسجيل هذا الطلاق بسجلات الحالة المدنية وعلى هامش عقدي ميلاد الطرفين.\n{maintenance_request}{compensation_request}{idda_request}{custody_request}",
    "attachments": ["نسخة من عقد الزواج مسجل بتاريخ {marriage_date}", "بطاقة عائلية", "{penal_attachment}"],
}

PETITION_FAMILY_GENERIC = {
    "key": "petition_family_generic",
    "family": "petition",
    "group": "عرائض شؤون الأسرة",
    "section": "قسم شؤون الأسرة",
    "with_prosecutor": True,
    "shape": _FAMILY_SHAPE,
    "title": "عريضة شؤون الأسرة (موضوع حر)",
    "description": "لأي طلب آخر أمام قسم شؤون الأسرة: الرجوع إلى بيت الزوجية، إثبات نسب، نفقة أقارب...",
    "fields": [
        F("object", "موضوع الدعوى باختصار", required=True, width="full"),
        F("demand", "المطلوب من المحكمة (في الموضوع)", "textarea", required=True, width="full"),
        F("legal_text", "الأساس القانوني (اختياري)", width="full", placeholder="المادة ... من قانون الأسرة"),
    ],
    "auto_facts": [],
    "sentence_bank": [],
    "legal": [{"id": "l", "text": "حيث أن طلب {P.plaintiff} يجد أساسه في {legal_text}."}],
    "transition": "حيث أن {P.plaintiff} وبدعوى الحال يتقدم أمام عدالتكم الموقرة {P.requesting} {demand_inline}.",
    "requests": "{demand_inline}",
    "costs": "الحكم بما هو قانوني فيما يتعلق بالمصاريف القضائية.",
    "attachments": [],
}

DOCTYPES = [
    PETITION_PASSAGE, PETITION_PROPERTY, PETITION_URGENT_STOP, PETITION_RESUME_EXPERT, PETITION_LAPSE,
    PETITION_CIVIL_GENERIC,
    PETITION_CUSTODY, PETITION_ALIMONY_REVIEW, PETITION_DROP_ALIMONY, PETITION_INTERDICTION, PETITION_REPLACE_GUARDIAN,
    PETITION_CIVIL_STATUS, PETITION_DIVORCE_MUTUAL, PETITION_TATLIQ, PETITION_FAMILY_GENERIC,
]


def _inline(text) -> str:
    """يحوّل نصا متعدد الأسطر إلى جملة واحدة مفصولة بفواصل."""
    if not text:
        return ""
    parts = [p.strip().rstrip("،,.") for p in str(text).splitlines() if p.strip()]
    return "، ".join(parts)


def enrich_context(doctype: dict, data: dict, ctx: dict) -> None:
    key = doctype["key"]
    # نسخ "inline" لكل حقل نصي متعدد الأسطر
    for f in doctype.get("fields", []):
        if f["type"] == "textarea":
            ctx[f["name"] + "_inline"] = _inline(ctx.get(f["name"], ""))
    if key == "petition_passage":
        ctx["relationship_clause"] = {"cousins": "أبناء عمومة ومتجاوران في السكن", "neighbors": "متجاوران في السكن", "relatives": "أقارب ومتجاوران في السكن"}.get(ctx.get("relationship"), "")
        pt = ctx.get("passage_type", "vehicles")
        ctx["passage_label"] = {"vehicles": "طريق للمركبات", "pedestrian": "ممر للراجلين", "both": "ممر للراجلين والمركبات"}[pt]
        ctx["passage_use"] = {"vehicles": "راجلا وبواسطة المركبات", "pedestrian": "راجلا", "both": "راجلا وبواسطة المركبات"}[pt]
        ctx["obstacle_date_clause"] = f"بتاريخ {ctx['obstacle_date']} " if ctx.get("obstacle_date") else ""
    elif key == "petition_property":
        ctx["origin_clause"] = {"deed": "مالك بموجب عقد رسمي لـ", "inherit": "مالك عن سلفه لـ", "father": "تنازل له والده عن", "daftar": "مالك بموجب دفتر عقاري لـ", "hiyaza": "حائز بموجب شهادة حيازة لـ"}.get(ctx.get("origin"), "مالك لـ")
        if ctx.get("origin_ref"):
            ctx["origin_clause"] += f" ({ctx['origin_ref']})"
        ctx["land_area_clause"] = f"ذات مساحة {ctx['land_area']} " if ctx.get("land_area") else ""
        ctx["land_ref_clause"] = f"مرقمة {ctx['land_ref']} " if ctx.get("land_ref") else ""
        ctx["order_ref_clause"] = f"تنفيذا للأمر الصادر عن رئيس محكمة {ctx['court_short']} {ctx['order_ref']} " if ctx.get("order_ref") else ""
    elif key == "petition_resume_expert":
        ctx["approval_label"] = "المصادقة الكلية" if ctx.get("approval") == "full" else "المصادقة الجزئية"
        ctx["compensation_clause"] = f"إلزام المرجع ضده بأن يؤدي للمرجع مبلغ {ctx['compensation']} تعويضا عن مختلف الأضرار اللاحقة به." if ctx.get("compensation") else ""
    elif key == "petition_civil_generic":
        ctx["penalty_clause"] = f"، وتحت طائلة غرامة تهديدية قدرها {ctx['penalty']} عن كل يوم تأخير من تاريخ النطق بالحكم" if ctx.get("penalty") else ""
        ctx["compensation_clause"] = f"، مع إلزامه بأن يؤدي له مبلغ {ctx['compensation']} تعويضا عن مختلف الأضرار المادية والمعنوية والمقاومة التعسفية" if ctx.get("compensation") else ""
        ctx["compensation_request"] = f"إلزام {ctx['D'].defendant} بأن يؤدي لـ{ctx['P'].plaintiff} مبلغ {ctx['compensation']} تعويضا عن مختلف الأضرار المادية والمعنوية والمقاومة التعسفية." if ctx.get("compensation") else ""
        if ctx.get("expert_request") and not data.get("subsidiary_text"):
            data["subsidiary_text"] = ctx["expert_request"]
    elif key == "petition_custody":
        ctx["housing_clause"] = f"، مع إلزام الأب بتوفير مسكن ملائم لممارسة الحضانة وإن تعذر عليه ذلك دفع بدل إيجار شهري بواقع {ctx['housing']}" if ctx.get("housing") else ""
        ctx["housing_request"] = f"\nإلزام الأب بتوفير مسكن ملائم لممارسة الحضانة، وإن تعذر عليه ذلك دفع بدل إيجار شهري بواقع {ctx['housing']} يسري من تاريخ النطق بالحكم إلى غاية سقوط الحضانة شرعا أو قانونا." if ctx.get("housing") else ""
    elif key == "petition_alimony_review":
        if ctx.get("current_rent") and ctx.get("new_rent"):
            ctx["rent_transition"] = f"، ورفع مبلغ بدل الإيجار من {ctx['current_rent']} إلى {ctx['new_rent']} للشهر الواحد"
            ctx["rent_request"] = f"، ورفع مبلغ بدل الإيجار من {ctx['current_rent']} إلى {ctx['new_rent']} للشهر الواحد"
        else:
            ctx["rent_transition"] = ctx["rent_request"] = ""
    elif key == "petition_drop_alimony":
        ctx["reasons_label"] = {"adult": "لبلوغه سن الرشد", "adult_earn": "لبلوغه سن الرشد وقدرته على الكسب", "stopped_school": "لبلوغه سن الرشد وتوقفه عن الدراسة وقدرته على الكسب", "married": "لزواجها", "other": ""}.get(ctx.get("reasons"), "")
        ctx["drop_rent_clause"] = f"، وإسقاط بدل الإيجار المحكوم به لفائدة {ctx['D'].defendant}" if ctx.get("drop_rent") else ""
    elif key == "petition_replace_guardian":
        ctx["replace_reason_label"] = {"death": "وفاته", "waiver": "تنازله عن تولي التقديم", "other": "تعذر قيامه بمهامه"}.get(ctx.get("replace_reason"), "")
    elif key == "petition_civil_status":
        kind = ctx.get("kind", "marriage")
        ctx["kind_word"] = {"marriage": "الزواج", "divorce": "الطلاق", "annul": "الزواج"}[kind]
        ctx["kind_request"] = {"marriage": "إثبات الزواج المنعقد", "divorce": "تسجيل الطلاق الواقع", "annul": "إلغاء عقد الزواج المسجل خطأ وإعادة تسجيله مع الزوجة الحقيقية، الزواج المنعقد"}[kind]
        ctx["spouse1_inline"] = _inline(ctx.get("spouse1"))
        ctx["spouse2_inline"] = _inline(ctx.get("spouse2"))
        if not ctx["defendants"] and "against_prosecutor" not in data:
            data["against_prosecutor"] = True
    elif key == "petition_divorce_mutual":
        ctx["before_after"] = "قبل البناء" if ctx.get("consummated") == "no" else ""
        ctx["marriage_number_clause"] = f"تحت رقم {ctx['marriage_number']} " if ctx.get("marriage_number") else ""
        ctx["husband_full_inline"] = _inline(ctx.get("husband_full"))
        ctx["wife_full_inline"] = _inline(ctx.get("wife_full"))
        ctx["children_request"] = f"\nالمصادقة على اتفاق الطرفين بشأن الأبناء: {ctx['children_inline']}." if ctx.get("children") else ""
        # في الطلاق بالتراضي الطرفان مدعيان معا
        if data.get("defendants") and not ctx.get("_rebuild"):
            data["plaintiffs"] = list(data.get("plaintiffs", [])) + [d for d in data["defendants"] if d.get("name")]
            data["defendants"] = []
            ctx["_rebuild"] = True
    elif key == "petition_tatliq":
        ctx["marriage_number_clause"] = f"تحت رقم {ctx['marriage_number']} " if ctx.get("marriage_number") else ""
        ctx["ground_label"] = {"10": "لكل ضرر معتبر شرعا", "1": "لعدم الإنفاق بعد صدور الحكم بوجوبه", "5": "للغيبة بعد مضي سنة بدون عذر ولا نفقة", "6": "للهجر في المضجع فوق أربعة أشهر", "8": "لارتكاب فاحشة مبينة", "9": "للشقاق المستمر بين الزوجين"}.get(ctx.get("ground"), "")
        ctx["maintenance_request"] = f"إلزام المدعى عليه بأن يدفع للمدعية نفقة إهمال شهرية بواقع {ctx['maintenance']} ابتداء من {ctx['maintenance_from'] or 'تاريخ رفع الدعوى'} إلى غاية النطق بالحكم.\n" if ctx.get("maintenance") else ""
        ctx["compensation_request"] = f"إلزام المدعى عليه بأن يدفع للمدعية مبلغ {ctx['compensation']} تعويضا عن الضرر.\n" if ctx.get("compensation") else ""
        ctx["idda_request"] = f"إلزام المدعى عليه بأن يدفع للمدعية مبلغ {ctx['idda']} نفقة عدة.\n" if ctx.get("idda") else ""
        if ctx.get("children") and ctx.get("custody_alimony"):
            rent = f"، مع توفير مسكن لممارسة الحضانة وإن تعذر عليه دفع بدل إيجار شهري بواقع {ctx['rent']}" if ctx.get("rent") else ""
            ctx["custody_request"] = f"التصريح بإسناد حضانة الأبناء ({ctx['children_inline']}) للمدعية مع منحها الولاية عليهم تحت نفقة والدهم المدعى عليه بواقع {ctx['custody_alimony']} للشهر لكل واحد منهم تسري من تاريخ رفع الدعوى إلى غاية سقوطها شرعا أو قانونا{rent}."
        else:
            ctx["custody_request"] = ""
        ctx["penal_attachment"] = "حكم جنح" if ctx.get("penal_judgment") else ""
