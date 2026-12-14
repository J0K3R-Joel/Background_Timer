@echo off
title Background Timer Builder

cd /d "%~dp0"

echo ========================================
echo       BACKGROUND TIMER BUILD
echo ========================================
echo.

echo [1/3] Installing dependencies...

py -3.13 -m pip install --upgrade pip

if errorlevel 1 goto error

py -3.13 -m pip install -r requirements.txt

if errorlevel 1 goto error

echo.
echo [2/3] Cleaning old builds...

if exist build rmdir /s /q build
if exist dist rmdir /s /q dist

echo.
echo [3/3] Building standalone EXE...

py -3.13 -m PyInstaller --noconfirm --clean Background_Timer.spec

if errorlevel 1 goto error

echo.
echo ========================================
echo          BUILD SUCCESSFUL!
echo ========================================
echo.
echo Output:
echo dist\Background_Timer.exe
echo.

pause
exit /b 0

:error
echo.
echo ========================================
echo             BUILD FAILED!
echo ========================================
echo.
pause
exit /b 1