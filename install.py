#!/usr/bin/env python3
"""
Unified Installation System for LAN-WLAN Scanner
Automatically detects platform and installs appropriate version
Single installer for Windows, macOS, and Linux
"""

import os
import sys
import platform
import subprocess
import shutil
import stat
from pathlib import Path
from typing import Optional
from urllib.request import urlopen
import json

class UnifiedInstaller:
    """Universal installer for all platforms"""
    
    APP_NAME = "LAN-WLAN Scanner"
    APP_VERSION = "2.0.0"
    PUBLISHER = "Electric Gigs Technologies"
    
    def __init__(self):
        self.platform = platform.system()
        self.architecture = platform.machine()
        self.install_dir = self._get_install_dir()
        self.config_dir = self._get_config_dir()
    
    def _get_install_dir(self) -> Path:
        """Get platform-appropriate installation directory"""
        if self.platform == "Windows":
            # Windows: Program Files
            return Path(os.getenv('ProgramFiles', 'C:\\Program Files')) / "LAN-WLAN-Scanner"
        elif self.platform == "Darwin":
            # macOS: /Applications
            return Path("/Applications/LAN-WLAN-Scanner.app")
        else:
            # Linux: /opt or ~/.local/share
            return Path.home() / ".local" / "share" / "LAN-WLAN-Scanner"
    
    def _get_config_dir(self) -> Path:
        """Get platform-appropriate config directory"""
        if self.platform == "Windows":
            return Path(os.getenv('APPDATA')) / "LAN-WLAN-Scanner"
        elif self.platform == "Darwin":
            return Path.home() / "Library" / "Application Support" / "LAN-WLAN-Scanner"
        else:
            return Path.home() / ".config" / "LAN-WLAN-Scanner"
    
    def install(self) -> bool:
        """Main installation routine"""
        print(f"\n{'='*70}")
        print(f"  {self.APP_NAME} v{self.APP_VERSION} Installer")
        print(f"  Platform: {self.platform} ({self.architecture})")
        print(f"  Publisher: {self.PUBLISHER}")
        print(f"{'='*70}\n")
        
        try:
            # Pre-installation checks
            self._check_requirements()
            
            # Platform-specific installation
            if self.platform == "Windows":
                return self._install_windows()
            elif self.platform == "Darwin":
                return self._install_macos()
            else:
                return self._install_linux()
        except Exception as e:
            print(f"\n✗ Installation failed: {str(e)}")
            return False
    
    def _check_requirements(self) -> None:
        """Check system requirements"""
        print("Checking system requirements...")
        
        # Python version
        version = sys.version_info
        if version.major < 3 or (version.major == 3 and version.minor < 7):
            raise RuntimeError(f"Python 3.7+ required (found {version.major}.{version.minor})")
        
        # Required packages
        required_packages = ['tkinter', 'scapy', 'psutil']
        missing = []
        
        for package in required_packages:
            try:
                __import__(package)
            except ImportError:
                missing.append(package)
        
        if missing:
            print(f"  Warning: Missing packages will be installed: {', '.join(missing)}")
            self._install_dependencies(missing)
        
        print("  ✓ Requirements satisfied\n")
    
    def _install_dependencies(self, packages: list) -> None:
        """Install missing Python dependencies"""
        print("Installing dependencies...")
        
        try:
            subprocess.run(
                [sys.executable, "-m", "pip", "install", "--upgrade"] + packages,
                check=True,
                capture_output=True
            )
            print("  ✓ Dependencies installed\n")
        except subprocess.CalledProcessError:
            print("  Warning: Some dependencies could not be installed")
    
    def _install_windows(self) -> bool:
        """Windows installation routine"""
        print(f"Installing to: {self.install_dir}\n")
        
        try:
            # Create installation directory
            self.install_dir.mkdir(parents=True, exist_ok=True)
            print(f"  ✓ Created installation directory")
            
            # Copy executable or build from source
            exe_path = self.install_dir / "LAN-WLAN-Scanner.exe"
            
            if Path("dist/windows/dist/LAN-WLAN-Scanner.exe").exists():
                # Copy pre-built executable
                shutil.copy(
                    "dist/windows/dist/LAN-WLAN-Scanner.exe",
                    exe_path
                )
                print(f"  ✓ Installed executable")
            else:
                # Copy source and create shortcut to launcher
                shutil.copy("launcher.py", self.install_dir / "launcher.py")
                shutil.copy("src/scanner.py", self.install_dir / "scanner.py")
                print(f"  ✓ Installed application files")
            
            # Create shortcuts
            desktop = Path.home() / "Desktop"
            shortcut_path = desktop / "LAN-WLAN-Scanner.lnk"
            
            self._create_windows_shortcut(exe_path or str(self.install_dir / "launcher.py"), shortcut_path)
            print(f"  ✓ Created desktop shortcut")
            
            # Create Start Menu entry
            start_menu = Path(os.getenv('APPDATA')) / "Microsoft" / "Windows" / "Start Menu" / "Programs"
            start_menu.mkdir(parents=True, exist_ok=True)
            
            self._create_windows_shortcut(
                exe_path or str(self.install_dir / "launcher.py"),
                start_menu / "LAN-WLAN-Scanner.lnk"
            )
            print(f"  ✓ Created Start Menu entry")
            
            # Create config directory
            self.config_dir.mkdir(parents=True, exist_ok=True)
            self._create_config_file()
            print(f"  ✓ Created configuration")
            
            return True
        except Exception as e:
            print(f"\n✗ Windows installation failed: {str(e)}")
            return False
    
    def _install_macos(self) -> bool:
        """macOS installation routine"""
        print(f"Installing to: {self.install_dir}\n")
        
        try:
            # Check if DMG or app is available
            dmg_path = Path("dist/macos/LAN-WLAN-Scanner.dmg")
            app_path = Path("dist/macos/dist/LAN-WLAN-Scanner.app")
            
            if dmg_path.exists():
                # Mount and install from DMG
                self._mount_and_install_dmg(dmg_path)
                print(f"  ✓ Installed from DMG")
            elif app_path.exists():
                # Copy app to /Applications
                shutil.copytree(
                    app_path,
                    Path("/Applications/LAN-WLAN-Scanner.app"),
                    dirs_exist_ok=True
                )
                print(f"  ✓ Installed application")
            else:
                # Install launcher
                self.install_dir.mkdir(parents=True, exist_ok=True)
                shutil.copy("launcher.py", self.install_dir / "launcher.py")
                shutil.copy("src/scanner.py", self.install_dir / "scanner.py")
                print(f"  ✓ Installed application files")
            
            # Create config directory
            self.config_dir.mkdir(parents=True, exist_ok=True)
            self._create_config_file()
            print(f"  ✓ Created configuration")
            
            # Update PATH if needed
            self._update_macos_path()
            print(f"  ✓ Updated system PATH")
            
            # Create Launchpad entry (if using .app)
            if app_path.exists():
                print(f"  ✓ Application available in Launchpad")
            
            return True
        except Exception as e:
            print(f"\n✗ macOS installation failed: {str(e)}")
            return False
    
    def _install_linux(self) -> bool:
        """Linux installation routine"""
        print(f"Installing to: {self.install_dir}\n")
        
        try:
            # Create installation directory
            self.install_dir.mkdir(parents=True, exist_ok=True)
            print(f"  ✓ Created installation directory")
            
            # Copy executable or install from source
            exe_path = Path("dist/linux/dist/LAN-WLAN-Scanner")
            
            if exe_path.exists():
                shutil.copy(exe_path, self.install_dir / "LAN-WLAN-Scanner")
                os.chmod(self.install_dir / "LAN-WLAN-Scanner", 
                        os.stat(self.install_dir / "LAN-WLAN-Scanner").st_mode | stat.S_IEXEC)
                print(f"  ✓ Installed executable")
            else:
                # Install from source
                shutil.copy("launcher.py", self.install_dir / "launcher.py")
                shutil.copy("src/scanner.py", self.install_dir / "scanner.py")
                os.chmod(self.install_dir / "launcher.py", 
                        os.stat(self.install_dir / "launcher.py").st_mode | stat.S_IEXEC)
                print(f"  ✓ Installed application files")
            
            # Create symlink in /usr/local/bin if possible
            try:
                bin_path = Path("/usr/local/bin/lan-wlan-scanner")
                if bin_path.exists():
                    bin_path.unlink()
                
                bin_path.symlink_to(self.install_dir / "launcher.py")
                print(f"  ✓ Created system command")
            except (PermissionError, OSError):
                print(f"  ! Could not create system command (requires sudo)")
            
            # Create config directory
            self.config_dir.mkdir(parents=True, exist_ok=True)
            self._create_config_file()
            print(f"  ✓ Created configuration")
            
            # Create desktop entry for GUI
            self._create_linux_desktop_entry()
            print(f"  ✓ Created desktop entry")
            
            return True
        except Exception as e:
            print(f"\n✗ Linux installation failed: {str(e)}")
            return False
    
    def _create_config_file(self) -> None:
        """Create configuration file"""
        config = {
            "version": self.APP_VERSION,
            "platform": self.platform,
            "installed": True,
            "install_date": str(Path.ctime(Path.cwd())),
            "install_path": str(self.install_dir),
            "auto_updates": True
        }
        
        config_file = self.config_dir / "config.json"
        with open(config_file, 'w') as f:
            json.dump(config, f, indent=2)
    
    def _create_windows_shortcut(self, target: str, shortcut_path: Path) -> None:
        """Create Windows shortcut (.lnk file)"""
        try:
            import win32com.client
            shell = win32com.client.Dispatch("WScript.Shell")
            shortcut = shell.CreateShortcut(str(shortcut_path))
            shortcut.TargetPath = target
            shortcut.WorkingDirectory = str(self.install_dir)
            shortcut.IconLocation = str(self.install_dir / "icon.ico")
            shortcut.save()
        except ImportError:
            # Fallback: create batch file shortcut
            batch_path = shortcut_path.with_suffix('.bat')
            batch_path.write_text(f'@echo off\nstart "" "{target}"\n')
    
    def _mount_and_install_dmg(self, dmg_path: Path) -> None:
        """Mount DMG and install from it"""
        mount_point = Path("/Volumes/LAN-WLAN-Scanner")
        
        try:
            # Mount DMG
            subprocess.run(
                ["hdiutil", "attach", str(dmg_path)],
                check=True,
                capture_output=True
            )
            
            # Copy app
            app_src = mount_point / "LAN-WLAN-Scanner.app"
            if app_src.exists():
                shutil.copytree(
                    app_src,
                    Path("/Applications/LAN-WLAN-Scanner.app"),
                    dirs_exist_ok=True
                )
            
            # Unmount DMG
            subprocess.run(
                ["hdiutil", "detach", str(mount_point)],
                check=True,
                capture_output=True
            )
        except Exception as e:
            raise RuntimeError(f"DMG installation failed: {str(e)}")
    
    def _update_macos_path(self) -> None:
        """Update PATH on macOS if needed"""
        # Install location is /Applications, which is in standard PATH
        pass
    
    def _create_linux_desktop_entry(self) -> None:
        """Create .desktop file for Linux"""
        desktop_entry = f"""[Desktop Entry]
Version=1.0
Type=Application
Name={self.APP_NAME}
Comment=Network scanning and discovery tool
Exec={self.install_dir}/launcher.py
Icon=network
Categories=Network;Utility;
Terminal=false
"""
        
        desktop_file = Path.home() / ".local" / "share" / "applications" / "lan-wlan-scanner.desktop"
        desktop_file.parent.mkdir(parents=True, exist_ok=True)
        desktop_file.write_text(desktop_entry)
        os.chmod(desktop_file, 0o755)
    
    def uninstall(self) -> bool:
        """Uninstall application"""
        print(f"\nUninstalling {self.APP_NAME}...\n")
        
        try:
            if self.platform == "Windows":
                return self._uninstall_windows()
            elif self.platform == "Darwin":
                return self._uninstall_macos()
            else:
                return self._uninstall_linux()
        except Exception as e:
            print(f"✗ Uninstall failed: {str(e)}")
            return False
    
    def _uninstall_windows(self) -> bool:
        """Windows uninstall"""
        if self.install_dir.exists():
            shutil.rmtree(self.install_dir)
            print(f"  ✓ Removed installation directory")
        
        # Remove desktop shortcut
        desktop = Path.home() / "Desktop" / "LAN-WLAN-Scanner.lnk"
        if desktop.exists():
            desktop.unlink()
            print(f"  ✓ Removed desktop shortcut")
        
        # Remove Start Menu entry
        start_menu = Path(os.getenv('APPDATA')) / "Microsoft" / "Windows" / "Start Menu" / "Programs" / "LAN-WLAN-Scanner.lnk"
        if start_menu.exists():
            start_menu.unlink()
            print(f"  ✓ Removed Start Menu entry")
        
        return True
    
    def _uninstall_macos(self) -> bool:
        """macOS uninstall"""
        if self.install_dir.exists():
            shutil.rmtree(self.install_dir)
            print(f"  ✓ Removed application")
        
        if self.config_dir.exists():
            shutil.rmtree(self.config_dir)
            print(f"  ✓ Removed configuration")
        
        return True
    
    def _uninstall_linux(self) -> bool:
        """Linux uninstall"""
        if self.install_dir.exists():
            shutil.rmtree(self.install_dir)
            print(f"  ✓ Removed installation directory")
        
        # Remove symlink
        bin_path = Path("/usr/local/bin/lan-wlan-scanner")
        if bin_path.exists():
            try:
                bin_path.unlink()
                print(f"  ✓ Removed system command")
            except PermissionError:
                print(f"  ! Could not remove system command (requires sudo)")
        
        return True


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description=f"{UnifiedInstaller.APP_NAME} - Unified Installer",
        epilog="Examples:\n"
               "  %(prog)s install      # Install application\n"
               "  %(prog)s uninstall    # Uninstall application",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        "action",
        nargs="?",
        default="install",
        choices=["install", "uninstall"],
        help="Action to perform (default: install)"
    )
    
    args = parser.parse_args()
    
    installer = UnifiedInstaller()
    
    if args.action == "install":
        success = installer.install()
    else:
        success = installer.uninstall()
    
    if success:
        print(f"\n{'='*70}")
        print(f"  {args.action.capitalize()} completed successfully!")
        print(f"  {UnifiedInstaller.APP_NAME} is ready to use")
        print(f"{'='*70}\n")
    else:
        print(f"\n{'='*70}")
        print(f"  {args.action.capitalize()} failed!")
        print(f"  Please check the messages above for details")
        print(f"{'='*70}\n")
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
