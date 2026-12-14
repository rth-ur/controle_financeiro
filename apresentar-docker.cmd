@echo off
setlocal
cd /d "%~dp0"
call fintrack.cmd testes
exit /b %errorlevel%
