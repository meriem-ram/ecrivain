"""الشكاوى الجزائية الموجهة إلى وكيل الجمهورية."""

from __future__ import annotations

from .base import F, S

# فقرة الطلب الختامية المشتركة (بصيغة المتكلم)
_REQ_COMMON = (
    "لذا {P.i_pref} {P.i_preferred} التقدم إليكم بهذه الشكوى {P.requesting} منكم فتح تحقيق في موضوع شكوى الحال "
    "ومن ثمة اتخاذ {D.against} كافة الإجراءات القانونية التي ترونها مناسبة و{D.prosecute} جزائيا بالتهم المنوه عنها أعلاه "
    "{D.deter}، وقبول تأسيسي كطرف مدني للمطالبة بالتعويض."
)

COMPLAINT_ASSAULT = {
    "key": "complaint_assault",
    "family": "complaint",
    "group": "شكاوى جزائية",
    "title": "شكوى من أجل الضرب والجرح العمدي",
    "description": "اعتداء جسدي، مع أو بدون أداة، وقد يُضاف السب والشتم والتهديد.",
    "subject": "شكوى من أجل الضرب والجرح العمدي{weapon_clause}{extra_charges_clause}",
    "subject_ref": "المادة 264 من قانون العقوبات",
    "fields": [
        F("incident_date", "تاريخ الواقعة", "date", required=True),
        F("incident_time", "الساعة التقريبية", placeholder="حوالي الساعة الرابعة مساء"),
        F("incident_place", "مكان الواقعة", placeholder="أمام مسكني / بالطريق العام بقرية..."),
        F("weapon", "الأداة المستعملة (إن وُجدت)", placeholder="عصي، حجارة، سلاح أبيض..."),
        F("extra_charges", "تهم إضافية", "select", options=[("", "لا شيء"), ("insult", "السب والشتم"), ("threat", "التهديد"), ("both", "السب والشتم والتهديد بالتصفية الجسدية")]),
        F("itt_days", "مدة العجز عن العمل (بالأيام)", "number"),
        F("medical_date", "تاريخ الشهادة الطبية", "date"),
        F("witnesses", "الشهود (إن وُجدوا)", placeholder="ابنتي المسماة ... / الجار المسمى ..."),
    ],
    "auto_facts": [
        {"text": "حيث أنه بتاريخ {incident_date} {incident_time} وبينما كنت {incident_place_clause} تفاجأت بـ{D.accused} {D.ambush}.", "when": "incident_date"},
    ],
    "sentence_bank": [
        S("push", "حيث أن {D.accused} {D.he_pushed} بقوة مما أدى إلى سقوطي أرضا {D.beat_me} {weapon_use}في مختلف أنحاء جسدي.", "دفعني وأسقطني أرضا وانهال علي بالضرب", default=True),
        S("insult", "حيث أن {D.accused} {D.not_content} بذلك {D.insulted_me} بأوصاف مشينة أمام الملأ.", "سبّني وشتمني بأوصاف مشينة"),
        S("witness", "حيث أن ذلك كله وقع بحضور {witnesses} الذي شهد الواقعة، مما سبب لي وله صدمة نفسية كبيرة.", "وقع ذلك بحضور شهود"),
        S("injury", "حيث أنه جراء هذا الاعتداء أصبت بعدة أضرار جسدية متفاوتة الخطورة استدعت نقلي للفحص الطبي أين سُلمت لي شهادة طبية تثبت عجزا عن العمل لمدة {itt_days} يوما (شهادة طبية مرفقة).", "أصبت بأضرار وسُلمت لي شهادة طبية بعجز", default=True),
        S("threat", "حيث أن {D.accused} {D.not_content} عند حد الاعتداء الجسدي {D.threatened_me} بالتصفية الجسدية عاجلا أو آجلا.", "هددني بالتصفية الجسدية"),
        S("responsibility", "حيث أنني أحمّل {D.accused} كامل المسؤولية في حالة حدوث أي مكروه لي أو لأحد أفراد عائلتي.", "أحمّله المسؤولية إن حدث لي مكروه", default=True),
        S("previous", "حيث أن هذه ليست المرة الأولى التي يعتدي فيها علي {D.accused}، فقد سبق {D.to_him} ذلك مرارا.", "سبق له الاعتداء علي مرارا"),
    ],
    "legal": [
        {"id": "qualif", "text": "حيث أن هذه الأفعال تشكل جرائم يعاقب عليها قانون العقوبات (الضرب والجرح العمدي{weapon_clause}{extra_charges_clause}) وهي جنح قائمة الأركان."},
    ],
    "requests": _REQ_COMMON,
    "attachments": ["شهادة طبية محررة في {medical_date}"],
}

