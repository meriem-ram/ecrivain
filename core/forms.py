from django import forms

from .models import Case, Client, Office


class ClientForm(forms.ModelForm):
    class Meta:
        model = Client
        fields = ["last_name", "first_name", "father_name", "mother_name", "gender", "spouse_name", "birth_date", "birth_place", "address", "commune", "wilaya", "phone", "id_number", "id_issued", "notes"]
        widgets = {"notes": forms.Textarea(attrs={"rows": 3})}


class CaseForm(forms.ModelForm):
    class Meta:
        model = Case
        fields = ["title", "category", "status", "court", "case_number", "facts_summary", "notes"]
        widgets = {"facts_summary": forms.Textarea(attrs={"rows": 5}), "notes": forms.Textarea(attrs={"rows": 3})}


class OfficeForm(forms.ModelForm):
    class Meta:
        model = Office
        fields = ["writer_name", "city", "court_short", "council", "wilaya", "daira", "commune"]
