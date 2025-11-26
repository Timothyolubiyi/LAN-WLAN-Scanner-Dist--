#!/usr/bin/env python3
"""
LAN-WLAN MAC Scanner - Standalone Distributable Version
Advanced network discovery tool with OUI vendor lookup, hostname resolution, and GUI/CLI modes.
Built for Windows and macOS distribution.
"""

import sys
import os
import subprocess
import re
import socket
import platform
import ipaddress
import argparse
import json
import csv
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path
from urllib.request import urlopen
from urllib.error import URLError
import threading

# Optional GUI import (Tkinter is in stdlib)
try:
    import tkinter as tk
    from tkinter import ttk, messagebox, filedialog
    GUI_AVAILABLE = True
except Exception:
    GUI_AVAILABLE = False

# Optional scapy import
try:
    from scapy.all import arping, conf  # type: ignore
    SCAPY_AVAILABLE = True
except Exception:
    SCAPY_AVAILABLE = False

# Optional psutil import for interface enumeration
try:
    import psutil
    PSUTIL_AVAILABLE = True
except Exception:
    PSUTIL_AVAILABLE = False

# ---------- Configuration ----------
APP_NAME = "LAN-WLAN Scanner"
APP_VERSION = "2.0.0"
OUI_CACHE_FILE = Path.home() / ".cache" / "lan-scanner-oui.txt"
OUI_URL = "http://standards-oui.ieee.org/oui/oui.txt"

# ---------- OUI Database management ----------

def ensure_oui_database():
    """Download and cache OUI database if not present."""
    OUI_CACHE_FILE.parent.mkdir(parents=True, exist_ok=True)
    if OUI_CACHE_FILE.exists():
        return OUI_CACHE_FILE
    
    print("Downloading OUI database from IEEE (first run only)...")
    try:
        response = urlopen(OUI_URL, timeout=10)
        content = response.read().decode('utf-8', errors='ignore')
        with open(OUI_CACHE_FILE, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"✓ OUI database cached successfully")
        return OUI_CACHE_FILE
    except (URLError, Exception) as e:
        print(f"⚠ Warning: Could not download OUI database: {e}")
        return None

def load_oui_database():
    """Load OUI database and return dict of MAC prefix -> vendor."""
    oui_file = ensure_oui_database()
    if not oui_file or not oui_file.exists():
        return {}
    
    oui_dict = {}
    try:
        with open(oui_file, 'r', encoding='utf-8', errors='ignore') as f:
            for line in f:
                line = line.strip()
                if re.match(r'^[0-9A-F]{6}\s+\(hex\)', line):
                    parts = line.split('\t', 1)
                    if len(parts) == 2:
                        mac_prefix = parts[0].split()[0].lower()
                        vendor = parts[1].strip()
                        oui_dict[mac_prefix] = vendor
    except Exception as e:
        print(f"⚠ Error loading OUI database: {e}")
    return oui_dict

def lookup_vendor(mac_address, oui_dict):
    """Lookup vendor for a MAC address using OUI database."""
    if not oui_dict:
        return "Unknown"
    mac_clean = mac_address.replace(':', '').replace('-', '').lower()[:6]
    return oui_dict.get(mac_clean, "Unknown")

# ---------- Hostname resolution ----------

def resolve_hostname(ip_str, timeout=1):
    """Attempt reverse DNS lookup for IP."""
    try:
        hostname, _, _ = socket.gethostbyaddr(ip_str)
        return hostname
    except (socket.herror, socket.timeout, Exception):
        return None

def resolve_hostnames_concurrent(ips, max_workers=50):
    """Resolve hostnames for multiple IPs concurrently."""
    hostnames = {}
    with ThreadPoolExecutor(max_workers=min(max_workers, len(ips))) as ex:
        futures = {ex.submit(resolve_hostname, ip): ip for ip in ips}
        for fut in as_completed(futures):
            ip = futures[fut]
            try:
                hostname = fut.result()
                if hostname:
                    hostnames[ip] = hostname
            except Exception:
                pass
    return hostnames

def is_private_ip(ip_str):
    """Check if IP is in a private range."""
    try:
        ip = ipaddress.ip_address(ip_str)
        return ip.is_private
    except Exception:
        return False