COMPLAINT_FAMILY_NEGLECT = {
    "key": "complaint_family_neglect",
    "family": "complaint",
    "group": "شكاوى جزائية",
    "title": "شكوى من أجل الإهمال العائلي",
    "description": "الزوج يهجر مقر الأسرة أو يتخلى عن واجباته لأكثر من شهرين (المادة 330 ق.ع).",
    "subject": "شكوى من أجل الإهمال العائلي",
    "subject_ref": "المادة 330 من قانون العقوبات",
    "greeting": "بعد أداء التحية والاحترام للسيد وكيل الجمهورية،",
    "opening": "يشرفني أن أتقدم أمام سيادتكم المحترمة بهذه الشكوى مفادها ما يلي:",
    "fields": [
        F("marriage_date", "تاريخ عقد الزواج", "date", required=True),
        F("marriage_commune", "بلدية تسجيل الزواج", required=True),
        F("marriage_number", "رقم عقد الزواج"),
        F("children_count", "عدد الأطفال", "number", default="0"),
        F("neglect_months", "مدة الإهمال/الهجر (بالأشهر)", "number", required=True),
        F("neglect_start", "متى بدأ الإهمال", placeholder="نهاية شهر ماي 2024"),
        F("situation", "الحالة", "select", options=[("left", "غادر مسكن الزوجية ولم يعد"), ("expelled", "طردني من مسكن الزوجية"), ("at_parents", "أنا في بيت أهلي ولم يسعَ لإرجاعي"), ("pregnant", "تخلى عني وأنا حامل")], required=True),
        F("family_card_date", "تاريخ البطاقة العائلية", "date"),
    ],
    "auto_facts": [
        {"text": "حيث أنني {P.married_i} من {D.accused} بموجب عقد رسمي مسجل بتاريخ {marriage_date} بالحالة المدنية لبلدية {marriage_commune} {marriage_number_clause}(نسخة من عقد الزواج مرفقة).", "when": "marriage_date"},
        {"text": "حيث أن العلاقة الزوجية نتج عنها ازدياد {children_count} أطفال (بطاقة عائلية مرفقة).", "when": {"field": "children_count_nonzero", "value": "True"}},
        {"text": "حيث أن العلاقة الزوجية لم ينتج عنها أي ذرية بعد (بطاقة عائلية مرفقة).", "when": {"field": "children_count_nonzero", "value": "False"}},
        {"text": "حيث أن {D.accused} {D.left_home} مسكن الزوجية {neglect_start} ولم يعد إليه لحد الساعة، متخليا عن واجباته الزوجية اتجاهي واتجاه الأبناء.", "when": {"field": "situation", "value": "left"}},
        {"text": "حيث أن {D.accused} بادر {neglect_start} بطردي بمعية الأبناء من مسكن الزوجية، فأصبحنا دون مأوى ولا نفقة.", "when": {"field": "situation", "value": "expelled"}},
        {"text": "حيث أنني منذ {neglect_months} أشهر وأنا أتواجد بمسكن أهلي ولم يسعَ {D.accused} لإرجاعي إلى مسكن الزوجية ولم يسأل عني لا أنا حية ولا ميتة، ورغم سعيي للاتصال به إلا أنه يغلق الهاتف في وجهي.", "when": {"field": "situation", "value": "at_parents"}},
        {"text": "حيث أن {D.accused} تخلى عني وأنا حامل {neglect_start}، ولم يسأل عني ولم ينفق علي طيلة هذه المدة.", "when": {"field": "situation", "value": "pregnant"}},
    ],
    "sentence_bank": [
        S("no_support", "حيث أن {D.accused} تخلى عن كافة واجباته الزوجية التي يحتمها عليه الشرع والقانون ولم يسأل عنا طيلة كل هذه المدة لا أحياء ولا أموات.", "تخلى عن كل واجباته ولم يسأل عنا", default=True),
        S("burden", "حيث أن هذه المدة قد تحملتها الزوجة التي ليس لها همّ إلا لمّ شمل العائلة ومصلحة الأبناء.", "تحملتُ هذه المدة حفاظا على العائلة", default=True),
        S("beyond", "حيث أن إهمال {D.accused} لعائلته تعدى ما يمكن للزوجة السكوت عنه أو تحمله من جانب معنوي أو مادي من مصاريف ونفقة.", "تجاوز الإهمال حدّ التحمل", default=True),
        S("homeless", "حيث أنني والأبناء أصبحنا متشردين نعيش في العراء دون مأوى.", "أصبحنا بلا مأوى"),
        S("tragic", "حيث أن تعنت {D.accused} عرّضنا أنا وأولادي لوضعية مأساوية تكون عواقبها وخيمة.", "وضعنا مأساوي وعواقبه وخيمة", default=True),
    ],
    "legal": [
        {"id": "qualif", "text": "حيث أن جميع هذه الوقائع تشكل جنحة الإهمال العائلي بركنيها المعنوي والمادي، من عدم الإنفاق لمدة وصلت إلى {neglect_months} أشهر وعدم القيام بواجب الرعاية والتوجيه، وهي الجنحة المنصوص والمعاقب عليها بالمادة 330 من قانون العقوبات."},
    ],
    "requests": (
        "وعليه فإنني فضلت التقدم إليكم بهذه الشكوى ملتمسة منكم فتح تحقيق في موضوعها والبحث عن {D.accused} ومن ثمة اتخاذ ضده كافة الإجراءات القانونية التي ترونها مناسبة ومتابعته جزائيا بالتهمة المنوه عنها أعلاه لردعه، وقبول تأسيسي كطرف مدني للمطالبة بالتعويض."
    ),
    "attachments": ["نسخة من عقد الزواج مسجل بتاريخ {marriage_date}", "بطاقة عائلية محررة في {family_card_date}"],
}

