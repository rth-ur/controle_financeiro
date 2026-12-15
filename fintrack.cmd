@echo off
setlocal
cd /d "%~dp0"
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" scripts\apresentacao.py %*
  goto :fim
)
python scripts\apresentacao.py %*
:fim
exit /b %errorlevel%
