# Distribution Checklist & Release Guide

Use this checklist when preparing the LAN-WLAN Scanner for distribution.

---

## Pre-Build Verification

- [ ] All source code updated and tested
- [ ] Version number updated in `src/scanner.py`
- [ ] Documentation up-to-date (README.md, INSTALL.md, etc.)
- [ ] No debug code or print statements left
- [ ] No hardcoded credentials or sensitive data

---

## Build Process

### Windows Build

- [ ] Install Python 3.7+ (if not already installed)
- [ ] Run: `pip install -r requirements.txt`
- [ ] Run: `cd build_scripts && build_windows.bat`
- [ ] Verify: `dist/windows/LAN-WLAN-Scanner.exe` exists
- [ ] Test: Double-click executable, launch GUI
- [ ] Test: Run CLI: `LAN-WLAN-Scanner.exe --range 192.168.1.0/24`
- [ ] Test: Export to JSON and CSV
- [ ] Verify: No error messages in console
- [ ] Verify: OUI database downloads on first run

### macOS Build

- [ ] Install Python 3.7+ via python.org or brew
- [ ] Run: `pip3 install -r requirements.txt`
- [ ] Run: `chmod +x build_scripts/*.sh`
- [ ] Run: `./build_scripts/build_macos.sh`
- [ ] Verify: `dist/macos/LAN-WLAN-Scanner.app` exists
- [ ] Test: `open dist/macos/LAN-WLAN-Scanner.app` (launch GUI)
- [ ] Test: CLI from Terminal
- [ ] Verify: App is code-signed (if doing official release)
- [ ] Create DMG: `./build_scripts/create_dmg.sh`
- [ ] Verify: `dist/macos/LAN-WLAN-Scanner.dmg` exists

---

## Functional Testing

Each platform, test:

- [ ] **GUI Launch** - App opens without errors
- [ ] **Default Scan** - Click "Start Scan" with no parameters (auto-detect)
- [ ] **CIDR Scan** - Enter `192.168.1.0/24`, scan completes
- [ ] **Range Scan** - Enter `192.168.1.1-192.168.1.10`, scan completes
- [ ] **DNS Toggle** - Uncheck DNS, scan runs faster
- [ ] **Interface Select** - Select different interface from dropdown
- [ ] **JSON Export** - Export results as JSON, verify file
- [ ] **CSV Export** - Export results as CSV, verify file
- [ ] **OUI Lookup** - Vendor names appear in results
- [ ] **Hostname Resolve** - Hostnames appear if available
- [ ] **CLI Mode** - Test basic command-line usage
- [ ] **Help Text** - `--help` flag shows all options

---

## Documentation Check

- [ ] README.md - Clear, up-to-date, links work
- [ ] INSTALL.md - Complete installation instructions for both OS
- [ ] BUILD.md - Developer build guide
- [ ] QUICKSTART.md - 2-minute quick start guide
- [ ] All examples in docs are accurate
- [ ] No broken links or references
- [ ] Screenshots/GIFs match current UI (if present)

---

## Code Quality

- [ ] No syntax errors: `python -m py_compile src/scanner.py`
- [ ] No obvious bugs or issues in code review
- [ ] Comments are clear and helpful
- [ ] No hardcoded paths or test data
- [ ] Proper error handling in place
- [ ] Cross-platform compatibility verified

---

## Packaging & Distribution

### Windows Package

- [ ] Executable: `LAN-WLAN-Scanner.exe`
- [ ] Create ZIP: `LAN-WLAN-Scanner-2.0.0-windows.zip`
  - Include: `LAN-WLAN-Scanner.exe`, `README.md`, `INSTALL.md`, `LICENSE`
- [ ] File size reasonable (typically 30-50 MB)
- [ ] ZIP integrity verified (extract and test)
- [ ] Filename follows semantic versioning: `LAN-WLAN-Scanner-X.X.X-windows.zip`

### macOS Package

- [ ] App Bundle: `dist/macos/LAN-WLAN-Scanner.app`
- [ ] DMG Installer: `dist/macos/LAN-WLAN-Scanner.dmg`
- [ ] Create ZIP: `LAN-WLAN-Scanner-2.0.0-macos.zip`
  - Include: `LAN-WLAN-Scanner.dmg`, `README.md`, `INSTALL.md`, `LICENSE`
