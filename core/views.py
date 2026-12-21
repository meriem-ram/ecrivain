from __future__ import annotations

import json
from datetime import date

from django.contrib import messages
from django.core.files.base import ContentFile
from django.db.models import Q
from django.http import FileResponse, Http404, JsonResponse
from django.shortcuts import get_object_or_404, redirect, render
from django.utils.text import slugify
from django.views.decorators.http import require_POST

from . import ai_assist, doctypes
from .doctypes.base import blocks_to_dicts, render_blocks
from .docx.builder import build_docx
from .forms import CaseForm, ClientForm, OfficeForm, from_iso
from .models import Case, Client, Document, Office

# ----------------------------------------------------------------------------
# لوحة التحكم والزبائن والقضايا
# ----------------------------------------------------------------------------


def dashboard(request):
    q = request.GET.get("q", "").strip()
    clients = Client.objects.all()
    if q:
        clients = clients.filter(Q(last_name__icontains=q) | Q(first_name__icontains=q) | Q(phone__icontains=q) | Q(father_name__icontains=q))
    recent_docs = Document.objects.select_related("case__client")[:10]
    return render(request, "core/dashboard.html", {"clients": clients[:30], "q": q, "recent_docs": recent_docs, "clients_count": Client.objects.count(), "docs_count": Document.objects.count(), "cases_open": Case.objects.filter(status="open").count()})


def client_list(request):
    q = request.GET.get("q", "").strip()
    clients = Client.objects.all()
    if q:
        clients = clients.filter(Q(last_name__icontains=q) | Q(first_name__icontains=q) | Q(phone__icontains=q))
    return render(request, "core/client_list.html", {"clients": clients, "q": q})


def client_create(request):
    office = Office.get()
    form = ClientForm(request.POST or None, initial={"wilaya": office.wilaya, "commune": office.commune})
    if request.method == "POST" and form.is_valid():
        client = form.save()
        messages.success(request, "تم حفظ الزبون.")
        nxt = request.GET.get("next")
        if nxt == "case":
            return redirect("core:case_create", client_id=client.id)
        return redirect("core:client_detail", pk=client.id)
    return render(request, "core/client_form.html", {"form": form, "title": "زبون جديد"})


def client_edit(request, pk):
    client = get_object_or_404(Client, pk=pk)
    form = ClientForm(request.POST or None, instance=client)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "تم تحديث بيانات الزبون.")
        return redirect("core:client_detail", pk=client.id)
    return render(request, "core/client_form.html", {"form": form, "title": f"تعديل: {client.full_name}", "client": client})


@require_POST
def client_delete(request, pk):
    client = get_object_or_404(Client, pk=pk)
    name = client.full_name
    client.delete()  # تُحذف معه قضاياه ووثائقه
    messages.info(request, f"حُذف الزبون {name}.")
    return redirect("core:client_list")


def client_detail(request, pk):
    client = get_object_or_404(Client, pk=pk)
    cases = client.cases.prefetch_related("documents")
    return render(request, "core/client_detail.html", {"client": client, "cases": cases})


def case_create(request, client_id):
    client = get_object_or_404(Client, pk=client_id)
    office = Office.get()
    form = CaseForm(request.POST or None, initial={"court": office.court})
    if request.method == "POST" and form.is_valid():
        case = form.save(commit=False)
        case.client = client
        case.opponents = _parse_opponents(request.POST)
        case.save()
        messages.success(request, "تم إنشاء القضية. اختر الآن نوع الوثيقة.")
        return redirect("core:doc_choose", case_id=case.id)
    return render(request, "core/case_form.html", {"form": form, "client": client, "title": "قضية جديدة", "opponents": []})


def case_edit(request, pk):
    case = get_object_or_404(Case, pk=pk)
    form = CaseForm(request.POST or None, instance=case)
    if request.method == "POST" and form.is_valid():
        case = form.save(commit=False)
        case.opponents = _parse_opponents(request.POST)
        case.save()
        messages.success(request, "تم تحديث القضية.")
        return redirect("core:case_detail", pk=case.id)
    return render(request, "core/case_form.html", {"form": form, "client": case.client, "title": f"تعديل القضية: {case.title}", "case": case, "opponents": case.opponents})


def case_detail(request, pk):
    case = get_object_or_404(Case.objects.select_related("client"), pk=pk)
    return render(request, "core/case_detail.html", {"case": case, "documents": case.documents.all()})


def _parse_opponents(post):
    names = post.getlist("op_name")
    out = []
    for i, name in enumerate(names):
        if not name.strip():
            continue
        out.append({
            "name": name.strip(),
            "father": _get(post, "op_father", i),
            "spouse": _get(post, "op_spouse", i),
            "gender": _get(post, "op_gender", i) or "m",
            "address": _get(post, "op_address", i),
            "entity": _get(post, "op_type", i) == "entity",
            "representative": _get(post, "op_representative", i),
        })
    return out


def _get(post, key, i, default=""):
    vals = post.getlist(key)
    return vals[i].strip() if i < len(vals) else default


