# LAN-WLAN Scanner - Distributable Software Package

Advanced network discovery tool for Windows and macOS. Scan local networks, identify devices, look up OEM vendors, resolve hostnames, and export results.

**Version:** 2.0.0  
**License:** MIT  
**Platform Support:** Windows 7+, macOS 10.12+

---

## Features

✅ **ARP-based network scanning** (Scapy) or ping-sweep fallback  
✅ **OUI vendor lookup** - Automatically identifies device manufacturers (Apple, Cisco, etc.)  
✅ **Hostname resolution** - Multi-threaded reverse DNS lookups  
✅ **Private/Public IP detection** - Classify discovered addresses  
✅ **GUI and CLI modes** - Tkinter-based desktop app and command-line interface  
✅ **Export formats** - JSON and CSV export with full metadata  
✅ **Cross-platform** - Single codebase for Windows and macOS  
✅ **No root/admin required** (fallback mode) - Ping sweep works with standard permissions  

---

## Quick Start

### Windows Users

1. **Download:** Download `LAN-WLAN-Scanner.exe` from the releases page
2. **Run:** Double-click `LAN-WLAN-Scanner.exe`
3. **Use GUI or CLI:**
   - GUI: Application launches with graphical interface
   - CLI: Open Command Prompt and run:
     ```cmd
     LAN-WLAN-Scanner.exe --range 192.168.1.0/24
     ```

### macOS Users

1. **Download:** Download `LAN-WLAN-Scanner.dmg` from the releases page
2. **Install:** Double-click `.dmg` file and drag app to Applications
3. **Run:** Open Applications folder, find "LAN-WLAN Scanner", double-click
4. **Grant Permissions:** macOS may ask for network access — click "Allow"

---

## Build from Source

### Prerequisites