COMPLAINT_ALIMONY = {
    "key": "complaint_alimony",
    "family": "complaint",
    "group": "شكاوى جزائية",
    "title": "شكوى من أجل الامتناع عن تسديد النفقة (تكليف مباشر)",
    "description": "المحكوم له بالنفقة ضد الممتنع عن الدفع لأكثر من شهرين (المادة 331 ق.ع + 337 مكرر ق.إ.ج).",
    "subject": "شكوى من أجل الامتناع عن تسديد النفقة\nمصحوبة بالتكليف المباشر بالحضور",
    "subject_ref": "المادة 331 من قانون العقوبات والمادة 337 مكرر من قانون الإجراءات الجزائية",
    "opening": "يشرفني أن أتقدم أمام سيادتكم المحترمة بهذه الشكوى مفادها ما يلي:",
    "fields": [
        F("divorce_date", "تاريخ حكم الطلاق", "date"),
        F("judgment_date", "تاريخ الحكم القاضي بالنفقة", "date", required=True),
        F("judgment_index", "فهرس رقم", placeholder="00828/17"),
        F("judgment_roll", "رقم الجدول", placeholder="04478/16"),
        F("children_names", "أسماء الأبناء المحضونين", required=True, placeholder="شيماء ومريم"),
        F("children_count", "عدد الأبناء", "number", default="1"),
        F("alimony_amount", "مبلغ النفقة الشهرية لكل طفل (دج)", "money", required=True),
        F("rent_amount", "بدل الإيجار الشهري (دج) إن وُجد", "money"),
        F("period_from", "الامتناع من تاريخ", "date", required=True),
        F("period_to", "إلى غاية", "date", required=True),
        F("months", "عدد الأشهر", "number"),
        F("total_due", "المجموع المستحق (دج)", "money", required=True),
        F("paid_amount", "ما دُفع منه (دج) إن وُجد", "money"),
        F("remaining", "المتبقي بذمته (دج)", "money"),
        F("calc_date", "تاريخ محضر احتساب النفقة", "date"),
        F("bailiff", "اسم المحضر القضائي", placeholder="الأستاذ(ة) ..."),
    ],
    "auto_facts": [
        {"text": "حيث أن الشاكية {P.divorced_of} {D.accused} بموجب الحكم الصادر عن محكمة الحال قسم شؤون الأسرة بتاريخ {divorce_date}.", "when": "divorce_date"},
        {"text": "حيث أنه بموجب الحكم الصادر عن محكمة الحال قسم شؤون الأسرة بتاريخ {judgment_date} {judgment_refs}تم إسناد حضانة {children_names} إلى الشاكية على نفقة والدهم بواقع {alimony_amount} لكل واحد منهم شهريا تسري من تاريخ النطق بالحكم إلى غاية سقوطها شرعا أو قانونا{rent_clause}.", "when": "judgment_date"},
        {"text": "حيث أن {D.accused} توقف عن تسديد النفقة للفترة من {period_from} إلى غاية {period_to} {months_clause}.", "when": "period_from"},
        {"text": "حيث أن الشاكية تقدم محضر احتساب النفقة المحرر في {calc_date} {bailiff_clause}الذي تبين فيه أن المبلغ الواجب دفعه من قبل {D.accused} عن هذه الفترة يقدر بـ {total_due} (وثيقة مرفقة).", "when": "total_due"},
        {"text": "حيث أن {D.accused} مكّن الشاكية من مبلغ {paid_amount} فقط، وبقي مدينا بمبلغ قدره {remaining}.", "when": "paid_amount"},
    ],
    "sentence_bank": [
        S("bad_faith", "حيث أن تعنت {D.accused} في امتناعه عن تسديد النفقة لدليل على سوء نيته وقصده في إلحاق الضرر بالشاكية وبالأبناء المحضونين.", "امتناعه دليل سوء نية", default=True),
    ],
    "legal": [
        {"id": "qualif", "text": "حيث أن هذه الأفعال تعد جنحة قائمة الأركان حسب نص المادة 331 من قانون العقوبات، الشيء الذي يدفع بالشاكية إلى رفع هذه الشكوى مع التأسيس كطرف مدني."},
    ],
    "requests": (
        "وعليه تلتمس الشاكية استدعاء {D.accused} أمام المحكمة قسم الجنح طبقا للمادة 337 مكرر من قانون الإجراءات الجزائية لأجل محاكمته عن الأفعال المنصوص عليها أعلاه والمتمثلة في عدم تسديد النفقة، الفعل المعاقب عليه بموجب المادة 331 من قانون العقوبات، مع تحديد مبلغ الكفالة الواجب إيداعها بكتابة الضبط لدى المحكمة."
    ),
    "attachments": ["حكم شؤون الأسرة صادر في {judgment_date}", "محضر احتساب النفقة محرر في {calc_date}", "عقد ميلاد الشاكية"],
}

