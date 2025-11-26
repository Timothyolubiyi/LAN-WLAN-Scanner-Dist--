# LAN-WLAN Scanner - Distributable Package

Professional network discovery tool for Windows and macOS. Identify all devices on your network with OEM vendor info, hostnames, and more.

![Version](https://img.shields.io/badge/version-2.0.0-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Python](https://img.shields.io/badge/python-3.7+-blue)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS-lightgrey)

---

## 📋 Overview

This folder contains a **complete, production-ready distributable package** of the LAN-WLAN Scanner converted from the original `python-MAC_ID-scanner` repository.

It includes:
- ✅ Standalone executables for **Windows** and **macOS**
- ✅ Source code ready for customization
- ✅ Automated build scripts
- ✅ Comprehensive documentation
- ✅ Support for GUI and CLI modes
- ✅ OEM vendor lookup via IEEE OUI database
- ✅ Hostname resolution
- ✅ JSON and CSV export

---

## 🚀 Quick Start

### For End Users

**Windows:**
1. Download `LAN-WLAN-Scanner.exe` from releases
2. Double-click to launch GUI or use CLI

**macOS:**
1. Download `LAN-WLAN-Scanner.dmg` from releases
2. Drag app to Applications folder
3. Double-click to launch

### For Developers

```bash
# Build Windows executable
cd build_scripts && build_windows.bat

# Build macOS app
chmod +x build_scripts/*.sh && ./build_scripts/build_macos.sh
```

---

## 📂 Folder Structure

```
LAN-WLAN-Scanner-Dist/
│
├── src/
│   └── scanner.py                    # Main source code (all features)
│
├── build_scripts/
│   ├── build_windows.bat             # Windows build automation
│   ├── build_macos.sh                # macOS app build
│   └── create_dmg.sh                 # DMG installer creation
│
├── dist/                             # Build output (after running build scripts)
│   ├── windows/
│   │   └── LAN-WLAN-Scanner.exe      # Windows executable
│   └── macos/
│       ├── LAN-WLAN-Scanner.app      # macOS app bundle
│       └── LAN-WLAN-Scanner.dmg      # DMG installer (optional)
│
├── installer/                        # Installer resources (if needed)
│
├── scanner-windows.spec              # PyInstaller Windows config
├── scanner-macos.spec                # PyInstaller macOS config
│
├── requirements.txt                  # Build dependencies
├── INSTALL.md                        # Detailed install & usage guide
├── BUILD.md                          # Build instructions for developers
└── README.md                         # This file
```

---

## ✨ Key Features

### Scanning
- **ARP-based scanning** (fast, via Scapy if available)
- **Ping-sweep fallback** (works without admin privileges)
- **Cross-platform** - Same codebase for Windows and macOS
- **Configurable limits** - Handle small to large networks

### Identification
- **OEM Vendor Lookup** - Know exactly what devices are on your network
- **Hostname Resolution** - Multi-threaded reverse DNS lookups
- **IP Classification** - Private vs. Public address detection
- **MAC Address Parsing** - Full MAC to IP mapping

### Interface
- **GUI Mode** (Tkinter) - Point-and-click interface
- **CLI Mode** - Powerful command-line tools for automation
- **Real-time Progress** - Visual feedback during scans
- **Export Options** - JSON and CSV formats

---

## 🔧 Building Executables

### Prerequisites
- Python 3.7 or later
- PyInstaller: `pip install PyInstaller`

### Windows Build
```batch
cd build_scripts
build_windows.bat
```
Creates: `../dist/windows/LAN-WLAN-Scanner.exe`

### macOS Build
```bash
chmod +x build_scripts/build_macos.sh
./build_scripts/build_macos.sh
```
Creates: `../dist/macos/LAN-WLAN-Scanner.app`

#### Create macOS Installer (DMG)
```bash
chmod +x build_scripts/create_dmg.sh
./build_scripts/create_dmg.sh
```
Creates: `../dist/macos/LAN-WLAN-Scanner.dmg`

---

## 💻 Usage

### GUI Mode (Recommended for Users)

Run the executable:
- **Windows:** Double-click `LAN-WLAN-Scanner.exe`
- **macOS:** Double-click the app or `open LAN-WLAN-Scanner.app`

Features:
- Select network interface
- Enter IP range (CIDR or start-end notation)
- Toggle hostname resolution
- View results in real-time table
- Export to JSON or CSV with one click

### CLI Mode (Advanced Users & Automation)

```bash
# Auto-detect local network
python src/scanner.py

# Scan specific range
python src/scanner.py --range 192.168.1.0/24

# IP range notation
python src/scanner.py --range 192.168.1.10-192.168.1.50

# Skip hostname lookup (faster)
python src/scanner.py --no-dns

# Export results
python src/scanner.py --range 192.168.1.0/24 --json results.json --csv results.csv

# Use specific interface
python src/scanner.py --interface eth0

# Limit hosts for large networks
python src/scanner.py --range 192.168.0.0/16 --max-hosts 500

# Get help
python src/scanner.py --help
```

---

## 📊 Output Examples

### CLI Table
```
IP                MAC                 Vendor (OEM)               Hostname
192.168.1.1       00:1a:2b:3c:4d:5e   Apple Inc.                 router.local
192.168.1.100     08:00:27:1a:2b:3c   QEMU Virtual Machine       ubuntu-vm
192.168.1.150     b8:27:eb:ab:cd:ef   Raspberry Pi Foundation    raspberrypi
```

### JSON Export
```json
{
  "app": "LAN-WLAN Scanner",
  "version": "2.0.0",
  "scanned_at": "2025-01-15T10:30:45Z",
  "total_devices": 3,
  "results": [
    {
      "ip": "192.168.1.1",
      "mac": "00:1a:2b:3c:4d:5e",
      "vendor": "Apple Inc.",
      "hostname": "router.local",
      "ip_type": "Private"
    }
  ]
}
```

### CSV Export
```csv
IP,MAC,Vendor (OEM),Hostname,IP Type
192.168.1.1,00:1a:2b:3c:4d:5e,Apple Inc.,router.local,Private
```

---

## 🔒 Security Notes

- **No external data transmission** - All scanning stays local
- **No root required** (fallback mode) - Works without admin privileges
- **Authorization check** - You are responsible for scanning only authorized networks
- **OUI database** - Downloaded once and cached locally

⚠️ **Warning:** Always obtain permission before scanning any network you do not own.

---

## 📖 Documentation

- **[INSTALL.md](INSTALL.md)** - Complete installation and usage guide
- **[BUILD.md](BUILD.md)** - Developer build instructions
- **[src/scanner.py](src/scanner.py)** - Well-commented source code

---

## 🐛 Troubleshooting

### "Permission denied" on execution
**Windows:** Right-click executable → Run as Administrator  
**macOS:** `chmod +x scanner.py` or use `sudo`

### macOS: "App is damaged" error
```bash
xattr -rd com.apple.quarantine /path/to/app
```

### No devices found
1. Verify IP range is correct for your network
2. Try with `--no-dns` flag for faster scanning
3. Check network connectivity first
4. Use `--no-scapy` to force fallback method

### OUI database fails to download
- Check internet connection
- Manually download from: http://standards-oui.ieee.org/oui/oui.txt
- Place in: `~/.cache/lan-scanner-oui.txt`

For more help, see [INSTALL.md](INSTALL.md#troubleshooting)

---

## 🔄 Version History

### v2.0.0 (January 2025)
- Enhanced GUI with better layout and status bar
- Improved vendor database handling
- Platform-specific build scripts
- Comprehensive documentation
- Standalone executables for distribution

### v1.0.0 (December 2024)
- Initial release with CLI and GUI
- Basic OUI vendor lookup
- ARP and ping-sweep scanning

---

## 📦 Distribution

### Creating Release Packages

**Windows:**
```batch
# Build and compress
build_scripts\build_windows.bat
cd dist\windows
tar.exe -a -c -f LAN-WLAN-Scanner-2.0.0-windows.zip LAN-WLAN-Scanner.exe
```

**macOS:**
```bash
./build_scripts/build_macos.sh
./build_scripts/create_dmg.sh
# dist/macos/LAN-WLAN-Scanner.dmg is ready to distribute
```

### Signing & Notarization (macOS)

For production distribution, sign the app:
```bash
codesign --deep --force --verify --verbose \
    --sign "Developer ID Application: Your Name" \
    dist/macos/LAN-WLAN-Scanner.app
```

---

## 🤝 Contributing

To enhance the scanner:

1. Modify `src/scanner.py`
2. Test with: `python src/scanner.py --gui`
3. Rebuild executables
4. Update version in code and documentation
5. Submit changes

---

## ⚖️ License

MIT License - See LICENSE file for full text

---

## 📞 Support

### Getting Help
- Check [INSTALL.md](INSTALL.md) for usage guide
- Review [BUILD.md](BUILD.md) for build issues
- Check source code comments in `src/scanner.py`

### System Requirements
- **Windows:** 7 SP1 or later
- **macOS:** 10.12 (Sierra) or later
- **Python:** 3.7+ (for building from source)

### Known Limitations
- ARP scanning only works on local networks (not across VPN/internet)
- Some firewalled devices may not respond to pings
- Hostname resolution requires reverse DNS availability
- Large networks (>1000 hosts) may take several minutes

---

## 🎯 Use Cases

- **Home Network Admin** - Identify all devices on your WiFi
- **Office IT** - Quick network inventory without heavy tools
- **Network Troubleshooting** - Find rogue devices or unexpected connections
- **Device Discovery** - Locate printers, servers, IoT devices
- **Network Audit** - Export scan results for documentation

---

## 📊 Feature Comparison

| Feature | GUI | CLI | Scapy | Fallback |
|---------|-----|-----|-------|----------|
| Visual Interface | ✅ | ❌ | - | - |
| Command-line | ❌ | ✅ | - | - |
| Fast ARP scan | - | - | ✅ | ❌ |
| No admin needed | - | - | ❌ | ✅ |
| Hostname lookup | ✅ | ✅ | ✅ | ✅ |
| OUI vendor lookup | ✅ | ✅ | ✅ | ✅ |
| JSON export | ✅ | ✅ | ✅ | ✅ |
| CSV export | ✅ | ✅ | ✅ | ✅ |
| Range input | ✅ | ✅ | ✅ | ✅ |

---

**Ready to scan? Download `LAN-WLAN-Scanner.exe` (Windows) or `LAN-WLAN-Scanner.dmg` (macOS) from releases!**

For detailed setup, see [INSTALL.md](INSTALL.md)
