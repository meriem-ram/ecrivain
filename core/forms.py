import re

from django import forms

from .models import Case, Client, Office

# رقم الهاتف: أرقام فقط، ويبدأ بـ 05 أو 06 أو 07
PHONE_RE = re.compile(r"^0[567]\d*$")
PHONE_PATTERN = r"0[567][0-9]*"
PHONE_ERROR = "رقم الهاتف يجب أن يبدأ بـ 05 أو 06 أو 07 ويحتوي على أرقام فقط"

# الأسماء: حروف عربية أو لاتينية ومسافات فقط
NAME_CHARS = "A-Za-z\u0621-\u063A\u0641-\u064A\u064B-\u0652\u0670-\u06D3"
NAME_RE = re.compile(rf"^[{NAME_CHARS}\s]+$")
NAME_PATTERN = rf"[{NAME_CHARS}\s]+"
NAME_ERROR = "يُسمح بالحروف العربية والإنجليزية فقط"
NAME_FIELDS = ("last_name", "first_name", "father_name", "mother_name")


def to_iso(value: str) -> str:
    """12/03/1980 -> 1980-03-12 (لحقل التاريخ في المتصفح)."""
    m = re.match(r"^\s*(\d{1,2})/(\d{1,2})/(\d{4})\s*$", value or "")
    return f"{m[3]}-{int(m[2]):02d}-{int(m[1]):02d}" if m else ""


def from_iso(value: str) -> str:
    """1980-03-12 -> 12/03/1980 (الصيغة المحفوظة)."""
    m = re.match(r"^\s*(\d{4})-(\d{2})-(\d{2})\s*$", value or "")
    return f"{m[3]}/{m[2]}/{m[1]}" if m else (value or "").strip()


class BirthDateInput(forms.DateInput):
    """منتقي تاريخ في المتصفح مع الحفاظ على الصيغة المحفوظة يوم/شهر/سنة."""
    input_type = "date"

    def format_value(self, value):
        return to_iso(value) or None

    def value_from_datadict(self, data, files, name):
        return from_iso(data.get(name, ""))


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ["last_name", "first_name", "father_name", "mother_name", "gender", "spouse_name", "birth_date", "birth_place", "address", "commune", "wilaya", "phone", "id_number", "id_issued", "notes"]
        widgets = {
            "notes": forms.Textarea(attrs={"rows": 3}),
            "birth_date": BirthDateInput(),
            "phone": forms.TextInput(attrs={"pattern": PHONE_PATTERN, "title": PHONE_ERROR, "inputmode": "numeric", "data-filter": "digits", "placeholder": "05 / 06 / 07 ..."}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields["birth_date"].help_text = ""
        for name in NAME_FIELDS:
            self.fields[name].widget.attrs.update({"pattern": NAME_PATTERN, "title": NAME_ERROR, "data-filter": "letters"})

    def _clean_name(self, name):
        value = self.cleaned_data.get(name, "").strip()
        if value and not NAME_RE.match(value):
            raise forms.ValidationError(NAME_ERROR)
        return value

    def clean_last_name(self):
        return self._clean_name("last_name")

    def clean_first_name(self):
        return self._clean_name("first_name")

    def clean_father_name(self):
        return self._clean_name("father_name")

    def clean_mother_name(self):
        return self._clean_name("mother_name")

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "").strip()
        if phone and not PHONE_RE.match(phone):
            raise forms.ValidationError(PHONE_ERROR)
        return phone


class CaseForm(forms.ModelForm):
    class Meta:
        model = Case
        fields = ["title", "category", "status", "court", "case_number", "facts_summary", "notes"]
        widgets = {"facts_summary": forms.Textarea(attrs={"rows": 5}), "notes": forms.Textarea(attrs={"rows": 3})}


class OfficeForm(forms.ModelForm):
    class Meta:
        model = Office
        fields = ["writer_name", "city", "court_short", "council", "wilaya", "daira", "commune"]
