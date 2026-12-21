"""سجل أنواع الوثائق."""

from __future__ import annotations

from . import complaints, others, petitions

_MODULES = [complaints, petitions, others]

REGISTRY: dict[str, dict] = {}
for _m in _MODULES:
    for _d in _m.DOCTYPES:
        _d["_enrich"] = getattr(_m, "enrich_context", None)
        _d["_post_facts"] = getattr(_m, "post_facts", None)
        REGISTRY[_d["key"]] = _d

FAMILY_LABELS = {
    "complaint": "شكوى جزائية",
    "petition": "عريضة افتتاح دعوى",
    "order": "أمر على ذيل عريضة",
    "request": "طلب إداري",
    "declaration": "تصريح",
}

FAMILY_CATEGORY = {  # الفرع الافتراضي للقضية حسب العائلة
    "complaint": "penal",
    "petition": "civil",
    "order": "civil",
    "request": "admin",
    "declaration": "other",
}


def get(key: str) -> dict:
    return REGISTRY[key]


def grouped() -> list[tuple[str, list[dict]]]:
    """الأنواع مجمّعة حسب المجموعة بترتيب الظهور."""
    order: list[str] = []
    groups: dict[str, list[dict]] = {}
    for d in REGISTRY.values():
        g = d["group"]
        if g not in groups:
            groups[g] = []
            order.append(g)
        groups[g].append(d)
    return [(g, groups[g]) for g in order]
