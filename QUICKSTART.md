# Quick Start Guide - LAN-WLAN Scanner

**Get up and running in 2 minutes!**

---

## 🎯 For End Users (No Coding)

### Windows Users

1. **Download** the latest `LAN-WLAN-Scanner.exe` from releases
2. **Run** the executable (double-click)
3. **Select** your network interface
4. **Enter** your IP range (e.g., `192.168.1.0/24`) or leave blank for auto-detect
5. **Click** "Start Scan"
6. **View** results in the table
7. **Export** as JSON or CSV if needed

**That's it!** Your network devices are now identified with vendor names.

---

## 🛠️ For Developers (Build from Source)

### Prerequisites
- Python 3.7+
- 5 minutes of time

### Windows Build (2 commands)

```batch
pip install -r requirements.txt
cd build_scripts && build_windows.bat
```

**Result:** `dist/windows/LAN-WLAN-Scanner.exe`

### macOS Build (3 commands)

```bash
pip3 install -r requirements.txt
chmod +x build_scripts/build_macos.sh
./build_scripts/build_macos.sh
```

**Result:** `dist/macos/LAN-WLAN-Scanner.app`

---

## 📖 Run from Source (CLI)

```bash
# Install dependencies
pip install scapy psutil

# Launch GUI
python src/scanner.py --gui

# Or use command-line
python src/scanner.py --range 192.168.1.0/24
python src/scanner.py --range 192.168.1.0/24 --csv results.csv
python src/scanner.py --no-dns  # Skip hostname lookup (faster)
```

---

## 📊 What You'll Get

```
IP                MAC                 Vendor (OEM)          Hostname
192.168.1.1       00:1a:2b:3c:4d:5e   Apple Inc.            router.local
192.168.1.100     08:00:27:1a:2b:3c   QEMU Virtual Mach.    ubuntu-vm
192.168.1.150     b8:27:eb:ab:cd:ef   Raspberry Pi Found.   raspberrypi
```

Plus optional **JSON** and **CSV** exports.

---

## ❓ Frequently Asked Questions

**Q: Do I need administrator privileges?**  
A: Scapy method prefers admin. Use `--no-scapy` flag for fallback (no admin needed).

**Q: What's my IP range?**  
A: 
- Home WiFi: Usually `192.168.1.0/24` or `192.168.0.0/24`
- Work network: Ask IT, or look at router gateway
- Auto-detect: Leave blank in GUI or use auto-detect in CLI

**Q: How long does a scan take?**  
A: Typically 10-30 seconds per /24 network. Longer if resolving hostnames (`--no-dns` to skip).

**Q: What if no devices are found?**  
A: 
1. Verify IP range is correct (`ping` the gateway first)
2. Try `--no-dns` (skip hostname resolution)
3. Try `--no-scapy` (use fallback method)
4. Check firewall isn't blocking ICMP/ARP

**Q: Is this safe?**  
A: Yes! Local scanning only. No data sent externally. Only your computer stores results.

---

## 🚀 Next Steps

1. **For Users:** Read [INSTALL.md](INSTALL.md) for full usage guide
2. **For Developers:** Read [BUILD.md](BUILD.md) for build details
3. **For Source:** Check [src/scanner.py](src/scanner.py) (well-commented code)

---

## 📂 Find Your Files

After building:

**Windows:**
```
dist/windows/LAN-WLAN-Scanner.exe          (← Run this)
```

**macOS:**
```
dist/macos/LAN-WLAN-Scanner.app            (← Double-click or `open` this)
dist/macos/LAN-WLAN-Scanner.dmg            (← Distribute this)
```

---

## 💡 Pro Tips

1. **Speed up scans:** Use `--no-dns` flag to skip hostname lookup
2. **Save results:** Export to CSV for spreadsheet analysis
3. **Large networks:** Use `--max-hosts 500` to limit scope
4. **Interface selection:** Useful for multi-homed systems
5. **Scripting:** CLI mode works great in automation scripts

---

## 🆘 Troubleshooting

| Problem | Solution |
|---------|----------|
| "Permission denied" | Run as Administrator (Windows) or use `sudo` (Mac) |
| No devices found | Check IP range, try `--no-scapy` |
| Slow scan | Use `--no-dns` flag |
| Can't run executable | Right-click → Properties → Compatibility (Windows) |
| macOS won't open app | `sudo xattr -rd com.apple.quarantine /Applications/LAN-WLAN-Scanner.app` |

---

## 📞 Need Help?

1. Check the [INSTALL.md](INSTALL.md#troubleshooting) troubleshooting section
2. Review example commands above
3. Run `python src/scanner.py --help` for all options

---

**Happy scanning! 🎉**

For detailed documentation, see [README.md](README.md)
