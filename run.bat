@echo off
chcp 65001 >nul
cd /d "%~dp0"
title الكاتب - برنامج تحرير العرائض
where python >nul 2>nul
if errorlevel 1 (
  echo لم يتم العثور على Python. ثبّت Python 3.11 أو أحدث من python.org مع تفعيل خيار "Add Python to PATH" ثم أعد المحاولة.
  pause
  exit /b 1
)
if not exist venv (
  echo إعداد البرنامج لأول مرة... قد يستغرق دقيقة.
  python -m venv venv
)
call venv\Scripts\activate.bat
pip install -q -r requirements.txt
if not exist data mkdir data
python manage.py migrate --noinput -v 0
echo.
echo البرنامج يعمل الآن. سيُفتح المتصفح تلقائيا على العنوان http://127.0.0.1:8000
echo لإيقاف البرنامج أغلق هذه النافذة.
echo.
start "" http://127.0.0.1:8000/
python manage.py runserver 127.0.0.1:8000 --noreload
pause
