from django.urls import path

from . import views

app_name = "core"

urlpatterns = [
    path("", views.dashboard, name="dashboard"),
    path("clients/", views.client_list, name="client_list"),
    path("clients/new/", views.client_create, name="client_create"),
    path("clients/<int:pk>/", views.client_detail, name="client_detail"),
    path("clients/<int:pk>/edit/", views.client_edit, name="client_edit"),
    path("clients/<int:pk>/delete/", views.client_delete, name="client_delete"),
    path("clients/<int:client_id>/cases/new/", views.case_create, name="case_create"),
    path("cases/<int:pk>/", views.case_detail, name="case_detail"),
    path("cases/<int:pk>/edit/", views.case_edit, name="case_edit"),
    path("cases/<int:case_id>/documents/new/", views.doc_choose, name="doc_choose"),
    path("cases/<int:case_id>/documents/new/<str:doc_key>/", views.doc_create, name="doc_create"),
    path("documents/<int:pk>/edit/", views.doc_edit, name="doc_edit"),
    path("documents/<int:pk>/preview/", views.doc_preview, name="doc_preview"),
    path("documents/<int:pk>/regenerate/", views.doc_regenerate, name="doc_regenerate"),
    path("documents/<int:pk>/done/", views.doc_done, name="doc_done"),
    path("documents/<int:pk>/download/", views.doc_download, name="doc_download"),
    path("documents/<int:pk>/delete/", views.doc_delete, name="doc_delete"),
    path("documents/<int:pk>/duplicate/", views.doc_duplicate, name="doc_duplicate"),
    path("settings/", views.settings_view, name="settings"),
    path("ai/suggest/", views.ai_suggest, name="ai_suggest"),
]
