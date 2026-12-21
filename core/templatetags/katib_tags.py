from django import template

from core.forms import to_iso

register = template.Library()


@register.filter
def iso_date(value):
    """12/03/1980 -> 1980-03-12 لحقل <input type=date>."""
    return to_iso(str(value or ""))


@register.filter
def get_item(d, key):
    if d is None:
        return ""
    try:
        return d.get(key, "")
    except AttributeError:
        return ""


@register.filter
def contains(seq, item):
    try:
        return item in (seq or [])
    except TypeError:
        return False


@register.filter
def nl(text):
    """عدد الأسطر التقريبي لمربع نص."""
    return max(2, str(text or "").count("\n") + 2)


@register.filter
def strip_vars(text):
    """يحوّل {المفاتيح} إلى «...» لعرض القوالب للمستخدم."""
    import re as _re
    t = _re.sub(r"\{[A-Za-z_.0-9]+\}", "…", str(text or ""))
    return _re.sub(r"\s{2,}", " ", t).strip()