- **Python 3.7+** ([download](https://www.python.org/downloads/))
- **PyInstaller:** `pip install pyinstaller`
- **Optional:** `pip install scapy psutil` for better features

### Windows Build

1. Open Command Prompt, navigate to project folder
2. Run build script:
   ```batch
   cd build_scripts
   build_windows.bat
   ```
3. Executable created in `dist/windows/LAN-WLAN-Scanner.exe`

### macOS Build

1. Open Terminal, navigate to project folder
2. Run build script:
   ```bash
   chmod +x build_scripts/build_macos.sh
   ./build_scripts/build_macos.sh
   ```
3. App bundle created in `dist/macos/LAN-WLAN-Scanner.app`
4. Create DMG installer (optional):
   ```bash
   chmod +x build_scripts/create_dmg.sh
   ./build_scripts/create_dmg.sh
   ```

---

## Usage Guide

### GUI Mode (Default)

1. Select network interface from dropdown
2. Enter IP range:
   - **CIDR:** `192.168.1.0/24`
   - **Range:** `192.168.1.10-192.168.1.50`
   - **Auto-detect:** Leave blank (uses local subnet /24)
3. Check/uncheck "Resolve Hostnames" (unchecked = faster)
4. Click "Start Scan"
5. Export results as JSON or CSV

**Keyboard shortcuts:**
- `Cmd+Q` (macOS) / `Alt+F4` (Windows) - Quit

### CLI Mode

#### Auto-detect and scan local network:
```bash
scanner.py
```

#### Scan specific CIDR:
```bash
scanner.py --range 192.168.1.0/24
```

#### Scan IP range:
```bash
scanner.py --range 192.168.1.10-192.168.1.50
```

#### Skip hostname lookup (faster):
```bash
scanner.py --no-dns
```

#### Export to JSON:
```bash
scanner.py --range 192.168.1.0/24 --json results.json
```

#### Export to CSV:
```bash
scanner.py --range 192.168.1.0/24 --csv results.csv
```

#### Export both formats:
```bash
scanner.py --range 192.168.1.0/24 --json results.json --csv results.csv
```

#### Disable Scapy (use fallback):
```bash
scanner.py --no-scapy
```

#### Limit hosts (for large networks):
```bash
scanner.py --range 192.168.0.0/16 --max-hosts 500
```

#### Use specific interface:
```bash
scanner.py --interface eth0
```

#### Combined example:
```bash
scanner.py --range 10.0.0.0/24 --no-dns --csv office_scan.csv --json office_scan.json
```

---

## Output Formats

### CLI Table Output
```
==================================================================
IP                MAC                 Vendor (OEM)        Hostname
==================================================================
192.168.1.1       00:1a:2b:3c:4d:5e   Apple Inc.          router.local
192.168.1.100     08:00:27:1a:2b:3c   QEMU Virtual Mach.  vm-ubuntu
192.168.1.150     b8:27:eb:ab:cd:ef   Raspberry Pi Foun.  raspberrypi
==================================================================
Total devices found: 3
```

### JSON Export
```json
{
  "app": "LAN-WLAN Scanner",
  "version": "2.0.0",
  "scanned_at": "2025-01-15T10:30:45.123Z",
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
192.168.1.100,08:00:27:1a:2b:3c,QEMU Virtual Mach.,vm-ubuntu,Private
```

---

## How It Works

### Scanning Methods

**1. Scapy ARP Scan (Recommended)**
- Sends ARP requests to IP addresses
- Fastest and most accurate
- May require admin/root privileges on some systems
- Disabled automatically if not available

**2. Ping Sweep + ARP Table Fallback**
- Sends ICMP pings to populate OS ARP cache
- Parses OS ARP table for results
- Works without special privileges
- Slightly slower but more compatible

### OUI Vendor Database
- Auto-downloads IEEE OUI database on first run (~3MB)
- Cached in `~/.cache/lan-scanner-oui.txt`
- Used to identify device manufacturers from MAC addresses

### Hostname Resolution
- Uses reverse DNS lookups (gethostbyaddr)
- Multi-threaded for speed
- Can be disabled with `--no-dns` for faster scans

---

## Troubleshooting

### Issue: "Permission denied" or "Failed to execute"

**Solution:** 
- **Windows:** Right-click `.exe` → Run as Administrator
- **macOS:** System Preferences → Security → Allow app or use `sudo ./scanner.py`

### Issue: No devices discovered

**Solutions:**
1. Verify IP range is correct for your network
2. Check network connectivity: `ping 192.168.1.1`
3. Try with `--no-dns` flag
4. Try with `--no-scapy` flag (force fallback method)
5. For large networks, increase timeout in script

### Issue: Some devices not detected

**Reasons & Solutions:**
- Device is sleeping/offline - Wake it up or retry
- Device has firewall blocking pings - Use Scapy method instead
- ARP table not populated - Wait a moment and rescan
- Network very large - Reduce scan range or use `--max-hosts`

### Issue: macOS says "App is damaged" or "Cannot verify developer"

**Solution:**
```bash
sudo xattr -rd com.apple.quarantine /Applications/LAN-WLAN-Scanner.app
```

Or:
1. System Preferences → Security & Privacy
2. Click "Open Anyway" next to the app

### Issue: Hostname resolution slow

**Solution:** Use `--no-dns` flag to skip:
```bash
scanner.py --no-dns --range 192.168.1.0/24
```

### Issue: OUI database fails to download

**Solution:**
1. Check internet connection
2. Manually download from: http://standards-oui.ieee.org/oui/oui.txt
3. Place in: `~/.cache/lan-scanner-oui.txt`

---

## Platform-Specific Notes

### Windows

- **Requires:** Python 3.7+ or executable standalone
- **Privileges:** Admin for Scapy method, optional for ping fallback
- **Network detection:** Auto-detects via network interfaces
- **Antivirus:** Some antivirus may flag PyInstaller binaries as false positives

### macOS

- **Requires:** macOS 10.12+ (Sierra) or later
- **Privileges:** May request network access permissions
- **Notarization:** Executable built with PyInstaller may trigger Gatekeeper
- **M1/M2 Support:** Build native with `--target-arch arm64` in PyInstaller

### Linux (Bonus)

If running from source on Linux:
```bash
python3 scanner.py --range 192.168.1.0/24
```
(Linux builds not provided, use from source)

---

## Requirements & Dependencies

### Core
- Python 3.7+
- Tkinter (included in most Python distributions)

### Optional (Auto-installed)
- **scapy** - Fast ARP scanning
- **psutil** - Interface enumeration

### Network Requirements
- Local network access (LAN/WLAN)
- Ability to send ARP/ICMP packets
- For OUI lookup: Internet connection (one-time download)

---

## Security & Privacy

⚠️ **Important:**

1. **Permission Required** - Scanning networks may require authorization
2. **Responsible Use** - Always scan only networks you own or have permission to scan
3. **Local Storage** - OUI database stored in user home directory
4. **No External Calls** - Results do not leave your computer
5. **Localhost Scanning** - IP addresses remain private to your device

---

## Advanced Configuration

### Custom OUI Cache Location

Edit source `scanner.py` and change:
```python
OUI_CACHE_FILE = Path.home() / ".cache" / "custom-path" / "oui.txt"
```

### Increase Timeout for Slow Networks

In source, modify ping timeout:
```python
def ping(ip_str, timeout=2000):  # milliseconds
```

### Change CIDR Default

For `/16` instead of `/24`:
```python
def guess_network_from_ip(ip_str):
    return ipaddress.ip_network(ip_str + '/16', strict=False)
```

---

## File Structure

```
LAN-WLAN-Scanner-Dist/
├── src/
│   └── scanner.py              # Main application source
├── build_scripts/
│   ├── build_windows.bat        # Windows build script
│   ├── build_macos.sh           # macOS build script
│   └── create_dmg.sh            # DMG creator (macOS)
├── dist/
│   ├── windows/
│   │   └── LAN-WLAN-Scanner.exe # Windows executable
│   └── macos/
│       ├── LAN-WLAN-Scanner.app # macOS app bundle
│       └── LAN-WLAN-Scanner.dmg # macOS installer (optional)
├── scanner-windows.spec         # PyInstaller Windows spec
├── scanner-macos.spec           # PyInstaller macOS spec
├── requirements.txt             # Python dependencies
└── README.md                    # This file
```

---

## Support

### Common Questions

**Q: Does this require administrator privileges?**  
A: Scapy method requires admin/root. Ping-sweep fallback does not (use `--no-scapy`).

**Q: Can I scan across the internet?**  
A: This tool is designed for local LAN/WLAN. ARP only works on local networks.

**Q: How accurate is the vendor lookup?**  
A: Very accurate for first 3 octets of MAC. Some devices spoof MACs, so results should be verified.

**Q: What's the maximum network size I can scan?**  
A: Default 1024 hosts per scan. Adjust with `--max-hosts` flag. Larger scans take longer.

**Q: Does it work with VPN?**  
A: ARP scanning doesn't work over VPN. CLI mode may work with direct network access.

### Getting Help

1. Check troubleshooting section above
2. Review example commands in Usage Guide
3. Run with `--help` for all options

### Reporting Issues

When reporting issues, include:
- OS and version (Windows 10, macOS 12, etc.)
- Python version (if building from source)
- Command you ran
- Error message (if any)
- Network type (home, office, public WiFi, etc.)

---

## Version History

### v2.0.0 (January 2025)
- ✨ Enhanced GUI with better layout
- ✨ Improved vendor database handling
- 🐛 Fixed hostname resolution on all platforms
- 📦 Standalone executable builds for Windows & macOS
- 📝 Comprehensive documentation

### v1.0.0 (December 2024)
- Initial release with CLI and GUI
- Basic OUI lookup
- Scapy and fallback scanning

---

## License

MIT License - See LICENSE file for details

---

## Credits

- **IEEE OUI Database** - Standards committee for MAC vendor data
- **Scapy** - Packet crafting library
- **PyInstaller** - Executable packaging
- **Python** - Core language and standard libraries

---

**Ready to scan? Start with `LAN-WLAN-Scanner.exe` (Windows) or drag `LAN-WLAN-Scanner.app` to Applications (macOS).**
