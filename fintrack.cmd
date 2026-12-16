@echo off
setlocal
cd /d "%~dp0"
if defined FINTRACK_PYTHON goto custom
if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" -c "import sys; assert (3,12) <= sys.version_info[:2] < (3,14)" >nul 2>nul
  if not errorlevel 1 goto local
)
py -3.13 -c "import sys; assert sys.version_info[:2] == (3,13)" >nul 2>nul
if not errorlevel 1 goto py313
py -3.12 -c "import sys; assert sys.version_info[:2] == (3,12)" >nul 2>nul
if not errorlevel 1 goto py312
python -c "import sys; assert (3,12) <= sys.version_info[:2] < (3,14)" >nul 2>nul
if not errorlevel 1 goto global
echo Python 3.12 ou 3.13 nao encontrado. Instale-o ou defina FINTRACK_PYTHON com o caminho completo de python.exe.
exit /b 1
:custom
"%FINTRACK_PYTHON%" -c "import sys; assert (3,12) <= sys.version_info[:2] < (3,14)" >nul 2>nul
if errorlevel 1 (
  echo FINTRACK_PYTHON precisa apontar para Python 3.12 ou 3.13 valido.
  exit /b 1
)
"%FINTRACK_PYTHON%" scripts\apresentacao.py %*
exit /b %errorlevel%
:local
".venv\Scripts\python.exe" scripts\apresentacao.py %*
exit /b %errorlevel%
:py313
py -3.13 scripts\apresentacao.py %*
exit /b %errorlevel%
:py312
py -3.12 scripts\apresentacao.py %*
exit /b %errorlevel%
:global
python scripts\apresentacao.py %*
exit /b %errorlevel%
