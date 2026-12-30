@echo off
rem BlackboxMD phase one (lung CT) - sets up on the first run, then starts http://127.0.0.1:8000
setlocal
cd /d "%~dp0"
if exist ".venv\setup_done.txt" goto start
echo [setup] First run: installing Python packages. This needs internet.
python -m venv .venv || goto fail
".venv\Scripts\python" -m pip install --timeout 120 --retries 10 -r requirements.txt --extra-index-url https://download.pytorch.org/whl/cpu || goto fail
echo done> ".venv\setup_done.txt"
:start
echo.
echo BlackboxMD phase one: http://127.0.0.1:8000   (press Ctrl+C to stop)
if not defined BLACKBOXMD_NO_BROWSER start "" cmd /c "timeout /t 15 >nul & start http://127.0.0.1:8000"
".venv\Scripts\python" server.py
goto :eof
:fail
echo.
echo Setup failed. Check that Python 3.11 is installed and that you are online, then start it again.
exit /b 1
