"""
إعدادات مشروع "الكاتب" — برنامج تحرير العرائض والشكاوى والطلبات.
"""
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parent.parent
# مجلد البيانات (قاعدة البيانات والملفات). يمكن تغييره بالمتغير KATIB_DATA_DIR.
DATA_DIR = Path(os.environ.get("KATIB_DATA_DIR", BASE_DIR / "data"))

SECRET_KEY = os.environ.get("KATIB_SECRET_KEY", "katib-local-dev-key-change-me")
DEBUG = os.environ.get("KATIB_DEBUG", "1") == "1"
ALLOWED_HOSTS = ["127.0.0.1", "localhost"]

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "core",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "katib.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
                "core.context_processors.office",
            ],
        },
    },
]

WSGI_APPLICATION = "katib.wsgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.sqlite3",
        "NAME": DATA_DIR / "katib.sqlite3",
    }
}

AUTH_PASSWORD_VALIDATORS = []

LANGUAGE_CODE = "ar"
TIME_ZONE = "Africa/Algiers"
USE_I18N = True
USE_TZ = True

STATIC_URL = "static/"
STATIC_ROOT = BASE_DIR / "staticfiles"

MEDIA_URL = "media/"
MEDIA_ROOT = DATA_DIR / "media"

DEFAULT_AUTO_FIELD = "django.db.models.BigAutoField"

# ------------------------------------------------------------------
# إعدادات خاصة بالبرنامج
# ------------------------------------------------------------------
# مفتاح الذكاء الاصطناعي (اختياري). إن تُرك فارغًا يُخفى زر "ترتيب الوقائع آليًا".
KATIB_AI_API_KEY = os.environ.get("KATIB_AI_API_KEY", "")
KATIB_AI_MODEL = os.environ.get("KATIB_AI_MODEL", "claude-sonnet-4-5")

# خط الوثائق المولّدة
KATIB_DOCX_FONT = "Traditional Arabic"
KATIB_DOCX_FONT_SIZE = 16  # بالنقاط
