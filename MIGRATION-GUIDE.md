# Migration Guide: From Platform-Specific to Unified Distribution

## What's New in v2.0.0

The LAN-WLAN Scanner distribution is now **unified** - a single application that works on Windows, macOS, and Linux automatically.

### Old Approach (v1.0.0)
```
Download → Choose Platform → Platform-Specific Installer → Run
Windows exe OR macOS dmg (separate downloads)
```

### New Approach (v2.0.0)
```
Download install.py → Run → Auto-Detects Platform → Install → Run
Single installer for all platforms
```

---

## What Changed?

### Installation
| Aspect | v1.0.0 | v2.0.0 |
|--------|--------|--------|
| **Download** | Platform-specific exe/dmg | Single install.py or launcher.py |
| **Setup** | Run platform installer | Run `python install.py install` |
| **Detection** | Manual (you choose) | Automatic (script detects) |
| **Launcher** | None (direct app) | launcher.py provides UI |
| **Config** | Scattered files | Centralized JSON config |

### Build Process
| Aspect | v1.0.0 | v2.0.0 |
|--------|--------|--------|
| **Build Windows** | `build_scripts/build_windows.bat` | `python build_all.py` |
| **Build macOS** | `bash build_scripts/build_macos.sh` | Same command |
| **Build Linux** | Manual (not documented) | Same command |
| **Output** | Separate exe/dmg files | All platforms in dist/ |

### Launcher
| Aspect | v1.0.0 | v2.0.0 |
|--------|--------|--------|
| **Launcher** | None | launcher.py |
| **UI** | None (direct app) | Full GUI with settings |
| **Management** | None | Install/uninstall/settings |
| **Build Tools** | Command-line only | Integrated into launcher |

---

## Migration Steps

### If You Have v1.0.0 Installed

#### Step 1: Uninstall Old Version
**Windows**:
- Go to Settings → Apps → Apps & features
- Find "LAN-WLAN Scanner"
- Click Uninstall

**macOS**:
- Open Finder → Applications
- Drag "LAN-WLAN Scanner" to Trash
- Empty Trash

**Linux**:
```bash
rm -rf ~/.local/share/LAN-WLAN-Scanner
```

#### Step 2: Install v2.0.0
```bash
# Simply run
python install.py install
```

#### Step 3: Verify Installation
```bash
# Launch the new launcher
python launcher.py
```

---

## New Features in v2.0.0

### 1. Unified Launcher (`launcher.py`)
**Before**: You ran the application directly
**Now**: Launcher provides central hub

```
┌─────────────────────────────────┐
│ LAN-WLAN Scanner Launcher       │
├─────────────────────────────────┤
│ Status: ✓ Installed             │
│ Platform: Windows/macOS/Linux   │
│ Version: 2.0.0                  │
│                                 │
│ [Launch App] [Settings]         │
│ [Install]    [Documentation]    │
│                                 │
└─────────────────────────────────┘
```

**Benefits**:
- Central management point
- Settings persistence
- Installation tracking
- Easy access to docs

### 2. Unified Installer (`install.py`)
**Before**: Different installers for each platform
**Now**: One installer for all

```bash
python install.py install      # Installs to correct location
python install.py uninstall    # Uninstalls cleanly
```

**Benefits**:
- Automatic platform detection
- Creates OS-native shortcuts
- Handles dependencies
- Configuration management

### 3. Unified Build System (`build_all.py`)
**Before**: Separate scripts for each platform
**Now**: One command builds everything

```bash
# Old way
build_scripts/build_windows.bat
bash build_scripts/build_macos.sh
# (Linux not built)

# New way
python build_all.py --clean --package
# Builds Windows, macOS, and Linux
```

**Benefits**:
- Single source of truth
- Parallel builds possible
- Consistent versioning
- Automated packaging

---

## Backward Compatibility

### Old Files
The old files are still available for reference:
- `build_scripts/build_windows.bat` - Still works
- `build_scripts/build_macos.sh` - Still works
- `scanner-windows.spec` - Still works with new system
- `scanner-macos.spec` - Still works with new system

### Old Documentation
Original documentation preserved:
- `README.md` - Original overview
- `INSTALL.md` - Original platform-specific instructions
- `BUILD.md` - Original build guide
- `QUICKSTART.md` - Original quick start

### New Documentation
New unified documentation added:
- `README-UNIFIED.md` - New overview
- `QUICKSTART-UNIFIED.md` - New quick start
- `BUILD-UNIFIED.md` - New build guide
- `ARCHITECTURE-UNIFIED.md` - Design explanation

---

## Quick Comparison: Key Files

### Launcher
```python
# launcher.py - NEW in v2.0.0
# Cross-platform Tkinter GUI
# Auto-detects platform
# Manages installation
# Provides central control

class UnifiedLauncherGUI(tk.Tk):
    def __init__(self):
        self.manager = ApplicationManager()
        # Detects platform
        # Loads config
        # Builds UI
```