COMPLAINT_PROPERTY = {
    "key": "complaint_property",
    "family": "complaint",
    "group": "شكاوى جزائية",
    "title": "شكوى من أجل الاعتداء على الملكية العقارية",
    "description": "التعدي على أرض/الرعي في ملك الغير/تخريب أغراس أو محاصيل (المواد 386 و413 ق.ع).",
    "greeting": "بعد أداء التحية والاحترام،",
    "opening": "يشرفني أن أتقدم أمام سيادتكم المحترمة بهذه الشكوى مفادها ما يلي:",
    "subject": "شكوى من أجل {charges_label}",
    "subject_ref": "{charges_ref}",
    "fields": [
        F("charges", "نوع الاعتداء", "select", required=True, options=[
            ("trespass", "التعدي على الملكية العقارية (المادة 386)"),
            ("grazing", "الرعي في ملك الغير"),
            ("destroy", "تخريب أغراس أو محاصيل (المادة 413)"),
            ("grazing_destroy", "الرعي في ملك الغير وتخريب أغراس"),
            ("trespass_destroy", "التعدي على الملكية وتخريب أغراس"),
        ]),
        F("land_name", "اسم القطعة الأرضية (المكان المسمى)", required=True, placeholder="بومصرور"),
        F("land_place", "موقعها (قرية/بلدية/ولاية)", required=True),
        F("land_area", "مساحتها التقريبية", placeholder="61 آر 46 سنتيار / 6 أيام حرث"),
        F("ownership", "سند الملكية/الحيازة", "select", required=True, options=[
            ("daftar", "دفتر عقاري"), ("hiyaza", "شهادة حيازة"), ("aqd", "عقد رسمي/عرفي"), ("shuhra", "عقد شهرة"), ("tasrih", "تصريح شرفي بالاستغلال"), ("irth", "آلت إليّ عن طريق الإرث"), ("none", "حيازة هادئة منذ أمد بعيد"),
        ]),
        F("ownership_ref", "رقم/تاريخ السند", placeholder="رقم 231 قسم 21 / مؤرخ في ..."),
        F("incident_date", "تاريخ الواقعة", "date", required=True),
        F("acts", "ماذا فعل المشتكى منه بالضبط؟", "textarea", required=True, help="سطر لكل فعل: تجاوز الحدود / حصد المحصول / اقتلع المعالم..."),
        F("damage", "الأضرار (عدد الأشجار/المحصول...)", placeholder="قلع 6 براعم شجرة زيتون"),
        F("report_date", "تاريخ محضر المعاينة", "date"),
        F("bailiff", "المحضر القضائي الذي عاين", placeholder="الأستاذ ..."),
        F("photos", "عدد الصور الشمسية", "number"),
        F("prior_case", "قضية سابقة بين الطرفين (رقم وتاريخ الحكم)", placeholder="624/25 صدر بشأنها حكم في 04/06/2025"),
    ],
    "auto_facts": [
        {"text": "حيث أنني {ownership_clause} قطعة أرضية تسمى \"{land_name}\" {land_area_clause}كائنة بـ{land_place} {ownership_ref_clause}.", "when": "land_name"},
        {"text": "حيث أن هذه القطعة تتواجد بمحاذاة حيازة ومسكن {D.accused}.", "when": "adjacent"},
        {"text": "حيث أنه سبق بين الطرفين نزاع حول القطعة ذاتها، القضية رقم {prior_case}.", "when": "prior_case"},
        {"text": "حيث أنه بتاريخ {incident_date} {D.allowed_self} {D.accused} الدخول إلى القطعة دون وجه حق، وقام بما يلي:", "when": "incident_date"},
    ],
    "sentence_bank": [
        S("report", "حيث أن هذه الوقائع كانت محل معاينة من قبل المحضر القضائي {bailiff} بتاريخ {report_date}، الذي أعد بشأنها محضر معاينة مدعما بـ{photos} صور فوتوغرافية تؤكد ما سبق.", "عاين المحضر القضائي الوقائع وحرر محضرا", default=True),
        S("damage", "حيث أن هذه الأفعال ألحقت بي أضرارا معتبرة تتمثل في {damage}.", "الأضرار اللاحقة بي", default=True),
        S("peaceful", "حيث أنني أحوز هذه القطعة حيازة هادئة وعلنية ومستمرة منذ أمد بعيد دون منازعة من أحد.", "حيازتي هادئة ومستمرة"),
        S("amicable", "حيث أنني سعيت إزاء {D.accused} بالطرق الودية للكف عن أفعاله إلا أنه {D.he_refused}.", "حاولت وديا فرفض", default=True),
        S("repeat", "حيث أن {D.accused} {D.repeats} هذه الأفعال رغم التنبيه مرارا، وهو ما يدل على سوء النية والإصرار على الإضرار بي.", "يكرر الأفعال رغم التنبيه"),
    ],
    "legal": [
        {"id": "qualif", "text": "حيث أن أركان {charges_jar} قائمة بركنيها المادي والمعنوي، وهي أفعال منصوص ومعاقب عليها بموجب {charges_ref}."},
    ],
    "requests": _REQ_COMMON.replace("للمطالبة بالتعويض", "للمطالبة بالتعويضات في حينها، ولتكن عبرة لغيره"),
    "attachments": ["{ownership_doc}", "محضر معاينة محرر في {report_date}", "{photos} صور شمسية"],
}

