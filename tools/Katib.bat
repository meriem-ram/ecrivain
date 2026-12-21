@echo off
chcp 65001 >nul
cd /d "%~dp0"
title الكاتب - برنامج تحرير العرائض
set "PY=%~dp0python\python.exe"
set PYTHONUTF8=1
set PYTHONDONTWRITEBYTECODE=1
if not exist "%PY%" (
  echo ملف python\python.exe غير موجود. أعد نسخ مجلد البرنامج كاملا.
  pause
  exit /b 1
)
set "KATIB_DATA_DIR=%~dp0data"
if not exist "data" mkdir "data"
"%PY%" app\manage.py migrate --noinput -v 0
if errorlevel 1 (
  echo حدث خطأ أثناء تجهيز قاعدة البيانات.
  pause
  exit /b 1
)
echo.
echo البرنامج يعمل الآن. سيُفتح المتصفح تلقائيا على العنوان http://127.0.0.1:8000
echo لإيقاف البرنامج أغلق هذه النافذة.
echo.
start "" http://127.0.0.1:8000/
"%PY%" app\manage.py runserver 127.0.0.1:8000 --noreload
pause
