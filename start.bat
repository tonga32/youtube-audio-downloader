@echo off
title YouTube Audio Downloader
cd /d "%~dp0"

where python >nul 2>nul
if errorlevel 1 (
  echo No se encontro Python. Instala Python 3.11 o superior.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo Creando entorno virtual...
  python -m venv .venv
)

echo Instalando o actualizando dependencias...
".venv\Scripts\python.exe" -m pip install --upgrade pip
".venv\Scripts\python.exe" -m pip install -r requirements.txt

if exist "E:\ffmpeg-7.1.1-essentials_build\bin\ffmpeg.exe" (
  set "FFMPEG_LOCATION=E:\ffmpeg-7.1.1-essentials_build\bin"
)

echo.
echo Abriendo la aplicacion en http://127.0.0.1:5000
start "" http://127.0.0.1:5000
".venv\Scripts\python.exe" app.py
pause
