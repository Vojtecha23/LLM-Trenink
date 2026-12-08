@echo off
setlocal
title MiniGPT - psani s modelem
cd /d "%~dp0"
set "VENV=%~dp0.venv"
set "PYTHONDONTWRITEBYTECODE=1"

if not exist "%VENV%\hotovo.txt" goto :chyba
if not exist "%VENV%\Scripts\python.exe" goto :chyba
"%VENV%\Scripts\python.exe" -c "import torch, numpy" >nul 2>nul
if errorlevel 1 goto :chyba
"%VENV%\Scripts\python.exe" src\generuj.py
echo.
pause
exit /b

:chyba
echo Nejdriv spust START.bat, ten pripravi prostredi a natrenuje model.
pause
exit /b 1
