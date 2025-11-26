# Quick Reference Card - Unified Distribution v2.0.0

## Installation (Users)
```bash
python install.py install              # Install application
python launcher.py                     # Launch management GUI
python src/scanner.py --gui            # Run scanner directly
python install.py uninstall            # Uninstall application
```

## Building (Developers)
```bash
pip install -r requirements.txt        # Install dependencies
python build_all.py                    # Build all platforms
python build_all.py --clean            # Clean and rebuild
python build_all.py --verbose          # Show detailed output
python build_all.py --package          # Build and package
python build_all.py --clean --verbose --package  # Full build
```

## Scanner CLI (Advanced)
```bash
python src/scanner.py --cli            # Run CLI mode
python src/scanner.py --cli --interface eth0  # Specific interface
python src/scanner.py --cli --timeout 5       # 5 second timeout
python src/scanner.py --cli --output results.json  # JSON export
python src/scanner.py --cli --verbose  # Detailed output
```

---

## File Reference

| File | Purpose | Size | Lines |
|------|---------|------|-------|
| launcher.py | Cross-platform GUI launcher | 16 KB | 438 |
| install.py | Unified installer | 17 KB | 455 |
| build_all.py | Multi-platform build system | 14 KB | 378 |
| src/scanner.py | Core scanner app | - | 600+ |

---

## Documentation Reference

| Document | For | Time |
|----------|-----|------|
| [INDEX.md](INDEX.md) | Everyone | 5 min |
| [README-UNIFIED.md](README-UNIFIED.md) | Overview | 10 min |
| [QUICKSTART-UNIFIED.md](QUICKSTART-UNIFIED.md) | Quick setup | 2 min |
| [BUILD-UNIFIED.md](BUILD-UNIFIED.md) | Developers | 30 min |
| [ARCHITECTURE-UNIFIED.md](ARCHITECTURE-UNIFIED.md) | Architects | 20 min |
| [MIGRATION-GUIDE.md](MIGRATION-GUIDE.md) | v1.0 users | 15 min |
| [MANIFEST.md](MANIFEST.md) | Reference | As needed |

---

## Installation Locations

| Platform | Location |
|----------|----------|
| Windows | C:\Program Files\LAN-WLAN-Scanner |
| macOS | /Applications/LAN-WLAN-Scanner.app |
| Linux | ~/.local/share/LAN-WLAN-Scanner |

---

## Configuration Files

| Platform | Path |
|----------|------|
| Windows | %APPDATA%\LAN-WLAN-Scanner\config.json |
| macOS | ~/Library/Application Support/LAN-WLAN-Scanner/config.json |
| Linux | ~/.config/LAN-WLAN-Scanner/config.json |

---

## Troubleshooting Quick Links

| Issue | Solution |
|-------|----------|
| Installation fails | See QUICKSTART-UNIFIED.md Troubleshooting |
| Build problems | See BUILD-UNIFIED.md Troubleshooting |
| No devices found | See QUICKSTART-UNIFIED.md Troubleshooting |
| Can't launch | Check Python 3.7+: `python --version` |
| Missing modules | Run `pip install -r requirements.txt` |

---

## Platform Support

- ✅ Windows 7+ (32-bit & 64-bit)
- ✅ macOS 10.12+ (Intel & Apple Silicon)
- ✅ Linux (all distributions)

---

## Requirements

- Python 3.7+
- ~50 MB disk space
- Network interface (Ethernet or Wi-Fi)
- Optional: PyInstaller for building

---

## What's New in v2.0.0

✨ Unified launcher GUI
✨ Unified installer for all platforms
✨ Unified build system (one command)
✨ Automatic OS detection
✨ Comprehensive documentation
✨ Centralized configuration

---

## Support Resources

- Installation help: [QUICKSTART-UNIFIED.md](QUICKSTART-UNIFIED.md)
- Build help: [BUILD-UNIFIED.md](BUILD-UNIFIED.md)
- Architecture: [ARCHITECTURE-UNIFIED.md](ARCHITECTURE-UNIFIED.md)
- Migration: [MIGRATION-GUIDE.md](MIGRATION-GUIDE.md)
- Navigation: [INDEX.md](INDEX.md)

---

## Status

✅ Production Ready
✅ Fully Documented
✅ Cross-Platform
✅ Open Source (MIT License)

Version 2.0.0 - Unified Distribution
