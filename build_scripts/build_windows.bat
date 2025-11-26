@echo off
REM Build script for Windows executable
REM Creates a standalone .exe using PyInstaller

setlocal enabledelayedexpansion

echo.
echo ========================================
echo   LAN-WLAN Scanner - Windows Build
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo [ERROR] Python not found. Please install Python 3.7+ from https://www.python.org/
    pause
    exit /b 1
)

REM Check if PyInstaller is installed
pip show pyinstaller >nul 2>&1
if errorlevel 1 (
    echo [INFO] Installing PyInstaller...
    pip install pyinstaller
)

REM Install optional dependencies for better features
echo.
echo [INFO] Installing optional dependencies (scapy, psutil)...
pip install scapy psutil

echo.
echo [INFO] Building Windows executable...
echo.

REM Build with PyInstaller
pyinstaller --onefile ^
    --name "LAN-WLAN-Scanner" ^
    --windowed ^
    --icon=scanner.ico ^
    --distpath="dist/windows" ^
    --add-data "scanner.ico;." ^
    "src/scanner.py"

if errorlevel 1 (
    echo [ERROR] Build failed!
    pause
    exit /b 1
)

echo.
echo ========================================
echo   Build Complete!
echo ========================================
echo.
echo Executable location:
echo   dist/windows/LAN-WLAN-Scanner.exe
echo.
echo You can now run the application:
echo   dist/windows/LAN-WLAN-Scanner.exe
echo.
pause