# ----------------------------------------------------------------------------
# الوثائق
# ----------------------------------------------------------------------------


def doc_choose(request, case_id):
    case = get_object_or_404(Case, pk=case_id)
    return render(request, "core/doc_choose.html", {"case": case, "groups": doctypes.grouped(), "family_labels": doctypes.FAMILY_LABELS})


def _client_as_party(client: Client) -> dict:
    return {
        "name": client.full_name, "father": client.father_name, "mother": client.mother_name, "spouse": client.spouse_name,
        "gender": client.gender, "address": client.full_address, "phone": client.phone,
        "birth_date": client.birth_date, "birth_place": client.birth_place, "id_number": client.id_number, "id_issued": client.id_issued,
    }


def _default_data(case: Case, dt: dict, office: Office) -> dict:
    data = {
        "doc_date": date.today().strftime("%d/%m/%Y"),
        "city": office.city,
        "court_short": (case.court or office.court).replace("محكمة", "").strip() or office.court_short,
        "section": dt.get("section", ""),
        "plaintiffs": [_client_as_party(case.client)],
        "defendants": [dict(o) for o in case.opponents if not o.get("entity")] + [dict(o) for o in case.opponents if o.get("entity")],
        "third_parties": [],
        "with_prosecutor": bool(dt.get("with_prosecutor")),
        "against_prosecutor": False,
        "with_receipt": dt["family"] == "petition",
        "bank_selected": [s["id"] for s in dt.get("sentence_bank", []) if s.get("default")],
        "legal_selected": [s["id"] for s in dt.get("legal", []) if s.get("default", True)],
        "facts_free": case.facts_summary if not any(dt.get("auto_facts", [])) else "",
    }
    for f in dt.get("fields", []):
        data[f["name"]] = f.get("default", "") if f["type"] != "checkbox" else bool(f.get("default"))
    return data


def _parse_parties(post, prefix: str) -> list[dict]:
    names = post.getlist(f"{prefix}_name")
    out = []
    for i, name in enumerate(names):
        if not name.strip():
            continue
        out.append({
            "name": name.strip(),
            "father": _get(post, f"{prefix}_father", i),
            "mother": _get(post, f"{prefix}_mother", i),
            "spouse": _get(post, f"{prefix}_spouse", i),
            "gender": _get(post, f"{prefix}_gender", i) or "m",
            "address": _get(post, f"{prefix}_address", i),
            "phone": _get(post, f"{prefix}_phone", i),
            "birth_date": from_iso(_get(post, f"{prefix}_birth_date", i)),
            "birth_place": _get(post, f"{prefix}_birth_place", i),
            "id_number": _get(post, f"{prefix}_id_number", i),
            "id_issued": _get(post, f"{prefix}_id_issued", i),
            "entity": _get(post, f"{prefix}_type", i) == "entity",
            "representative": _get(post, f"{prefix}_representative", i),
        })
    return out


def _parse_doc_form(post, dt: dict) -> dict:
    data = {
        "doc_date": post.get("doc_date", "").strip(),
        "city": post.get("city", "").strip(),
        "court_short": post.get("court_short", "").strip(),
        "section": post.get("section", "").strip(),
        "plaintiffs": _parse_parties(post, "pl"),
        "defendants": _parse_parties(post, "df"),
        "third_parties": _parse_parties(post, "tp"),
        "with_prosecutor": post.get("with_prosecutor") == "on",
        "against_prosecutor": post.get("against_prosecutor") == "on",
        "with_receipt": post.get("with_receipt") == "on",
        "bank_selected": post.getlist("bank_selected"),
        "legal_selected": post.getlist("legal_selected"),
        "facts_free": post.get("facts_free", ""),
        "adjacent": post.get("adjacent") == "on",
    }
    for f in dt.get("fields", []):
        if f["type"] == "checkbox":
            data[f["name"]] = post.get(f["name"]) == "on"
        else:
            data[f["name"]] = post.get(f["name"], "").strip()
    return data


def _doc_form_context(case, dt, data, doc=None):
    office = Office.get()
    return {
        "case": case, "dt": dt, "data": data, "doc": doc, "office": office,
        "family_label": doctypes.FAMILY_LABELS[dt["family"]],
        "is_petition": dt["family"] == "petition",
        "is_complaint": dt["family"] == "complaint",
        "is_order": dt["family"] == "order",
        "is_request": dt["family"] == "request",
        "is_declaration": dt["family"] == "declaration",
        "needs_defendants": dt["family"] in ("complaint", "petition", "order"),
        "sections": ["القسم المدني", "القسم العقاري", "قسم شؤون الأسرة", "القسم الاستعجالي", "القسم العقاري - الفرع الاستعجالي", "القسم التجاري", "القسم الاجتماعي"],
        "ai_enabled": ai_assist.enabled(),
        "data_json": json.dumps(data, ensure_ascii=False),
    }


