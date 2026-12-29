@echo off
title Intcom Voice Bot
cd /d "%~dp0"

set "PY=py -3"
py -3 --version >nul 2>&1
if not errorlevel 1 goto havepython
set "PY=python"
python --version >nul 2>&1
if not errorlevel 1 goto havepython
echo Python is not installed. Get it from https://www.python.org/downloads/
echo and tick "Add python.exe to PATH" during setup. Then run this file again.
goto failed

:havepython
if exist ".venv\Scripts\python.exe" goto install
echo Setting up, first time only ...
%PY% -m venv .venv
if errorlevel 1 goto failed

:install
echo Checking required packages. The first time takes a few minutes ...
".venv\Scripts\python.exe" -m pip install -q -r requirements.txt
if errorlevel 1 goto failed

echo.
echo Starting. Your browser will open by itself. Keep this window open.
start "" /min cmd /c "timeout /t 10 >nul & start http://localhost:8530"
".venv\Scripts\python.exe" -m streamlit run app.py --server.port 8530 --server.headless true --server.address localhost --browser.gatherUsageStats false

:failed
echo.
echo The bot stopped. If there is an error above, copy it into the chat, without your key.
pause