def get_local_ip():
    """Get the primary local IP by opening a UDP socket."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        try:
            return socket.gethostbyname(socket.gethostname())
        except Exception:
            return None

def enumerate_interfaces():
    """Return list of (name, ip) tuples if possible."""
    result = []
    if PSUTIL_AVAILABLE:
        try:
            addrs = psutil.net_if_addrs()
            for ifname, addr_list in addrs.items():
                for addr in addr_list:
                    if addr.family == socket.AF_INET:
                        result.append((ifname, addr.address))
            primary = get_local_ip()
            if primary and not any(ip == primary for (_, ip) in result):
                result.insert(0, ("detected", primary))
        except Exception:
            pass
    else:
        primary = get_local_ip()
        if primary:
            result.append(("detected", primary))
    return result

def parse_range(range_str, fallback_network=None):
    """
    Parse IP range: CIDR (192.168.1.0/24), single IP, or start-end (10-50)
    Returns ipaddress.IPv4Network or list of IP strings.
    """
    if not range_str:
        return fallback_network
    range_str = range_str.strip()
    try:
        if '/' in range_str:
            net = ipaddress.ip_network(range_str, strict=False)
            return net
        else:
            if '-' in range_str:
                start, end = range_str.split('-', 1)
                start_ip = ipaddress.ip_address(start.strip())
                end_ip = ipaddress.ip_address(end.strip())
                ips = []
                cur = int(start_ip)
                while cur <= int(end_ip):
                    ips.append(str(ipaddress.ip_address(cur)))
                    cur += 1
                return ips
            else:
                ip = ipaddress.ip_address(range_str)
                return ipaddress.ip_network(str(ip) + '/32', strict=False)
    except Exception as e:
        raise ValueError(f"Invalid range format: {e}")

def guess_network_from_ip(ip_str):
    """Guess network using /24 if no better info."""
    if not ip_str:
        return None
    try:
        return ipaddress.ip_network(ip_str + '/24', strict=False)
    except Exception:
        return None

# ---------- Scanning methods ----------

def scapy_scan(network, timeout=2):
    """Perform ARP scan with scapy. Returns list of (ip, mac)."""
    conf.verb = 0
    results = []
    try:
        answered, _ = arping(str(network), timeout=timeout)
    except Exception:
        return []
    for snd, rcv in answered:
        ip = rcv.psrc
        mac = rcv.hwsrc
        results.append((ip, mac.lower()))
    return results

def ping(ip_str, timeout=1000):
    """Cross-platform ping."""
    system = platform.system()
    if system == "Windows":
        cmd = ["ping", "-n", "1", "-w", str(timeout), ip_str]
    elif system == "Darwin":
        cmd = ["ping", "-c", "1", "-W", str(int(timeout/1000)), ip_str]
    else:
        cmd = ["ping", "-c", "1", "-W", str(int((timeout+999)//1000)), ip_str]
    try:
        subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True, timeout=timeout/1000+1)
        return True
    except Exception:
        return False

def populate_arp_table_for_ips(ip_list, max_workers=100):
    """Ping each IP concurrently to populate ARP table."""
    if not ip_list:
        return []
    results = []
    with ThreadPoolExecutor(max_workers=min(max_workers, len(ip_list))) as ex:
        futures = {ex.submit(ping, ip): ip for ip in ip_list}
        for fut in as_completed(futures):
            ip = futures[fut]
            try:
                ok = fut.result()
                results.append((ip, ok))
            except Exception:
                results.append((ip, False))
    return results

def parse_arp_table():
    """Parse OS ARP table and return list of (ip, mac)."""
    system = platform.system()
    entries = []
    try:
        if system == "Windows":
            out = subprocess.check_output(["arp", "-a"], universal_newlines=True)
            for line in out.splitlines():
                m = re.search(r"(\d+\.\d+\.\d+\.\d+)\s+([0-9a-fA-F-]{17}|[0-9a-fA-F-]{14})", line)
                if m:
                    ip = m.group(1)
                    mac = m.group(2).replace('-', ':').lower()
                    entries.append((ip, mac))
        else:
            try:
                out = subprocess.check_output(["ip", "neigh"], universal_newlines=True)
                for line in out.splitlines():
                    m = re.search(r"(\d+\.\d+\.\d+\.\d+).*lladdr\s+([0-9a-fA-F:]{17})", line)
                    if m:
                        ip = m.group(1)
                        mac = m.group(2).lower()
                        entries.append((ip, mac))
            except (subprocess.CalledProcessError, FileNotFoundError):
                out = subprocess.check_output(["arp", "-a"], universal_newlines=True)
                for line in out.splitlines():
                    m = re.search(r"\(?(\d+\.\d+\.\d+\.\d+)\)?\s+.*\s+at\s+([0-9a-fA-F:]{1,17})", line)
                    if m:
                        ip = m.group(1)
                        mac = m.group(2).lower()
                        entries.append((ip, mac))
    except Exception:
        pass
    
    seen = {}
    for ip, mac in entries:
        if mac in ("<incomplete>", "ff:ff:ff:ff:ff:ff"):
            continue
        seen[ip] = mac
    return list(seen.items())

# ---------- Main scanner function ----------

def scan_network(range_or_net=None, interface=None, prefer_scapy=True, max_hosts_limit=1024, resolve_hostnames=True):
    """
    Scan network and return enriched results.
    Returns list of dicts: {ip, mac, vendor, hostname, ip_type, private}
    """
    local_ip = get_local_ip()
    if not local_ip and range_or_net is None:
        raise RuntimeError("Cannot determine local IP and no range was provided.")

    oui_dict = load_oui_database()

    if range_or_net is None:
        net = guess_network_from_ip(local_ip)
    else:
        net = range_or_net

    raw_results = []

    use_scapy = SCAPY_AVAILABLE and prefer_scapy
    if use_scapy:
        try:
            print("→ Attempting scapy ARP scan (recommended)...")
            scapy_results = scapy_scan(net)
            if scapy_results:
                raw_results = list({ip: mac for ip, mac in scapy_results}.items())
            else:
                print("  (Scapy scan returned no results, falling back)")
        except Exception as e:
            print(f"  (Scapy error: {e}, using fallback)")

    if not raw_results:
        print("→ Using ping sweep + ARP table parsing...")
        ip_list = []
        if isinstance(net, list):
            ip_list = net
        elif isinstance(net, ipaddress._BaseNetwork):
            hosts = list(net.hosts())
            if len(hosts) > max_hosts_limit:
                print(f"  (Limiting {len(hosts)} hosts to {max_hosts_limit} for safety)")
                hosts = hosts[:max_hosts_limit]
            ip_list = [str(h) for h in hosts]
        else:
            try:
                ip_list = [str(ip) for ip in net.hosts()]
            except Exception:
                ip_list = [str(net)]

        populate_arp_table_for_ips(ip_list)
        arp_entries = parse_arp_table()
        
        if ip_list:
            arp_filtered = [(ip, mac) for ip, mac in arp_entries if ip in set(ip_list)]
        else:
            arp_filtered = arp_entries

        seen = {}
        for ip, mac in arp_filtered:
            seen[ip] = mac
        raw_results = sorted(list(seen.items()), key=lambda x: ipaddress.ip_address(x[0]))

    print("→ Enriching results with vendor and hostname information...")
    ips = [ip for ip, _ in raw_results]
    hostnames = resolve_hostnames_concurrent(ips) if resolve_hostnames else {}

    enriched = []
    for ip, mac in raw_results:
        vendor = lookup_vendor(mac, oui_dict)
        hostname = hostnames.get(ip, "")
        is_private = is_private_ip(ip)
        ip_type = "Private" if is_private else "Public"
        
        enriched.append({
            "ip": ip,
            "mac": mac,
            "vendor": vendor,
            "hostname": hostname,
            "ip_type": ip_type,
            "private": is_private
        })

    return enriched

# ---------- Export helpers ----------

def export_json(results, outfile):
    data = [{
        "ip": entry["ip"],
        "mac": entry["mac"],
        "vendor": entry["vendor"],
        "hostname": entry["hostname"],
        "ip_type": entry["ip_type"]
    } for entry in results]
    
    with open(outfile, "w", encoding="utf-8") as f:
        json.dump({
            "app": APP_NAME,
            "version": APP_VERSION,
            "scanned_at": datetime.utcnow().isoformat() + "Z",
            "total_devices": len(results),
            "results": data
        }, f, indent=2)
    print(f"✓ Exported {len(results)} entries to JSON: {outfile}")

def export_csv(results, outfile):
    with open(outfile, "w", newline='', encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["IP", "MAC", "Vendor (OEM)", "Hostname", "IP Type"])
        for entry in results:
            writer.writerow([entry["ip"], entry["mac"], entry["vendor"], entry["hostname"], entry["ip_type"]])
    print(f"✓ Exported {len(results)} entries to CSV: {outfile}")

# ---------- CLI Mode ----------

def cli_main(args):
    print(f"\n{APP_NAME} v{APP_VERSION}\n")
    
    fallback_net = None
    local_ip = get_local_ip()
    if local_ip:
        fallback_net = guess_network_from_ip(local_ip)

    try:
        range_parsed = parse_range(args.range, fallback_network=fallback_net) if args.range else fallback_net
    except ValueError as e:
        print(f"✗ Error parsing range: {e}")
        sys.exit(1)

    if args.interface:
        interfaces = enumerate_interfaces()
        if interfaces:
            if not any(args.interface == name or args.interface == ip for (name, ip) in interfaces):
                print(f"⚠ Interface '{args.interface}' not found in detected: {interfaces}")

    try:
        results = scan_network(
            range_parsed,
            interface=args.interface,
            prefer_scapy=not args.no_scapy,
            max_hosts_limit=args.max_hosts,
            resolve_hostnames=not args.no_dns
        )
    except Exception as e:
        print(f"✗ Scan failed: {e}")
        sys.exit(1)

    if not results:
        print("⚠ No devices discovered.")
    else:
        print("\n" + "="*130)
        print("{:<16}  {:<18}  {:<35}  {:<30}  {}".format("IP", "MAC", "Vendor (OEM)", "Hostname", "Type"))
        print("="*130)
        for entry in results:
            hostname = entry["hostname"][:28] if entry["hostname"] else "(none)"
            vendor = entry["vendor"][:33]
            print("{:<16}  {:<18}  {:<35}  {:<30}  {}".format(
                entry["ip"],
                entry["mac"],
                vendor,
                hostname,
                entry["ip_type"]
            ))
        print("="*130)
        print(f"\n✓ Total devices found: {len(results)}\n")

    if args.json:
        export_json(results, args.json)
    if args.csv:
        export_csv(results, args.csv)

# ---------- GUI Mode ----------

class ScannerGUI(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title(f"{APP_NAME} v{APP_VERSION}")
        self.geometry("1300x700")
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        
        # Style
        style = ttk.Style()
        if platform.system() == "Darwin":
            style.theme_use("aqua")

        # Top options frame
        opt_frame = ttk.LabelFrame(self, text="Scan Options", padding=10)
        opt_frame.pack(fill="x", padx=10, pady=10)

        ttk.Label(opt_frame, text="Interface:").grid(row=0, column=0, sticky="w")
        self.iface_var = tk.StringVar()
        iface_combo = ttk.Combobox(opt_frame, textvariable=self.iface_var, width=35)
        iface_combo.grid(row=0, column=1, sticky="w", padx=10)
        ifaces = enumerate_interfaces()
        iface_combo['values'] = [f"{n} ({ip})" for n, ip in ifaces] if ifaces else []
        if ifaces:
            iface_combo.current(0)

        ttk.Label(opt_frame, text="Range (CIDR/start-end):").grid(row=1, column=0, sticky="w")
        self.range_var = tk.StringVar()
        ttk.Entry(opt_frame, textvariable=self.range_var, width=40).grid(row=1, column=1, sticky="w", padx=10)

        self.resolve_dns_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(opt_frame, text="Resolve Hostnames", variable=self.resolve_dns_var).grid(row=0, column=2, padx=10)

        self.scan_btn = ttk.Button(opt_frame, text="Start Scan", command=self.start_scan)
        self.scan_btn.grid(row=0, column=3, rowspan=2, padx=10, sticky="ew")

        # Status
        self.status_var = tk.StringVar(value="Ready")
        status_frame = ttk.Frame(self)
        status_frame.pack(fill="x", padx=10)
        ttk.Label(status_frame, textvariable=self.status_var, foreground="blue").pack(anchor="w")

        # Results treeview
        tree_frame = ttk.LabelFrame(self, text="Discovered Devices", padding=5)
        tree_frame.pack(fill="both", expand=True, padx=10, pady=10)

        self.tree = ttk.Treeview(tree_frame, columns=("ip", "mac", "vendor", "hostname", "type"), show="headings", height=15)
        self.tree.heading("ip", text="IP Address")
        self.tree.heading("mac", text="MAC Address")
        self.tree.heading("vendor", text="Vendor (OEM)")
        self.tree.heading("hostname", text="Hostname")
        self.tree.heading("type", text="Type")
        
        self.tree.column("ip", width=120)
        self.tree.column("mac", width=150)
        self.tree.column("vendor", width=280)
        self.tree.column("hostname", width=250)
        self.tree.column("type", width=80)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        self.tree.pack(side="left", fill="both", expand=True)
        scrollbar.pack(side="right", fill="y")

        # Bottom buttons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=10, pady=10)
        ttk.Button(btn_frame, text="Export to JSON", command=self.export_json_gui).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Export to CSV", command=self.export_csv_gui).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Clear Results", command=self.clear_results).pack(side="left", padx=5)
        ttk.Button(btn_frame, text="Quit", command=self.on_close).pack(side="right", padx=5)

        self.results = []

    def set_status(self, text):
        self.status_var.set(text)
        self.update_idletasks()

    def clear_results(self):
        for item in self.tree.get_children():
            self.tree.delete(item)
        self.results = []
        self.set_status("Ready")

    def start_scan(self):
        self.clear_results()
        rng = self.range_var.get().strip()
        iface = None
        if self.iface_var.get():
            selected = self.iface_var.get()
            m = re.search(r"\(([\d\.]+)\)$", selected)
            if m:
                iface = m.group(1)
            else:
                iface = selected.split()[0]

        self.set_status("Parsing range...")
        try:
            fallback = guess_network_from_ip(get_local_ip())
            parsed = parse_range(rng, fallback_network=fallback) if rng else fallback
        except Exception as e:
            messagebox.showerror("Invalid Range", str(e))
            self.set_status("Error parsing range")
            return

        self.set_status("Scanning (this may take a few moments)...")
        self.scan_btn.config(state="disabled")
        
        t = threading.Thread(
            target=self._run_scan_thread,
            args=(parsed, iface, self.resolve_dns_var.get()),
            daemon=True
        )
        t.start()

    def _run_scan_thread(self, parsed, iface, resolve_dns):
        try:
            results = scan_network(parsed, interface=iface, resolve_hostnames=resolve_dns)
            self.results = results
            self._populate_tree(results)
            self.set_status(f"✓ Scan complete: {len(results)} device(s) found")
        except Exception as e:
            messagebox.showerror("Scan Error", str(e))
            self.set_status("✗ Scan failed")
        finally:
            self.scan_btn.config(state="normal")

    def _populate_tree(self, results):
        def _insert():
            for entry in results:
                self.tree.insert("", "end", values=(
                    entry["ip"],
                    entry["mac"],
                    entry["vendor"][:40],
                    entry["hostname"][:40] if entry["hostname"] else "",
                    entry["ip_type"]
                ))
        self.after(0, _insert)

    def export_json_gui(self):
        if not self.results:
            messagebox.showinfo("No Data", "No scan results to export.")
            return
        f = filedialog.asksaveasfilename(defaultextension=".json", filetypes=[("JSON files", "*.json")])
        if f:
            try:
                export_json(self.results, f)
                messagebox.showinfo("Success", f"Exported {len(self.results)} devices to:\n{f}")
            except Exception as e:
                messagebox.showerror("Export Error", str(e))

    def export_csv_gui(self):
        if not self.results:
            messagebox.showinfo("No Data", "No scan results to export.")
            return
        f = filedialog.asksaveasfilename(defaultextension=".csv", filetypes=[("CSV files", "*.csv")])
        if f:
            try:
                export_csv(self.results, f)
                messagebox.showinfo("Success", f"Exported {len(self.results)} devices to:\n{f}")
            except Exception as e:
                messagebox.showerror("Export Error", str(e))

    def on_close(self):
        self.destroy()

# ---------- Main Entry Point ----------

def main():
    parser = argparse.ArgumentParser(
        description=f"{APP_NAME} v{APP_VERSION} — Advanced network discovery with OEM vendor lookup",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python scanner.py --gui                                    # Launch GUI
  python scanner.py --range 192.168.1.0/24                  # Scan CIDR
  python scanner.py --range 192.168.1.10-192.168.1.50       # Scan IP range
  python scanner.py --no-dns --csv results.csv               # Skip DNS, export CSV
        """
    )
    parser.add_argument("--range", "-r", help="IP range (CIDR like 192.168.1.0/24 or range like 10-50)")
    parser.add_argument("--interface", "-i", help="Network interface name or IP")
    parser.add_argument("--json", help="Export results to JSON file")
    parser.add_argument("--csv", help="Export results to CSV file")
    parser.add_argument("--gui", action="store_true", help="Launch Tkinter GUI mode")
    parser.add_argument("--no-scapy", action="store_true", help="Skip scapy (use ping fallback only)")
    parser.add_argument("--no-dns", action="store_true", help="Skip hostname resolution (faster)")
    parser.add_argument("--max-hosts", type=int, default=1024, help="Max hosts to scan (default 1024)")
    args = parser.parse_args()

    if args.gui:
        if not GUI_AVAILABLE:
            print("✗ GUI modules not available. Tkinter not found.")
            sys.exit(1)
        app = ScannerGUI()
        app.mainloop()
    else:
        cli_main(args)

if __name__ == "__main__":
    main()