### Installer
```python
# install.py - NEW in v2.0.0
# Replaces platform-specific installers
# Auto-detects OS
# Installs to right location
# Creates shortcuts
# Handles uninstall

class UnifiedInstaller:
    def install(self) -> bool:
        if self.platform == "Windows":
            self._install_windows()
        elif self.platform == "Darwin":
            self._install_macos()
        else:
            self._install_linux()
```

### Build System
```python
# build_all.py - NEW in v2.0.0
# Replaces multiple build scripts
# Builds all platforms
# Handles packaging
# Generates logs

class CrossPlatformBuilder:
    def build_all(self) -> bool:
        for target in BuildConfig.TARGETS:
            self._build_target(target, config)
```

---

## FAQ: Migration

### Q: Do I need to change anything in my workflow?
**A**: No! Just use `python install.py install` instead of platform-specific installers.

### Q: Can I still use old build scripts?
**A**: Yes, but `python build_all.py` is recommended for all platforms.

### Q: Where does the application install?
**A**: Same places as before:
- Windows: Program Files
- macOS: /Applications
- Linux: ~/.local/share

### Q: How do I uninstall?
**A**: `python install.py uninstall` (replaces manual uninstall)

### Q: Can I automate the installation?
**A**: Yes! In scripts:
```bash
python install.py install
# Installs silently with auto-detection
```

### Q: Is the old launcher compatible?
**A**: No, but launcher.py replaces the need for platform launchers.

### Q: Can I build for multiple platforms at once?
**A**: Yes! `python build_all.py` does this.

### Q: How long does build take?
**A**: ~5-10 minutes per platform (can be parallelized).

---

## Version Tracking

### v1.0.0 Features
- Platform-specific builds
- CLI interface
- Basic GUI
- OUI lookup

### v2.0.0 NEW Features
- Unified installation
- Unified launcher with GUI
- Unified build system
- Configuration management
- All platforms from single build
- Build logging

### v2.0.0 Preserved Features
- All scanning features
- CLI mode
- GUI mode
- OUI database
- JSON/CSV export
- Hostname resolution

---

## Configuration

### Old (v1.0.0)
Configuration scattered:
- Windows: Registry
- macOS: plist files
- Linux: dotfiles

### New (v2.0.0)
Centralized JSON config:
```json
{
  "version": "2.0.0",
  "platform": "windows",
  "installed": true,
  "install_path": "C:\\Program Files\\LAN-WLAN-Scanner",
  "auto_updates": true
}
```

**Location**:
- Windows: `%APPDATA%\LAN-WLAN-Scanner\config.json`
- macOS: `~/Library/Application Support/LAN-WLAN-Scanner/config.json`
- Linux: `~/.config/LAN-WLAN-Scanner/config.json`

---

## Support & Documentation

### For Quick Start
👉 [QUICKSTART-UNIFIED.md](QUICKSTART-UNIFIED.md) - New quick start guide

### For Installation
👉 [INSTALL.md](INSTALL.md) - Original (still valid)
👉 Or use `python install.py install`

### For Building
👉 [BUILD-UNIFIED.md](BUILD-UNIFIED.md) - New build guide

### For Understanding Architecture
👉 [ARCHITECTURE-UNIFIED.md](ARCHITECTURE-UNIFIED.md) - Design overview

---

## Troubleshooting Migration

### Issue: Old version won't uninstall
```bash
# Manual cleanup
# Windows: Delete C:\Program Files\LAN-WLAN-Scanner
# macOS: Delete /Applications/LAN-WLAN-Scanner.app
# Linux: rm -rf ~/.local/share/LAN-WLAN-Scanner
```

### Issue: New version won't install
```bash
# Check Python version
python --version  # Should be 3.7+

# Install dependencies
pip install -r requirements.txt

# Try install with verbose output
python install.py install
```

### Issue: Old shortcuts don't work
- Delete old shortcuts
- Create new ones with launcher: `python launcher.py`
- Or they're created automatically by installer

### Issue: Can't find installed app
- Windows: Check Start Menu or Desktop
- macOS: Check Applications folder or Launchpad
- Linux: Check application menu
- Or run: `python launcher.py`

---

## Timeline

### v1.0.0 Timeline
- Release: Initial platform-specific distribution
- Support: Still available, backward compatible

### v2.0.0 Timeline
- Release: Unified distribution (current)
- Features: Launcher, installer, build system
- Support: Primary recommendation for new installations

### v1.0.0 Deprecation
- Not deprecated yet
- Old scripts still work
- Old documentation preserved
- Eventually: Phase out (v3.0+)

---

## Summary

| Aspect | Action |
|--------|--------|
| **Upgrading** | Uninstall v1.0 → Install v2.0 |
| **Building** | Use `python build_all.py` for all platforms |
| **Installing** | Use `python install.py install` |
| **Launching** | Use `python launcher.py` for management |
| **Configuring** | Edit JSON config file |
| **Backward Compat** | Old files still work, use new approach |

---

**Ready to upgrade? Start with [QUICKSTART-UNIFIED.md](QUICKSTART-UNIFIED.md)**
