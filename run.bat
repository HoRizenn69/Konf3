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
if "%~1"=="1" goto run_stage
if "%~1"=="2" goto run_stage
if "%~1"=="3" goto run_stage
if "%~1"=="4" goto run_stage
if "%~1"=="5" goto run_stage
if "%~1"=="all" goto run_stage
echo Usage: run.bat [1^|2^|3^|4^|5^|all] args...
exit /b 1
:run_stage
set ST=%~1
shift
set PYTHONUNBUFFERED=1
.venv\Scripts\python.exe -u -m src.cli --stage %ST% %*
exit /b %ERRORLEVEL%