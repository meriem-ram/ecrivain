"""
مساعد اختياري بالذكاء الاصطناعي: يحوّل سرد الزبون المبعثر إلى فقرات «حيث أن» مرتبة.
لا يعمل إلا إذا ضُبط المفتاح KATIB_AI_API_KEY في الإعدادات أو متغيرات البيئة.
"""

from __future__ import annotations

import json
import re

from django.conf import settings


def enabled() -> bool:
    return bool(getattr(settings, "KATIB_AI_API_KEY", ""))


_PROMPT = """أنت كاتب عمومي جزائري محترف تحرر العرائض والشكاوى باللغة العربية الفصحى القانونية.
سيُعطى لك سرد شفوي مبعثر من زبون عن مشكلته، ونوع الوثيقة المطلوبة.
مهمتك: إعادة ترتيب الوقائع زمنيا ومنطقيا وصياغتها في فقرات قصيرة، كل فقرة تبدأ بـ«حيث أن» أو «حيث أنه»،
بأسلوب العرائض الجزائرية (الطرف الطالب بصيغة {voice})، دون إضافة وقائع لم يذكرها الزبون، ودون ذكر مواد قانونية.
أعد النتيجة بصيغة JSON فقط: {{"facts": ["...", "..."]}}

نوع الوثيقة: {doctype}
سرد الزبون:
{narrative}
"""


def suggest_facts(narrative: str, doctype_title: str, first_person: bool) -> list[str]:
    """يُرجع قائمة فقرات؛ يرفع استثناء عند الفشل."""
    if not enabled():
        raise RuntimeError("الذكاء الاصطناعي غير مفعّل (لا يوجد مفتاح).")
    prompt = _PROMPT.format(voice="المتكلم (أنا/أنني)" if first_person else "الغائب (المدعي/المدعية)", doctype=doctype_title, narrative=narrative.strip())
    text = _call_anthropic(prompt)
    m = re.search(r"\{.*\}", text, re.S)
    if not m:
        raise RuntimeError("لم يُفهم رد النموذج.")
    facts = json.loads(m.group(0)).get("facts", [])
    return [f.strip() for f in facts if f and f.strip()]


def _call_anthropic(prompt: str) -> str:
    try:
        import anthropic  # type: ignore
    except ImportError as e:  # pragma: no cover
        raise RuntimeError("ثبّت الحزمة anthropic أولا: pip install anthropic") from e
    client = anthropic.Anthropic(api_key=settings.KATIB_AI_API_KEY)
    msg = client.messages.create(model=settings.KATIB_AI_MODEL, max_tokens=2000, messages=[{"role": "user", "content": prompt}])
    return "".join(getattr(b, "text", "") for b in msg.content)
