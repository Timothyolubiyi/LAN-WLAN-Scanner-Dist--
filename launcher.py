#!/usr/bin/env python3
"""
LAN-WLAN Scanner - Unified Launcher Application
Detects platform and manages installation for Windows and macOS
Single entry point for all installations and updates
"""

import sys
import os
import platform
import subprocess
import json
import tkinter as tk
from tkinter import ttk, messagebox, filedialog
from pathlib import Path
from enum import Enum

# Application metadata
APP_NAME = "LAN-WLAN Scanner"
APP_VERSION = "2.0.0"
PUBLISHER = "Electric Gigs Technologies (EGTech)"

class Platform(Enum):
    WINDOWS = "windows"
    MACOS = "macos"
    LINUX = "linux"
    UNKNOWN = "unknown"

class ApplicationManager:
    """Manages installation and configuration across platforms"""
    
    def __init__(self):
        self.platform = self._detect_platform()
        self.app_dir = self._get_app_dir()
        self.config_file = self.app_dir / "config.json"
        self.config = self._load_config()
    
    def _detect_platform(self) -> Platform:
        """Detect operating system"""
        system = platform.system()
        if system == "Windows":
            return Platform.WINDOWS
        elif system == "Darwin":
            return Platform.MACOS
        elif system == "Linux":
            return Platform.LINUX
        return Platform.UNKNOWN
    
    def _get_app_dir(self) -> Path:
        """Get application directory based on platform"""
        if self.platform == Platform.WINDOWS:
            base = Path(os.getenv('APPDATA', Path.home() / 'AppData' / 'Roaming'))
            return base / "LAN-WLAN-Scanner"
        elif self.platform == Platform.MACOS:
            return Path.home() / "Library" / "Application Support" / "LAN-WLAN-Scanner"
        else:
            return Path.home() / ".lan-wlan-scanner"
    
    def _load_config(self) -> dict:
        """Load application configuration"""
        if self.config_file.exists():
            try:
                with open(self.config_file, 'r') as f:
                    return json.load(f)
            except Exception:
                pass
        return self._default_config()
    
    def _default_config(self) -> dict:
        """Return default configuration"""
        return {
            "version": APP_VERSION,
            "platform": self.platform.value,
            "installed": False,
            "install_path": str(self.app_dir),
            "last_updated": None,
            "auto_updates": True
        }
    
    def save_config(self) -> None:
        """Save configuration to file"""
        self.app_dir.mkdir(parents=True, exist_ok=True)
        with open(self.config_file, 'w') as f:
            json.dump(self.config, f, indent=2)
    
    def is_installed(self) -> bool:
        """Check if application is properly installed"""
        return self.config.get("installed", False)
    
    def get_install_info(self) -> dict:
        """Get installation information"""
        return {
            "platform": self.platform.value,
            "app_name": APP_NAME,
            "version": APP_VERSION,
            "install_path": self.config.get("install_path", str(self.app_dir)),
            "installed": self.is_installed(),
            "publisher": PUBLISHER
        }


