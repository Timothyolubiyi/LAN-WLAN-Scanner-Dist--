# Build Guide - Unified Cross-Platform System

Complete guide to building LAN-WLAN Scanner for Windows, macOS, and Linux from a single unified build system.

## Overview

The unified build system (`build_all.py`) orchestrates builds for all platforms from a single command:

```bash
python build_all.py --clean --package --verbose
```

This generates:
- Windows: `.exe` executable
- macOS: `.app` bundle and `.dmg` disk image
- Linux: Standalone executable

---

## Prerequisites

### Required
```bash
pip install -r requirements.txt
pip install PyInstaller
```

### Verify Installation
```bash
# Check Python version (3.7+ required)
python --version

# Check PyInstaller
python -m PyInstaller --version

# Check key dependencies
python -c "import scapy, psutil; print('OK')"
```

---

## Quick Build

### Build All Platforms
```bash
python build_all.py --clean --verbose
```

**Output**: `dist/` directory with:
- `windows/dist/LAN-WLAN-Scanner.exe`
- `macos/dist/LAN-WLAN-Scanner.app` and `LAN-WLAN-Scanner.dmg`
- `linux/dist/LAN-WLAN-Scanner`

### Build and Package
```bash
python build_all.py --clean --package --verbose
```

**Output**: Additionally creates `.zip` and `.tar.gz` archives:
- `dist/LAN-WLAN-Scanner-2.0.0-windows.zip`
- `dist/LAN-WLAN-Scanner-2.0.0-macos.tar.gz`
- `dist/LAN-WLAN-Scanner-2.0.0-linux.tar.gz`
- `dist/LAN-WLAN-Scanner-2.0.0-all.zip` (unified)

---

## Build System Architecture

### unified `build_all.py`

**Purpose**: Orchestrates cross-platform builds
```
build_all.py
├── Detect current platform
├── Parse command-line arguments
├── Clean old artifacts (--clean flag)
├── For each target platform:
│   ├── Check if buildable
│   ├── Run PyInstaller with spec file
│   ├── Create platform-specific installer
│   ├── Create DMG for macOS
│   └── Log results
├── Generate build report
└── Create distribution archives (--package)
```

### Key Features
- **Auto-detection**: Only builds applicable targets on current platform
- **Parallel processing**: Can be extended for simultaneous builds
- **Error handling**: Graceful failure with detailed error messages
- **Build logging**: JSON log file for CI/CD integration
- **Flexible packaging**: Creates individual and unified archives

---

## Platform-Specific Details

### Windows Build

**Spec File**: `scanner-windows.spec`

**Features**:
- Single executable file (no dependencies)
- Icon integration
- Version information
- Start Menu entry
- Desktop shortcut

**Build Command**:
```bash
# Via unified system
python build_all.py

# Or directly
python -m PyInstaller scanner-windows.spec
```

**Output**:
```
dist/windows/dist/LAN-WLAN-Scanner.exe
```

**Installer Creation** (Optional):
```bash
# Requires NSIS installed
# build_all.py can automate this:
python build_all.py --package
```

### macOS Build

**Spec File**: `scanner-macos.spec`

**Features**:
- Application bundle (.app)
- DMG disk image for distribution
- Code signing support (optional)
- App icon in Dock
- Launchpad integration

**Build Command**:
```bash
# Via unified system
python build_all.py

# Or directly
python -m PyInstaller scanner-macos.spec
bash build_scripts/create_dmg.sh
```

**Output**:
```
dist/macos/dist/LAN-WLAN-Scanner.app
dist/macos/LAN-WLAN-Scanner.dmg
```

**Requirements for DMG**:
- `hdiutil` (included in macOS)
- ~100 MB temporary space
- Write access to build directory

### Linux Build

**Spec File**: `scanner-linux.spec`

**Features**:
- Standalone executable (no dependencies)
- System command integration
- Desktop entry for application menu
- Standard Linux permissions

**Build Command**:
```bash
# Via unified system
python build_all.py

# Or directly
python -m PyInstaller scanner-linux.spec
```

**Output**:
```
dist/linux/dist/LAN-WLAN-Scanner
```

**Optional Packaging**:
```bash
# Create .deb package
# build_all.py supports this with additional tools

# Create .rpm package
# build_all.py supports this with additional tools
```

---

## Build Options

### Clean Build
Remove old artifacts and rebuild from scratch:
```bash
python build_all.py --clean
```

### Verbose Output
Show detailed build process:
```bash
python build_all.py --verbose
```

### Package Distributions
Create `.zip` and `.tar.gz` archives:
```bash
python build_all.py --package
```

### Combined
Most common usage:
```bash
python build_all.py --clean --verbose --package
```

### Build Log
Generated after each build:
```json
{
  "timestamp": "2025-01-15T10:30:45.123456",
  "version": "2.0.0",
  "targets": {
    "windows": {"status": "success"},
    "macos": {"status": "success"},
    "linux": {"status": "success"}
  },
  "success": true,
  "errors": []
}
```

---

## Cross-Platform Building

### Building on Windows
```bash
# Can build Windows natively
python build_all.py

# Can cross-compile for macOS and Linux
# (requires appropriate tools and SDKs)
```

### Building on macOS
```bash
# Can build macOS natively
python build_all.py

# Can cross-compile for Windows and Linux
python build_all.py --package
```

### Building on Linux
```bash
# Can build Linux natively
python build_all.py

# Can cross-compile for Windows and macOS
# (requires appropriate SDKs and tools)
```

### Optimal Setup
For production, use a CI/CD pipeline with:
- **Linux agent**: Builds Linux target
- **macOS agent**: Builds macOS target
- **Windows agent**: Builds Windows target

