@echo off
setlocal
cd /d "%~dp0"
if not exist .venv\Scripts\python.exe (
  py -3 -m venv .venv 2>nul || python -m venv .venv
  .venv\Scripts\pip install -r requirements.txt -q
)
if "%~1"=="" (
  .venv\Scripts\python.exe -m pytest tests -q
  exit /b %ERRORLEVEL%
)
if "%~1"=="1" (
  shift
  .venv\Scripts\python.exe -m src.main --stage 1 %*
  exit /b %ERRORLEVEL%
)
if "%~1"=="2" (
  shift
  .venv\Scripts\python.exe -m src.main --stage 2 %*
  exit /b %ERRORLEVEL%
)
if "%~1"=="all" (
  shift
  .venv\Scripts\python.exe -m src.main --stage all %*
  exit /b %ERRORLEVEL%
)
.venv\Scripts\python.exe -m src.main %*