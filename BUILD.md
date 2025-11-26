# Quick Build Guide

## For Windows Developers

### Prerequisites
- Python 3.7+ (https://www.python.org/downloads/)
- Administrator access (for Scapy ARP scanning)

### Build Steps
```batch
# Install dependencies
pip install -r requirements.txt

# Run build script
cd build_scripts
build_windows.bat

# Executable created in: ../dist/windows/LAN-WLAN-Scanner.exe
```

### Alternative: Manual PyInstaller Build
```batch
pyinstaller --onefile --windowed ^
    --name "LAN-WLAN-Scanner" ^
    --distpath="dist/windows" ^
    "src/scanner.py"
```

---

## For macOS Developers

### Prerequisites
- Python 3.7+ (https://www.python.org/downloads/ or `brew install python3`)
- Xcode Command Line Tools: `xcode-select --install`

### Build Steps
```bash
# Install dependencies
pip3 install -r requirements.txt

# Make scripts executable
chmod +x build_scripts/build_macos.sh
chmod +x build_scripts/create_dmg.sh

# Run build script
./build_scripts/build_macos.sh

# App bundle created in: dist/macos/LAN-WLAN-Scanner.app
```

### Create DMG Installer (Optional)
```bash
./build_scripts/create_dmg.sh
# DMG created in: dist/macos/LAN-WLAN-Scanner.dmg
```

### Alternative: Manual PyInstaller Build
```bash
python3 -m PyInstaller --onefile --windowed \
    --name "LAN-WLAN-Scanner" \
    --osx-bundle-identifier "com.egtechsolutions.lan-scanner" \
    --distpath "dist/macos" \
    "src/scanner.py"
```

---

## Running from Source (All Platforms)

```bash
# Install dependencies
pip install scapy psutil

# Launch GUI
python src/scanner.py --gui

# Or use CLI
python src/scanner.py --range 192.168.1.0/24
```

---

## Distribution Checklist

- [ ] Test build completes without errors
- [ ] Verify executable runs on target platform
- [ ] Test GUI launches and basic scan works
- [ ] Test CLI with various flags
- [ ] Test export (JSON and CSV)
- [ ] Verify no errors/warnings on first run
- [ ] OUI database downloads successfully
- [ ] Create DMG (macOS) if distributing

---

## Troubleshooting Builds

### Issue: PyInstaller not found
```bash
pip install PyInstaller
# or
pip3 install PyInstaller
```

### Issue: "No module named 'scapy'"
```bash
pip install scapy psutil
# or
pip3 install scapy psutil
```

### Issue: Icon file not found (Windows)
- Provide `scanner.ico` in project root, OR
- Remove `--icon=scanner.ico` from build_windows.bat

### Issue: App doesn't launch (macOS)
```bash
# Check for errors
./dist/macos/LAN-WLAN-Scanner.app/Contents/MacOS/LAN-WLAN-Scanner

# Or try from terminal to see error messages
open -a Console  # Check system logs
```

### Issue: Code signing (macOS Distribution)
For notarization, use:
```bash
codesign --deep --force --verify --verbose \
    --sign "Developer ID Application" \
    dist/macos/LAN-WLAN-Scanner.app
```

---

## Version Information

- **Scanner Version:** 2.0.0
- **Python Required:** 3.7+
- **PyInstaller Version:** 5.0+
- **Last Updated:** January 2025

---

For more help, see INSTALL.md