COMPLAINT_INHERITANCE = {
    "key": "complaint_inheritance",
    "family": "complaint",
    "group": "شكاوى جزائية",
    "title": "شكوى من أجل الاستيلاء على أموال التركة قبل قسمتها",
    "description": "وريث يستولي على التركة ويحجب وثائقها عن بقية الورثة (المادة 363 ق.ع).",
    "greeting": "بعد أداء التحية والاحترام،",
    "opening": "أتشرف بالتقدم أمام سيادتكم المحترمة بهذه الشكوى مفادها ما يلي:",
    "subject": "شكوى من أجل الاستيلاء على التركة وتبديد أموالها قبل قسمتها\nوحجب وثائقها",
    "subject_ref": "المادة 363 من قانون العقوبات",
    "fields": [
        F("deceased", "اسم المورث/المورثين (المرحوم/المرحومين)", required=True, placeholder="المرحومين العاصمي العيد والعاصمي خضرة"),
        F("death_date", "تاريخ الوفاة", "date"),
        F("estate", "محتوى التركة", "textarea", required=True, placeholder="أموال سائلة، حسابات بنكية داخل الوطن وخارجه، عقارات..."),
        F("relation", "صلة الشاكي بالمورث", default="ابن", placeholder="ابن / ابنة / زوجة"),
    ],
    "auto_facts": [
        {"text": "حيث أنني و{D.accused} الورثة الشرعيون لـ{deceased}{death_clause}.", "when": "deceased"},
        {"text": "حيث أن {deceased} ترك تركة معتبرة تشمل {estate}، وهي حق مشاع بين جميع الورثة بحسب الأنصبة الشرعية والقانونية.", "when": "estate"},
    ],
    "sentence_bank": [
        S("seize", "حيث أنه بمجرد حصول الوفاة استغل {D.accused} حيازته لوثائق هوية المتوفى وقام بالاستيلاء وبسط نفوذه المطلق على كافة الأموال والوثائق دون وجه حق، وتصرف في أموال التركة تصرف المالك بغير رضا الشاكي وقبل إجراء أي قسمة شرعية أو قضائية.", "استولى على الأموال والوثائق وتصرف فيها", default=True),
        S("refuse_docs", "حيث أنني طالبت {D.accused} مرارا وتكرارا وديا وبشتى الطرق بتمكيني من كشوف الحسابات البنكية ووثائق التركة للاطلاع على مصيرها، إلا أنه جابهني بالرفض المتعنت والتكتم الشديد وحجب كافة المعلومات والوثائق بهدف إقصائي وهضم حقوقي الإرثية.", "رفض تمكيني من الوثائق والكشوف", default=True),
        S("sold", "حيث أن {D.accused} باع جزءا من أموال التركة دون علم بقية الورثة ولا موافقتهم.", "باع جزءا من التركة دون موافقتنا"),
    ],
    "legal": [
        {"id": "qualif", "text": "حيث أن تصرفات {D.accused} تشكل جريمة كاملة الأركان معاقبا عليها بنص المادة 363 من قانون العقوبات (الاستيلاء بطريق الغش على أموال التركة قبل قسمتها)، نظرا لقيامه باختلاس وحجب أموال مشاعة وسلب حقوقي عمدا وبسوء نية."},
    ],
    "requests": (
        "لهذه الأسباب ألتمس من سيادتكم الموقرة فتح تحقيق في موضوع شكوى الحال ومن ثمة اتخاذ {D.against} كافة الإجراءات القانونية التي ترونها مناسبة و{D.prosecute} جزائيا بالتهم المنوه عنها أعلاه، وقبول تأسيسي كطرف مدني للمطالبة بالتعويض."
    ),
    "attachments": ["شهادة وفاة المورث", "فريضة (عقد الإرث)", "عقد ميلاد الشاكي"],
}

