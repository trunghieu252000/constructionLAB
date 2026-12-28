@echo off
rem Run once on each Windows PC (double-click). Creates .venv and installs the libraries.
setlocal
cd /d "%~dp0"
set PYTHONUTF8=1
chcp 65001 >nul

py -3 -c "import sys" >nul 2>&1
if not errorlevel 1 (
  py -3 ".claude\hooks\setup_env.py"
  goto done
)
python -c "import sys" >nul 2>&1
if not errorlevel 1 (
  python ".claude\hooks\setup_env.py"
  goto done
)
echo Python 3 was not found. Install it from https://www.python.org/downloads/windows/ then run this file again.
pause
exit /b 1

:done
if errorlevel 1 (
  echo SETUP FAILED - see the message above.
  pause
  exit /b 1
)
echo SETUP OK. Open this folder in the Code tab of Claude Desktop.
pause