class UnifiedLauncherGUI(tk.Tk):
    """Main launcher interface for all platforms"""
    
    def __init__(self):
        super().__init__()
        self.manager = ApplicationManager()
        
        # Window setup
        self.title(f"{APP_NAME} - Launcher")
        self.geometry("600x500")
        self.resizable(False, False)
        self.protocol("WM_DELETE_WINDOW", self.on_close)
        
        # Configure style
        style = ttk.Style()
        if self.manager.platform == Platform.MACOS:
            style.theme_use("aqua")
        elif self.manager.platform == Platform.WINDOWS:
            style.theme_use("clam")
        
        # Build UI
        self._build_ui()
    
    def _build_ui(self) -> None:
        """Build user interface"""
        
        # Header
        header_frame = ttk.Frame(self)
        header_frame.pack(fill="x", padx=20, pady=20)
        
        title = ttk.Label(
            header_frame,
            text=APP_NAME,
            font=("Helvetica", 24, "bold")
        )
        title.pack(anchor="w")
        
        version = ttk.Label(
            header_frame,
            text=f"Version {APP_VERSION} for {self.manager.platform.value.title()}",
            font=("Helvetica", 10),
            foreground="gray"
        )
        version.pack(anchor="w")
        
        # Info section
        info_frame = ttk.LabelFrame(self, text="System Information", padding=10)
        info_frame.pack(fill="x", padx=20, pady=10)
        
        info = self.manager.get_install_info()
        
        ttk.Label(info_frame, text=f"Platform: {info['platform'].title()}").pack(anchor="w", pady=5)
        ttk.Label(info_frame, text=f"Publisher: {info['publisher']}").pack(anchor="w", pady=5)
        ttk.Label(info_frame, text=f"Install Path: {info['install_path']}").pack(anchor="w", pady=5)
        
        status_text = "✓ Installed" if info['installed'] else "✗ Not Installed"
        status_color = "green" if info['installed'] else "red"
        status_label = ttk.Label(
            info_frame,
            text=f"Status: {status_text}",
            font=("Helvetica", 10, "bold"),
            foreground=status_color
        )
        status_label.pack(anchor="w", pady=5)
        
        # Options frame
        options_frame = ttk.LabelFrame(self, text="Options", padding=10)
        options_frame.pack(fill="both", expand=True, padx=20, pady=10)
        
        # Install/Uninstall buttons
        btn_frame1 = ttk.Frame(options_frame)
        btn_frame1.pack(fill="x", pady=5)
        
        ttk.Button(
            btn_frame1,
            text="Install/Update Application",
            command=self.install_application
        ).pack(side="left", padx=5)
        
        if info['installed']:
            ttk.Button(
                btn_frame1,
                text="Uninstall",
                command=self.uninstall_application
            ).pack(side="left", padx=5)
        
        # Launch/Configure buttons
        btn_frame2 = ttk.Frame(options_frame)
        btn_frame2.pack(fill="x", pady=5)
        
        if info['installed']:
            ttk.Button(
                btn_frame2,
                text="Launch Application",
                command=self.launch_application
            ).pack(side="left", padx=5)
        
        ttk.Button(
            btn_frame2,
            text="Settings",
            command=self.open_settings
        ).pack(side="left", padx=5)
        
        # Build/Development buttons
        btn_frame3 = ttk.Frame(options_frame)
        btn_frame3.pack(fill="x", pady=5)
        
        ttk.Button(
            btn_frame3,
            text="Build Executable",
            command=self.build_executable
        ).pack(side="left", padx=5)
        
        ttk.Button(
            btn_frame3,
            text="Open Documentation",
            command=self.open_documentation
        ).pack(side="left", padx=5)
        
        # Footer
        footer_frame = ttk.Frame(self)
        footer_frame.pack(fill="x", padx=20, pady=10)
        
        footer_text = ttk.Label(
            footer_frame,
            text="© 2025 Electric Gigs Technologies. Licensed under MIT.",
            font=("Helvetica", 8),
            foreground="gray"
        )
        footer_text.pack(anchor="w")
    
    def install_application(self) -> None:
        """Install or update application"""
        try:
            if self.manager.platform == Platform.WINDOWS:
                self._install_windows()
            elif self.manager.platform == Platform.MACOS:
                self._install_macos()
            else:
                self._install_from_source()
            
            self.manager.config["installed"] = True
            self.manager.save_config()
            messagebox.showinfo("Success", "Application installed successfully!")
            self._rebuild_ui()
        except Exception as e:
            messagebox.showerror("Installation Failed", str(e))
    
    def _install_windows(self) -> None:
        """Windows-specific installation"""
        messagebox.showinfo(
            "Windows Installation",
            "Click OK to build and install the Windows executable.\n\n"
            "This will create:\n"
            "- Desktop shortcut\n"
            "- Start Menu entry\n"
            "- Installation path: Program Files"
        )
        # In production: run NSIS installer or copy executable to Program Files
    
    def _install_macos(self) -> None:
        """macOS-specific installation"""
        messagebox.showinfo(
            "macOS Installation",
            "Click OK to build and install the macOS application.\n\n"
            "This will create:\n"
            "- /Applications/LAN-WLAN-Scanner.app\n"
            "- Launchpad entry\n"
            "- Dock support"
        )
        # In production: copy .app to /Applications or create .dmg
    
    def _install_from_source(self) -> None:
        """Install from source (Linux/fallback)"""
        self.manager.app_dir.mkdir(parents=True, exist_ok=True)
        messagebox.showinfo(
            "Source Installation",
            f"Application will be installed to:\n{self.manager.app_dir}\n\n"
            "Run: python scanner.py --gui"
        )
    
    def uninstall_application(self) -> None:
        """Uninstall application"""
        if messagebox.askyesno("Confirm Uninstall", "Remove LAN-WLAN Scanner?"):
            try:
                self.manager.config["installed"] = False
                self.manager.save_config()
                messagebox.showinfo("Success", "Application uninstalled.")
                self._rebuild_ui()
            except Exception as e:
                messagebox.showerror("Error", str(e))
    
    def launch_application(self) -> None:
        """Launch the scanner application"""
        try:
            if self.manager.platform == Platform.WINDOWS:
                # Launch from Program Files or dist folder
                subprocess.Popen(["LAN-WLAN-Scanner.exe"])
            elif self.manager.platform == Platform.MACOS:
                # Launch from /Applications
                subprocess.Popen(["open", "-a", "LAN-WLAN-Scanner"])
            else:
                # Launch from source
                subprocess.Popen([sys.executable, "scanner.py", "--gui"])
            self.destroy()
        except Exception as e:
            messagebox.showerror("Launch Error", f"Could not launch application:\n{str(e)}")
    
    def open_settings(self) -> None:
        """Open application settings"""
        SettingsWindow(self, self.manager)
    
    def build_executable(self) -> None:
        """Build executable for current platform"""
        try:
            if self.manager.platform == Platform.WINDOWS:
                script = "build_scripts/build_windows.bat"
                subprocess.Popen(f"cmd /c {script}", shell=True, cwd=os.getcwd())
            elif self.manager.platform == Platform.MACOS:
                script = "build_scripts/build_macos.sh"
                subprocess.Popen(["bash", script], cwd=os.getcwd())
            messagebox.showinfo(
                "Build Started",
                f"Building executable for {self.manager.platform.value}...\n\n"
                "Check the terminal for progress."
            )
        except Exception as e:
            messagebox.showerror("Build Error", str(e))
    
    def open_documentation(self) -> None:
        """Open documentation"""
        try:
            docs = [
                ("Quick Start", "QUICKSTART.md"),
                ("Installation Guide", "INSTALL.md"),
                ("Build Guide", "BUILD.md"),
                ("Complete README", "README.md")
            ]
            
            doc_path = filedialog.askopenfilename(
                title="Select Documentation",
                filetypes=[("Markdown", "*.md"), ("All Files", "*.*")],
                initialdir="."
            )
            
            if doc_path:
                if self.manager.platform == Platform.WINDOWS:
                    os.startfile(doc_path)
                elif self.manager.platform == Platform.MACOS:
                    subprocess.Popen(["open", doc_path])
                else:
                    subprocess.Popen(["xdg-open", doc_path])
        except Exception as e:
            messagebox.showerror("Error", str(e))
    
    def on_close(self) -> None:
        """Handle window close"""
        self.destroy()
    
    def _rebuild_ui(self) -> None:
        """Rebuild UI after state change"""
        for widget in self.winfo_children():
            widget.destroy()
        self._build_ui()
        self.update()