COMPLAINT_GENERIC = {
    "key": "complaint_generic",
    "family": "complaint",
    "group": "شكاوى جزائية",
    "title": "شكوى جزائية (موضوع حر)",
    "description": "لأي تهمة أخرى: النصب والاحتيال، النصب الإلكتروني، التقاط صور، تخريب ملك الغير، السب والشتم...",
    "greeting": "بعد أداء التحية والاحترام،",
    "opening": "يشرفني أن أتقدم أمام سيادتكم المحترمة بهذه الشكوى مفادها ما يلي:",
    "subject": "شكوى من أجل {charge_text}",
    "subject_ref": "{article_text}",
    "fields": [
        F("charge_text", "التهمة (كما تظهر في الموضوع)", required=True, width="full", placeholder="النصب والاحتيال / السب والشتم / تخريب ملك الغير..."),
        F("article_text", "المادة القانونية (اختياري)", placeholder="المادة 372 من قانون العقوبات"),
        F("incident_date", "تاريخ الواقعة", "date"),
    ],
    "auto_facts": [],
    "sentence_bank": [
        S("amicable", "حيث أنني سعيت إزاء {D.accused} بالطرق الودية إلا أنه {D.he_refused}.", "حاولت وديا فرفض"),
        S("damage", "حيث أن هذه الأفعال ألحقت بي أضرارا مادية ومعنوية معتبرة.", "لحقتني أضرار مادية ومعنوية", default=True),
    ],
    "legal": [
        {"id": "qualif", "text": "حيث أن هذه الأفعال تشكل جنحة قائمة الأركان منصوصا ومعاقبا عليها بموجب {article_text}."},
    ],
    "requests": _REQ_COMMON,
    "attachments": [],
}

