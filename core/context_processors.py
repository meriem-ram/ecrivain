from .models import Office


def office(request):
    try:
        return {"office": Office.get()}
    except Exception:  # قبل تنفيذ الترحيلات
        return {"office": None}