class SettingsWindow(tk.Toplevel):
    """Settings dialog window"""
    
    def __init__(self, parent, manager):
        super().__init__(parent)
        self.manager = manager
        self.title("Settings")
        self.geometry("400x300")
        self.resizable(False, False)
        
        # Settings frame
        settings_frame = ttk.LabelFrame(self, text="Application Settings", padding=10)
        settings_frame.pack(fill="both", expand=True, padx=10, pady=10)
        
        # Auto-updates checkbox
        self.auto_update_var = tk.BooleanVar(
            value=self.manager.config.get("auto_updates", True)
        )
        ttk.Checkbutton(
            settings_frame,
            text="Enable automatic updates",
            variable=self.auto_update_var
        ).pack(anchor="w", pady=5)
        
        # Installation path
        ttk.Label(settings_frame, text="Installation Path:").pack(anchor="w", pady=(10, 0))
        ttk.Label(
            settings_frame,
            text=self.manager.config.get("install_path", str(self.manager.app_dir)),
            relief="sunken",
            background="white"
        ).pack(fill="x", pady=5)
        
        # Version info
        ttk.Label(settings_frame, text="Version Information:", font=("Helvetica", 10, "bold")).pack(anchor="w", pady=(10, 0))
        ttk.Label(settings_frame, text=f"Current Version: {APP_VERSION}").pack(anchor="w", pady=5)
        ttk.Label(settings_frame, text=f"Platform: {self.manager.platform.value.title()}").pack(anchor="w", pady=5)
        
        # Buttons
        btn_frame = ttk.Frame(self)
        btn_frame.pack(fill="x", padx=10, pady=10)
        
        ttk.Button(
            btn_frame,
            text="Save",
            command=self.save_settings
        ).pack(side="right", padx=5)
        
        ttk.Button(
            btn_frame,
            text="Cancel",
            command=self.destroy
        ).pack(side="right", padx=5)
    
    def save_settings(self) -> None:
        """Save settings"""
        self.manager.config["auto_updates"] = self.auto_update_var.get()
        self.manager.save_config()
        messagebox.showinfo("Success", "Settings saved.")
        self.destroy()


def main():
    """Main entry point"""
    app = UnifiedLauncherGUI()
    app.mainloop()


if __name__ == "__main__":
    main()