DOCTYPES = [COMPLAINT_ASSAULT, COMPLAINT_FAMILY_NEGLECT, COMPLAINT_ALIMONY, COMPLAINT_PROPERTY, COMPLAINT_INHERITANCE, COMPLAINT_GENERIC]


# ----------------------------------------------------------------------------
# حسابات سياق إضافية خاصة بهذه العائلة (تُستدعى من المحرك قبل التعبئة)
# ----------------------------------------------------------------------------

_CHARGES = {
    "trespass": ("التعدي على الملكية العقارية", "المادة 386 من قانون العقوبات", "جنحة التعدي على الملكية العقارية"),
    "grazing": ("الرعي في ملك الغير", "قانون العقوبات", "جنحة الرعي في ملك الغير"),
    "destroy": ("تخريب أغراس نمت بفعل الإنسان", "المادة 413 من قانون العقوبات", "جنحة تخريب الأغراس"),
    "grazing_destroy": ("الرعي في ملك الغير وتخريب أغراس نمت بفعل الإنسان", "المادة 413 من قانون العقوبات", "جنحتي الرعي في ملك الغير وتخريب الأغراس"),
    "trespass_destroy": ("التعدي على الملكية العقارية وتخريب أغراس", "المادتين 386 و413 من قانون العقوبات", "جنحتي التعدي على الملكية العقارية وتخريب الأغراس"),
}

