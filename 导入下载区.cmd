@echo off
cd /d "%~dp0"
py -3 -X utf8 import-downloads.py %*
if errorlevel 1 (
  pause
  exit /b 1
)
if "%~1"=="" pause