Example GitHub Actions:
```yaml
strategy:
  matrix:
    os: [ubuntu-latest, macos-latest, windows-latest]
steps:
  - run: python build_all.py
```

---

## Customization

### Modify Application Icon

**Windows** (`scanner-windows.spec`):
```python
icon='assets/icon.ico'  # Add your .ico file
```

**macOS** (`scanner-macos.spec`):
```python
icon='assets/icon.icns'  # Add your .icns file
```

**Linux** (`scanner-linux.spec`):
```python
icon='assets/icon.png'  # Add your .png file
```

### Adjust Build Settings

Edit `build_all.py` `BuildConfig` class:
```python
class BuildConfig:
    APP_VERSION = "2.1.0"  # Update version
    AUTHOR = "Your Name"
    LICENSE = "Your License"
    # ... etc
```

### Change Output Directory
```python
# In CrossPlatformBuilder.__init__()
self.dist_dir = Path("custom/dist/path")
```

---

## Troubleshooting

### PyInstaller Not Found
```bash
pip install PyInstaller --upgrade
python -m PyInstaller --version
```

### Build Fails with "spec not found"
Ensure spec files exist:
```bash
ls scanner-*.spec  # Should list 3 files
```

### Windows Build Creates Large EXE
This is normal (150-200 MB) due to bundled dependencies. Options:
- Use UPX compression (add `UPX=1` to PyInstaller)
- Use lazy module loading
- Reduce included modules in spec file

### macOS DMG Creation Fails
Ensure `hdiutil` is available:
```bash
which hdiutil
hdiutil version
```

### Linux Build Not Executable
Fix permissions:
```bash
chmod +x dist/linux/dist/LAN-WLAN-Scanner
```

### Build Hangs
May occur with certain antivirus software:
- Temporarily disable real-time scanning
- Build in a safe folder
- Increase timeout in build_all.py

---

## Production Checklist

Before releasing:

- [ ] Increment version in `build_all.py` (BuildConfig.APP_VERSION)
- [ ] Update `requirements.txt` if dependencies changed
- [ ] Test on clean systems for each platform
- [ ] Verify installer creates shortcuts correctly
- [ ] Check application starts without errors
- [ ] Confirm all features work (scanning, export, etc.)
- [ ] Create release notes
- [ ] Sign executables if required
- [ ] Generate checksums (SHA256) for verification
- [ ] Create GitHub/GitLab release with binaries
- [ ] Update download page/website

### Generate Checksums
```bash
# Windows
certutil -hashfile dist/windows/dist/LAN-WLAN-Scanner.exe SHA256

# macOS/Linux
sha256sum dist/windows/dist/LAN-WLAN-Scanner.exe
sha256sum dist/macos/LAN-WLAN-Scanner.dmg
sha256sum dist/linux/dist/LAN-WLAN-Scanner
```

---

## CI/CD Integration

### GitHub Actions Example
```yaml
name: Build All Platforms

on: [push, pull_request]

jobs:
  build:
    runs-on: ${{ matrix.os }}
    strategy:
      matrix:
        os: [ubuntu-latest, macos-latest, windows-latest]
    
    steps:
      - uses: actions/checkout@v2
      - uses: actions/setup-python@v2
        with:
          python-version: '3.9'
      
      - run: pip install -r requirements.txt
      - run: pip install PyInstaller
      - run: python build_all.py --clean --verbose
      
      - uses: actions/upload-artifact@v2
        with:
          name: builds-${{ matrix.os }}
          path: dist/
```

### GitLab CI Example
```yaml
build-all:
  image: python:3.9
  script:
    - pip install -r requirements.txt
    - pip install PyInstaller
    - python build_all.py --clean --verbose
  artifacts:
    paths:
      - dist/
```

---

## Performance Tips

### Reduce Build Time
```bash
# Skip verbose output
python build_all.py

# Incremental build (don't clean)
python build_all.py --verbose
```

### Reduce Output Size
Edit spec files to exclude unnecessary modules:
```python
# Add to spec file
excludedimports = ['numpy', 'pandas', 'matplotlib']
```

### Parallel Builds
Extend `build_all.py` to use `concurrent.futures`:
```python
from concurrent.futures import ThreadPoolExecutor
with ThreadPoolExecutor(max_workers=3) as executor:
    # Build all platforms in parallel
```

---

## Advanced Configuration

### Custom PyInstaller Options
Edit relevant spec file (`scanner-windows.spec`, etc.):
```python
a = Analysis(
    # ... existing options
    datas=[('assets/oui.txt', 'assets')],  # Include data files
    hiddenimports=['_tkinter'],  # Force imports
    excludedimports=['unused_module'],  # Exclude modules
    # ... etc
)
```

### Code Signing (macOS)
```bash
codesign --deep --force --verify --verbose \
    --sign "Developer ID Application" \
    dist/macos/dist/LAN-WLAN-Scanner.app
```

### Notarization (macOS)
Required for distribution on modern macOS:
```bash
xcrun altool --notarize-app \
    -f dist/macos/LAN-WLAN-Scanner.dmg \
    -t osx \
    -u "apple-id@example.com" \
    -p "app-password"
```

---

## Summary

| Task | Command |
|------|---------|
| **Build all** | `python build_all.py` |
| **Build + clean** | `python build_all.py --clean` |
| **Build + package** | `python build_all.py --package` |
| **Verbose output** | `python build_all.py --verbose` |
| **Full build** | `python build_all.py --clean --verbose --package` |

**Next Steps**: Check [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md) for release procedures.