_OWNERSHIP = {
    "daftar": ("أملك بموجب دفتر عقاري", "صورة من الدفتر العقاري"),
    "hiyaza": ("أحوز بموجب شهادة حيازة", "صورة من شهادة الحيازة"),
    "aqd": ("أملك بموجب عقد", "صورة من عقد الملكية"),
    "shuhra": ("أملك بموجب عقد شهرة", "صورة من عقد الشهرة"),
    "tasrih": ("أستغل منذ أمد بعيد", "تصريح شرفي بالاستغلال"),
    "irth": ("أملك عن طريق الإرث", "صورة من الفريضة"),
    "none": ("أحوز حيازة هادئة ومستمرة", "شهادة شهود"),
}


def enrich_context(doctype: dict, data: dict, ctx: dict) -> None:
    """يضيف مفاتيح مشتقة تُستعمل في نصوص هذه العائلة."""
    key = doctype["key"]
    if key == "complaint_assault":
        w = ctx.get("weapon", "")
        ctx["weapon_clause"] = f" باستعمال أداة ({w})" if w else ""
        ctx["weapon_use"] = f"باستعمال {w} " if w else ""
        extra = ctx.get("extra_charges", "")
        ctx["extra_charges_clause"] = {"insult": " والسب والشتم", "threat": " والتهديد", "both": " والسب والشتم والتهديد بالتصفية الجسدية"}.get(extra, "")
        place = ctx.get("incident_place", "")
        ctx["incident_place_clause"] = f"متواجدا بـ{place}" if place else "عائدا إلى مسكني"
    elif key == "complaint_family_neglect":
        try:
            n = int(ctx.get("children_count") or 0)
        except ValueError:
            n = 0
        ctx["children_count_nonzero"] = str(n > 0)
        ctx["marriage_number_clause"] = f"تحت رقم {ctx['marriage_number']} " if ctx.get("marriage_number") else ""
    elif key == "complaint_alimony":
        refs = []
        if ctx.get("judgment_index"):
            refs.append(f"فهرس رقم {ctx['judgment_index']}")
        if ctx.get("judgment_roll"):
            refs.append(f"رقم الجدول {ctx['judgment_roll']}")
        ctx["judgment_refs"] = (" ".join(refs) + " ") if refs else ""
        ctx["rent_clause"] = f"، وإلزامه بتوفير سكن ملائم لممارسة الحضانة أو دفع بدل إيجار شهري بواقع {ctx['rent_amount']}" if ctx.get("rent_amount") else ""
        ctx["months_clause"] = f"أي لمدة {ctx['months']} شهرا" if ctx.get("months") else ""
        ctx["bailiff_clause"] = f"من قبل المحضر القضائي {ctx['bailiff']} " if ctx.get("bailiff") else ""
    elif key == "complaint_property":
        label, ref, jar = _CHARGES.get(ctx.get("charges", "trespass"), _CHARGES["trespass"])
        ctx["charges_label"], ctx["charges_ref"], ctx["charges_jar"] = label, ref, jar
        own, doc = _OWNERSHIP.get(ctx.get("ownership", "none"), _OWNERSHIP["none"])
        ctx["ownership_clause"], ctx["ownership_doc"] = own, doc
        ctx["land_area_clause"] = f"ذات مساحة {ctx['land_area']} " if ctx.get("land_area") else ""
        ctx["ownership_ref_clause"] = f"({ctx['ownership_ref']})" if ctx.get("ownership_ref") else ""
        ctx["adjacent"] = data.get("adjacent", "")
    elif key == "complaint_inheritance":
        ctx["death_clause"] = f" المتوفى بتاريخ {ctx['death_date']}" if ctx.get("death_date") else ""


# الأفعال في شكوى الملكية تُدرج كسطور مستقلة بعد الجملة التمهيدية
def post_facts(doctype: dict, data: dict, ctx: dict, facts: list[str]) -> list[str]:
    if doctype["key"] == "complaint_property" and ctx.get("acts"):
        acts = [a.strip() for a in str(ctx["acts"]).splitlines() if a.strip()]
        out = []
        for f in facts:
            out.append(f)
            if f.endswith("وقام بما يلي:"):
                out.extend(f"- {a}" if not a.startswith("-") else a for a in acts)
        return out
    return facts
