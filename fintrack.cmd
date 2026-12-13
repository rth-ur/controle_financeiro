@echo off
setlocal
cd /d "%~dp0"
python scripts\apresentacao.py %*
exit /b %errorlevel%
