from django.db import models


class Office(models.Model):
    """إعدادات المكتب (سجل واحد)."""

    writer_name = models.CharField("اسم الكاتب العمومي", max_length=120, blank=True)
    city = models.CharField("المدينة (تظهر في «خراطة في ...»)", max_length=80, default="خراطة")
    court = models.CharField("المحكمة الافتراضية", max_length=120, default="محكمة خراطة")
    court_short = models.CharField("اسم المحكمة المختصر (بعد كلمة محكمة)", max_length=80, default="خراطة")
    council = models.CharField("مجلس القضاء", max_length=120, default="مجلس قضاء بجاية")
    wilaya = models.CharField("الولاية", max_length=80, default="بجاية")
    daira = models.CharField("الدائرة", max_length=80, default="خراطة")
    commune = models.CharField("البلدية", max_length=80, default="خراطة")

    class Meta:
        verbose_name = "إعدادات المكتب"
        verbose_name_plural = "إعدادات المكتب"

    def __str__(self):
        return f"إعدادات المكتب ({self.city})"

    @classmethod
    def get(cls):
        obj = cls.objects.first()
        if obj is None:
            obj = cls.objects.create()
        return obj


class Client(models.Model):
    GENDER = [("m", "ذكر"), ("f", "أنثى")]

    last_name = models.CharField("اللقب", max_length=80)
    first_name = models.CharField("الاسم", max_length=80)
    father_name = models.CharField("اسم الأب", max_length=80, blank=True)
    mother_name = models.CharField("اسم الأم ولقبها", max_length=120, blank=True)
    gender = models.CharField("الجنس", max_length=1, choices=GENDER, default="m")
    spouse_name = models.CharField("اسم الزوج/الزوجة (إن وُجد)", max_length=120, blank=True)
    birth_date = models.CharField("تاريخ الميلاد", max_length=20, blank=True, help_text="مثال: 12/03/1980 أو 1955")
    birth_place = models.CharField("مكان الميلاد", max_length=120, blank=True)
    address = models.CharField("العنوان (قرية/حي)", max_length=200, blank=True, help_text="مثال: قرية تاقليعت")
    commune = models.CharField("البلدية", max_length=80, blank=True)
    wilaya = models.CharField("الولاية", max_length=80, blank=True)
    phone = models.CharField("رقم الهاتف", max_length=30, blank=True)
    id_number = models.CharField("رقم بطاقة التعريف", max_length=30, blank=True)
    id_issued = models.CharField("تاريخ ومكان إصدارها", max_length=120, blank=True)
    notes = models.TextField("ملاحظات", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "زبون"
        verbose_name_plural = "الزبائن"
        ordering = ["last_name", "first_name"]

    def __str__(self):
        return self.full_name

    @property
    def full_name(self):
        return f"{self.last_name} {self.first_name}".strip()

    @property
    def full_name_with_father(self):
        if self.father_name:
            word = "ابنة" if self.gender == "f" else "ابن"
            return f"{self.full_name} {word} {self.father_name}"
        return self.full_name

    @property
    def full_address(self):
        parts = []
        if self.address:
            parts.append(self.address)
        if self.commune:
            parts.append(f"بلدية {self.commune}")
        if self.wilaya:
            parts.append(f"ولاية {self.wilaya}")
        return " ".join(parts)


class Case(models.Model):
    CATEGORY = [
        ("penal", "جزائي (شكوى)"),
        ("family", "شؤون الأسرة"),
        ("real_estate", "عقاري"),
        ("civil", "مدني"),
        ("urgent", "استعجالي"),
        ("admin", "طلب إداري"),
        ("other", "أخرى"),
    ]
    STATUS = [("open", "مفتوح"), ("pending", "في انتظار الرد"), ("closed", "مغلق")]

    client = models.ForeignKey(Client, on_delete=models.CASCADE, related_name="cases", verbose_name="الزبون")
    title = models.CharField("عنوان القضية", max_length=200, help_text="مثال: نزاع حول الممر مع الجار")
    category = models.CharField("الفرع", max_length=20, choices=CATEGORY, default="penal")
    status = models.CharField("الحالة", max_length=10, choices=STATUS, default="open")
    court = models.CharField("المحكمة", max_length=120, blank=True)
    case_number = models.CharField("رقم القضية (إن وُجد)", max_length=60, blank=True)
    opponents = models.JSONField("الخصوم", default=list, blank=True)  # [{name, father, gender, address}]
    facts_summary = models.TextField("ملخص الوقائع", blank=True)
    notes = models.TextField("ملاحظات/متابعة", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "قضية"
        verbose_name_plural = "القضايا"
        ordering = ["-updated_at"]

    def __str__(self):
        return f"{self.title} — {self.client}"


class Document(models.Model):
    STATUS = [("draft", "مسودة"), ("final", "نهائية")]

    case = models.ForeignKey(Case, on_delete=models.CASCADE, related_name="documents", verbose_name="القضية")
    doc_type = models.CharField("نوع الوثيقة (المفتاح)", max_length=60)
    title = models.CharField("عنوان الوثيقة", max_length=200)
    data = models.JSONField("بيانات الإدخال", default=dict, blank=True)
    blocks = models.JSONField("الفقرات بعد التعديل", default=list, blank=True)
    status = models.CharField("الحالة", max_length=10, choices=STATUS, default="draft")
    doc_date = models.CharField("تاريخ الوثيقة", max_length=20, blank=True)
    file = models.FileField("ملف Word", upload_to="docs/%Y/%m/", blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name = "وثيقة"
        verbose_name_plural = "الوثائق"
        ordering = ["-updated_at"]

    def __str__(self):
        return self.title
