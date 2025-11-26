#!/bin/bash
# Build script for macOS application bundle
# Creates a standalone .app and optionally a .dmg installer

set -e

echo
echo "========================================"
echo "  LAN-WLAN Scanner - macOS Build"
echo "========================================"
echo

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "[ERROR] Python 3 not found. Please install Python from https://www.python.org/ or brew install python3"
    exit 1
fi

echo "[INFO] Python version: $(python3 --version)"
echo

# Check if PyInstaller is installed
if ! python3 -m pip show pyinstaller &> /dev/null; then
    echo "[INFO] Installing PyInstaller..."
    python3 -m pip install pyinstaller
fi

# Install optional dependencies
echo "[INFO] Installing optional dependencies (scapy, psutil)..."
python3 -m pip install scapy psutil

echo
echo "[INFO] Building macOS application bundle..."
echo

# Create dist directory
mkdir -p dist/macos

# Build with PyInstaller
python3 -m PyInstaller \
    --onefile \
    --name "LAN-WLAN-Scanner" \
    --windowed \
    --osx-bundle-identifier "com.egtechsolutions.lan-scanner" \
    --distpath "dist/macos" \
    --specpath "build" \
    "src/scanner.py"

if [ $? -ne 0 ]; then
    echo "[ERROR] Build failed!"
    exit 1
fi

echo
echo "========================================"
echo "  Build Complete!"
echo "========================================"
echo
echo "Application location:"
echo "  dist/macos/LAN-WLAN-Scanner.app"
echo
echo "Run the application:"
echo "  open dist/macos/LAN-WLAN-Scanner.app"
echo
echo "To create a DMG installer (optional):"
echo "  bash build_scripts/create_dmg.sh"
echo
