from django.contrib import admin

from .models import Case, Client, Document, Office


@admin.register(Office)
class OfficeAdmin(admin.ModelAdmin):
    list_display = ("city", "court", "council", "wilaya")


@admin.register(Client)
class ClientAdmin(admin.ModelAdmin):
    list_display = ("last_name", "first_name", "father_name", "commune", "phone", "created_at")
    search_fields = ("last_name", "first_name", "father_name", "phone")


@admin.register(Case)
class CaseAdmin(admin.ModelAdmin):
    list_display = ("title", "client", "category", "status", "updated_at")
    list_filter = ("category", "status")
    search_fields = ("title", "client__last_name")


@admin.register(Document)
class DocumentAdmin(admin.ModelAdmin):
    list_display = ("title", "case", "doc_type", "status", "doc_date", "updated_at")
    list_filter = ("status", "doc_type")