- [ ] File size reasonable (typically 40-60 MB)
- [ ] DMG opens correctly and allows app installation
- [ ] Code signed (for official release)
- [ ] Notarized if possible (for Catalina+)
- [ ] Filename follows semantic versioning

---

## Security & Legal

- [ ] No security vulnerabilities in code
- [ ] No hardcoded credentials or secrets
- [ ] LICENSE file included in distribution
- [ ] Third-party licenses acknowledged
- [ ] No copyright violations
- [ ] Privacy policy clear (local scanning only, no data transmission)
- [ ] Terms of use included (responsible use)

---

## Version Control

- [ ] Tag created: `git tag v2.0.0`
- [ ] Release notes written
- [ ] Changelog updated
- [ ] Commit message clear and descriptive
- [ ] Branch merged to main

---

## Release Checklist

- [ ] GitHub release created with tag
- [ ] Executables uploaded to release:
  - [ ] `LAN-WLAN-Scanner-2.0.0-windows.zip`
  - [ ] `LAN-WLAN-Scanner-2.0.0-macos.dmg`
- [ ] Release notes include:
  - [ ] New features
  - [ ] Bug fixes
  - [ ] Known limitations
  - [ ] Installation instructions
  - [ ] Changelog link
- [ ] Download links verified (test actual download)
- [ ] Announce release (email, social media, etc.)

---

## Post-Release

- [ ] Monitor for user issues/feedback
- [ ] Create issue tracker for bug reports
- [ ] Setup CI/CD for automated builds (optional)
- [ ] Plan next version features
- [ ] Update version number for next dev cycle

---

## Version Template

```
Version: 2.0.0
Release Date: January 15, 2025

New Features:
- Enhanced GUI with better layout
- Improved vendor database handling
- Platform-specific build scripts

Bug Fixes:
- Fixed hostname resolution on macOS

Known Issues:
- ARP scanning requires admin on Windows
- Some firewalled devices don't respond to pings

Installation:
- Download LAN-WLAN-Scanner-2.0.0-windows.zip (Windows)
- Download LAN-WLAN-Scanner-2.0.0-macos.dmg (macOS)
- See INSTALL.md for detailed instructions
```

---

## Distribution Platforms

Consider uploading to:

- [ ] GitHub Releases (primary)
- [ ] SourceForge (optional)
- [ ] MacUpdate (macOS)
- [ ] Softpedia (Windows)
- [ ] Company website (for internal use)

---

## File Manifest

Final distribution should contain:

**Windows Archive:**
```
LAN-WLAN-Scanner-2.0.0-windows/
├── LAN-WLAN-Scanner.exe
├── README.md
├── INSTALL.md
├── LICENSE
└── QUICKSTART.md (optional)
```

**macOS Archive:**
```
LAN-WLAN-Scanner-2.0.0-macos/
├── LAN-WLAN-Scanner.dmg
├── README.md
├── INSTALL.md
├── LICENSE
└── QUICKSTART.md (optional)
```

---

## Automation Tips

### Build & Package Script (PowerShell - Windows)

```powershell
# Build
cd build_scripts
.\build_windows.bat
cd ..

# Package
7z a "LAN-WLAN-Scanner-2.0.0-windows.zip" `
  "dist\windows\LAN-WLAN-Scanner.exe" `
  "README.md" `
  "INSTALL.md" `
  "LICENSE"
```

### Build & Package Script (Bash - macOS)

```bash
# Build and create DMG
chmod +x build_scripts/*.sh
./build_scripts/build_macos.sh
./build_scripts/create_dmg.sh

# Package
zip -r "LAN-WLAN-Scanner-2.0.0-macos.zip" \
  "dist/macos/LAN-WLAN-Scanner.dmg" \
  "README.md" \
  "INSTALL.md" \
  "LICENSE"
```

---

## Rollback Plan

If issues discovered after release:

1. Stop download links (disable/pause)
2. Create issue noting the problem
3. Tag version as "Problematic" in GitHub
4. Fix in new branch
5. Rebuild and create patch release (e.g., 2.0.1)
6. Resume distribution with patched version

---

**Complete this checklist before marking release as complete!**

Questions? Check `README.md`, `BUILD.md`, or `INSTALL.md`
