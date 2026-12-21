@echo off
chcp 65001 >nul
cd /d "%~dp0"
title الكاتب - برنامج تحرير العرائض

rem ---- اختيار نسخة Python المناسبة للجهاز (64 بت أو 32 بت) ----
set "PY=%~dp0python32\python.exe"
if /i "%PROCESSOR_ARCHITECTURE%"=="AMD64" set "PY=%~dp0python\python.exe"
if /i "%PROCESSOR_ARCHITEW6432%"=="AMD64" set "PY=%~dp0python\python.exe"
set PYTHONUTF8=1
set PYTHONDONTWRITEBYTECODE=1
if not exist "%PY%" (
  echo ملف Python غير موجود. أعد نسخ مجلد البرنامج كاملا.
  echo Python not found. Copy the whole program folder again.
  pause
  exit /b 1
)

rem ---- Python يحتاج مكتبة Universal C Runtime (موجودة في Windows 7 المحدث) ----
if not exist "%SystemRoot%\System32\ucrtbase.dll" (
  echo ينقص Windows مكتبة ضرورية. ثبّت "Microsoft Visual C++ Redistributable 2015-2019" ثم أعد المحاولة.
  echo Missing Universal C Runtime: install "Microsoft Visual C++ 2015-2019 Redistributable" ^(or update KB2999226^), then retry.
  pause
  exit /b 1
)

set "KATIB_DATA_DIR=%~dp0data"
if not exist "data" mkdir "data"
"%PY%" app\manage.py migrate --noinput -v 0
if errorlevel 1 (
  echo حدث خطأ أثناء تجهيز قاعدة البيانات.
  echo Database setup failed.
  pause
  exit /b 1
)

rem ---- فتح البرنامج في Chrome أو Firefox إن وُجدا (Internet Explorer لا يعرض البرنامج بشكل صحيح) ----
set "URL=http://127.0.0.1:8000/"
set "BROWSER="
for %%B in (
  "%ProgramFiles%\Google\Chrome\Application\chrome.exe"
  "%ProgramFiles(x86)%\Google\Chrome\Application\chrome.exe"
  "%LocalAppData%\Google\Chrome\Application\chrome.exe"
  "%ProgramFiles%\Mozilla Firefox\firefox.exe"
  "%ProgramFiles(x86)%\Mozilla Firefox\firefox.exe"
) do if not defined BROWSER if exist %%B set "BROWSER=%%~B"

echo.
echo البرنامج يعمل الآن. سيُفتح المتصفح تلقائيا على العنوان %URL%
echo لإيقاف البرنامج أغلق هذه النافذة.
echo.
if defined BROWSER (start "" "%BROWSER%" "%URL%") else (start "" "%URL%")
"%PY%" app\manage.py runserver 127.0.0.1:8000 --noreload
pause