def doc_create(request, case_id, doc_key):
    case = get_object_or_404(Case, pk=case_id)
    try:
        dt = doctypes.get(doc_key)
    except KeyError:
        raise Http404
    office = Office.get()
    if request.method == "POST":
        data = _parse_doc_form(request.POST, dt)
        doc = Document.objects.create(case=case, doc_type=doc_key, title=dt["title"], data=data, doc_date=data["doc_date"])
        return redirect("core:doc_preview", pk=doc.id)
    data = _default_data(case, dt, office)
    return render(request, "core/doc_form.html", _doc_form_context(case, dt, data))


def doc_edit(request, pk):
    doc = get_object_or_404(Document.objects.select_related("case__client"), pk=pk)
    dt = doctypes.get(doc.doc_type)
    if request.method == "POST":
        doc.data = _parse_doc_form(request.POST, dt)
        doc.doc_date = doc.data["doc_date"]
        doc.blocks = []  # تغيّرت البيانات → تُعاد صياغة الفقرات
        doc.status = "draft"
        doc.save()
        return redirect("core:doc_preview", pk=doc.id)
    return render(request, "core/doc_form.html", _doc_form_context(doc.case, dt, doc.data, doc))


def doc_preview(request, pk):
    doc = get_object_or_404(Document.objects.select_related("case__client"), pk=pk)
    dt = doctypes.get(doc.doc_type)
    office = Office.get()
    if request.method == "POST":
        try:
            blocks = json.loads(request.POST.get("blocks_json", "[]"))
        except json.JSONDecodeError:
            messages.error(request, "تعذر قراءة الفقرات المعدلة.")
            return redirect("core:doc_preview", pk=doc.id)
        doc.blocks = blocks
        docx_bytes = build_docx(blocks)
        fname = f"{slugify(doc.doc_type)}-{doc.case.client.last_name}-{doc.id}.docx"
        doc.file.save(fname, ContentFile(docx_bytes), save=False)
        doc.status = "final"
        doc.save()
        messages.success(request, "تم توليد ملف Word.")
        return redirect("core:doc_done", pk=doc.id)
    if doc.blocks:
        blocks = doc.blocks
        from_saved = True
    else:
        blocks = blocks_to_dicts(render_blocks(dt, dict(doc.data), office))
        from_saved = False
    return render(request, "core/doc_preview.html", {"doc": doc, "dt": dt, "blocks": blocks, "blocks_json": json.dumps(blocks, ensure_ascii=False), "from_saved": from_saved})


@require_POST
def doc_regenerate(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    doc.blocks = []
    doc.save()
    messages.info(request, "أُعيدت صياغة الفقرات من البيانات.")
    return redirect("core:doc_preview", pk=doc.id)


def doc_done(request, pk):
    doc = get_object_or_404(Document.objects.select_related("case__client"), pk=pk)
    return render(request, "core/doc_done.html", {"doc": doc})


def doc_download(request, pk):
    doc = get_object_or_404(Document.objects.select_related("case__client"), pk=pk)
    if not doc.file:
        raise Http404
    dt = doctypes.get(doc.doc_type)
    nice = f"{dt['title']} - {doc.case.client.full_name}.docx".replace("/", "-")
    return FileResponse(doc.file.open("rb"), as_attachment=True, filename=nice)


@require_POST
def doc_delete(request, pk):
    doc = get_object_or_404(Document, pk=pk)
    case_id = doc.case_id
    doc.delete()
    messages.info(request, "حُذفت الوثيقة.")
    return redirect("core:case_detail", pk=case_id)


def doc_duplicate(request, pk):
    """نسخة جديدة من وثيقة سابقة (للردود المتتابعة في القضية نفسها)."""
    doc = get_object_or_404(Document, pk=pk)
    new = Document.objects.create(case=doc.case, doc_type=doc.doc_type, title=doc.title, data=dict(doc.data), doc_date=date.today().strftime("%d/%m/%Y"))
    new.data["doc_date"] = new.doc_date
    new.save()
    messages.info(request, "أُنشئت نسخة جديدة؛ عدّل ما يلزم.")
    return redirect("core:doc_edit", pk=new.id)


# ----------------------------------------------------------------------------
# إعدادات ومساعد الذكاء الاصطناعي
# ----------------------------------------------------------------------------


def settings_view(request):
    office = Office.get()
    form = OfficeForm(request.POST or None, instance=office)
    if request.method == "POST" and form.is_valid():
        form.save()
        messages.success(request, "تم حفظ الإعدادات.")
        return redirect("core:settings")
    return render(request, "core/settings.html", {"form": form, "ai_enabled": ai_assist.enabled()})


@require_POST
def ai_suggest(request):
    if not ai_assist.enabled():
        return JsonResponse({"error": "الذكاء الاصطناعي غير مفعّل."}, status=400)
    narrative = request.POST.get("narrative", "")
    doc_key = request.POST.get("doc_key", "")
    try:
        dt = doctypes.get(doc_key)
        facts = ai_assist.suggest_facts(narrative, dt["title"], first_person=dt["family"] in ("complaint", "request", "declaration"))
        return JsonResponse({"facts": facts})
    except Exception as e:  # noqa: BLE001
        return JsonResponse({"error": str(e)}, status=500)
