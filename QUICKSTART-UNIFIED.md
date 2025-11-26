# Quick Start Guide - Unified Installation (2 Minutes)

## Three Steps to Run

### Step 1: Install the Application (30 seconds)
```bash
python install.py install
```

That's it! The installer automatically:
- Detects your operating system
- Installs to the correct location
- Creates shortcuts
- Sets up file associations

### Step 2: Launch the Application (10 seconds)
```bash
python launcher.py
```
Or find the application shortcut on your desktop/menu.

### Step 3: Start Scanning (60 seconds)
1. Click **Launch Application** button
2. Select your network interface
3. Click **Start Scan**
4. Results appear in real-time

---

## What Gets Installed?

### On Windows
```
C:\Program Files\LAN-WLAN-Scanner\
├── LAN-WLAN-Scanner.exe
├── launcher.py
└── scanner.py
```
Plus desktop shortcut and Start Menu entry.

### On macOS
```
/Applications/LAN-WLAN-Scanner.app
```
Appears in Launchpad and Dock.

### On Linux
```
~/.local/share/LAN-WLAN-Scanner/
├── launcher.py
└── scanner.py
```
Plus desktop entry in applications menu.

---

## Basic Commands

### GUI Mode (Recommended for most users)
```bash
# Run from launcher
python launcher.py

# Or run scanner directly
python src/scanner.py --gui
```

### CLI Mode (For scripting/automation)
```bash
# Basic scan
python src/scanner.py --cli

# With specific interface
python src/scanner.py --cli --interface eth0

# Export to JSON
python src/scanner.py --cli --output results.json

# Verbose output
python src/scanner.py --cli --verbose
```

---

## System Requirements

✅ **Python 3.7+** (Check: `python --version`)
✅ **Network connection** (Ethernet or Wi-Fi)
✅ **50 MB disk space**

### First Time Setup
If Python modules are missing, they install automatically:
```bash
# Install dependencies
pip install -r requirements.txt
```

---

## Common Tasks

### Scan Your Network
1. Launch application: `python launcher.py`
2. Click **Launch Application**
3. Application opens in GUI
4. Select network interface
5. Click **Start Scan**

### Export Scan Results
```bash
python src/scanner.py --cli --output results.json
```
Results are saved as JSON file with IP, MAC, and OEM info.

### Scan Specific Interface
```bash
python src/scanner.py --cli --interface eth0
```

### Check Installation
```bash
# Launch settings dialog
python launcher.py
# Check "Status" for installation info
```

### Uninstall Application
```bash
python install.py uninstall
```

---

## Troubleshooting

### "Python not found"
- Install Python 3.7+ from python.org
- On Windows: Add Python to PATH during installation
- On macOS: Use `python3` instead of `python`
- On Linux: `sudo apt install python3`

### "Permission denied"
**Windows**: Run Command Prompt as Administrator
**macOS/Linux**: Use `sudo python install.py install`

### "No devices found"
- Run with admin/sudo privileges
- Check network is connected
- Try different network interface
- Check firewall settings

### "Module not found"
```bash
pip install -r requirements.txt
```

---

## Next Steps

✅ Already Installed? → [Run Application](#basic-commands)
📚 Want Details? → See [INSTALL.md](INSTALL.md)
🔨 Want to Build? → See [BUILD.md](BUILD.md)
❓ Need Help? → Check [INSTALL.md](INSTALL.md) Troubleshooting

---

## Summary

| Step | Command | What It Does |
|------|---------|--------------|
| **Install** | `python install.py install` | Sets up application |
| **Launch** | `python launcher.py` | Opens launcher UI |
| **Scan** | Click "Launch Application" | Runs scanner |
| **Uninstall** | `python install.py uninstall` | Removes application |

**That's it! You're ready to scan networks.** 🎉
