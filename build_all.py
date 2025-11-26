#!/usr/bin/env python3
"""
Unified Build System for LAN-WLAN Scanner
Builds executables for Windows, macOS, and Linux from a single command
Cross-platform build orchestration
"""

import os
import sys
import platform
import subprocess
import json
import shutil
from pathlib import Path
from typing import Dict, List, Optional
from datetime import datetime

class BuildConfig:
    """Build configuration and metadata"""
    
    APP_NAME = "LAN-WLAN Scanner"
    APP_VERSION = "2.0.0"
    AUTHOR = "Electric Gigs Technologies"
    LICENSE = "MIT"
    
    # Build targets
    TARGETS = {
        "windows": {
            "spec": "scanner-windows.spec",
            "output": "dist/LAN-WLAN-Scanner.exe",
            "icon": "assets/icon.ico",
            "installer": True
        },
        "macos": {
            "spec": "scanner-macos.spec",
            "output": "dist/LAN-WLAN-Scanner.app",
            "icon": "assets/icon.icns",
            "installer": True,
            "dmg": True
        },
        "linux": {
            "spec": "scanner-linux.spec",
            "output": "dist/LAN-WLAN-Scanner",
            "icon": "assets/icon.png",
            "installer": False
        }
    }


class CrossPlatformBuilder:
    """Orchestrates builds across multiple platforms"""
    
    def __init__(self, clean: bool = False, verbose: bool = False):
        self.clean = clean
        self.verbose = verbose
        self.project_root = Path(__file__).parent
        self.dist_dir = self.project_root / "dist"
        self.build_dir = self.project_root / "build"
        self.build_log = {
            "timestamp": datetime.now().isoformat(),
            "version": BuildConfig.APP_VERSION,
            "targets": {},
            "success": False,
            "errors": []
        }
    
    def log(self, message: str, level: str = "INFO") -> None:
        """Log build messages"""
        if self.verbose or level in ["WARNING", "ERROR"]:
            timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            print(f"[{timestamp}] [{level}] {message}")
    
    def build_all(self) -> bool:
        """Build for all platforms"""
        self.log(f"Starting build for {BuildConfig.APP_NAME} v{BuildConfig.APP_VERSION}")
        
        if self.clean:
            self.log("Cleaning previous builds...")
            self.clean_build_artifacts()
        
        # Detect current platform and available tools
        current_platform = platform.system()
        self.log(f"Running on: {current_platform}")
        
        # Build for each target platform
        for target, config in BuildConfig.TARGETS.items():
            self.log(f"\n{'='*60}")
            self.log(f"Building for {target.upper()}")
            self.log(f"{'='*60}")
            
            try:
                self._build_target(target, config)
                self.build_log["targets"][target] = {"status": "success"}
            except Exception as e:
                self.log(f"Build failed for {target}: {str(e)}", "ERROR")
                self.build_log["targets"][target] = {"status": "failed", "error": str(e)}
                self.build_log["errors"].append(f"{target}: {str(e)}")
        
        # Finalize
        self.log(f"\n{'='*60}")
        self.log("Build Summary")
        self.log(f"{'='*60}")
        
        success_count = sum(1 for t in self.build_log["targets"].values() if t["status"] == "success")
        total_count = len(self.build_log["targets"])
        
        self.log(f"Successful: {success_count}/{total_count}")
        
        if self.build_log["errors"]:
            self.log("Errors:", "WARNING")
            for error in self.build_log["errors"]:
                self.log(f"  - {error}", "WARNING")
        
        self.build_log["success"] = success_count == total_count
        self._save_build_log()
        
        return self.build_log["success"]
    
    def _build_target(self, target: str, config: Dict) -> None:
        """Build for a specific target platform"""
        
        # Check if we can build this target
        can_build = self._can_build_target(target)
        if not can_build:
            self.log(f"Skipping {target} - required tools not available on {platform.system()}", "WARNING")
            return
        
        # Create necessary directories
        self.dist_dir.mkdir(parents=True, exist_ok=True)
        target_dist = self.dist_dir / target
        target_dist.mkdir(exist_ok=True)
        
        self.log(f"Building {target}...")
        self.log(f"  Spec file: {config['spec']}")
        self.log(f"  Output: {target_dist / config['output']}")
        
        # Run PyInstaller with appropriate spec file
        try:
            result = self._run_pyinstaller(
                spec_file=self.project_root / config["spec"],
                output_dir=target_dist,
                target=target
            )
            
            if result:
                self.log(f"✓ {target} build successful", "INFO")
                
                # Create platform-specific installers if applicable
                if config.get("installer"):
                    self._create_installer(target, target_dist, config)
                
                # Create DMG for macOS if applicable
                if config.get("dmg") and target == "macos":
                    self._create_dmg(target_dist, config)
        except Exception as e:
            raise Exception(f"PyInstaller failed for {target}: {str(e)}")
    
    def _can_build_target(self, target: str) -> bool:
        """Check if build target is available on current platform"""
        current = platform.system()
        
        # macOS specific builds require macOS
        if target == "macos" and current != "Darwin":
            return False
        
        # Windows specific builds ideally require Windows (but can cross-compile)
        # Linux builds can happen on any platform
        
        return True
    
    def _run_pyinstaller(self, spec_file: Path, output_dir: Path, target: str) -> bool:
        """Execute PyInstaller with spec file"""
        if not spec_file.exists():
            raise FileNotFoundError(f"Spec file not found: {spec_file}")
        
        try:
            cmd = [
                sys.executable,
                "-m", "PyInstaller",
                str(spec_file),
                "--distpath", str(output_dir / "dist"),
                "--buildpath", str(output_dir / "build"),
                "--specpath", str(output_dir)
            ]
            
            if self.verbose:
                self.log(f"Command: {' '.join(cmd)}")
            
            result = subprocess.run(
                cmd,
                cwd=self.project_root,
                capture_output=not self.verbose,
                text=True,
                check=True
            )
            
            return True
        except subprocess.CalledProcessError as e:
            self.log(f"PyInstaller error: {e.stderr}", "ERROR")
            raise
    
    def _create_installer(self, target: str, target_dist: Path, config: Dict) -> None:
        """Create platform-specific installer"""
        self.log(f"Creating installer for {target}...")
        
        if target == "windows":
            self._create_windows_installer(target_dist)
        elif target == "macos":
            self._create_macos_installer(target_dist)
        elif target == "linux":
            self._create_linux_installer(target_dist)
    
    def _create_windows_installer(self, target_dist: Path) -> None:
        """Create NSIS Windows installer"""
        self.log("Windows installer creation requires NSIS (not automated in this build)")
        # In production: generate .nsis script and compile with makensis
    
    def _create_macos_installer(self, target_dist: Path) -> None:
        """Create macOS installer"""
        self.log("macOS installer (.pkg) creation requires pkgbuild")
        # In production: run pkgbuild to create .pkg installer
    
    def _create_dmg(self, target_dist: Path, config: Dict) -> None:
        """Create macOS DMG disk image"""
        self.log("Creating DMG disk image...")
        
        try:
            app_path = target_dist / "dist" / "LAN-WLAN-Scanner.app"
            dmg_path = target_dist / "LAN-WLAN-Scanner.dmg"
            
            if not app_path.exists():
                self.log(f"App not found: {app_path}", "WARNING")
                return
            
            # Create temporary DMG structure
            tmp_dir = target_dist / "dmg_tmp"
            tmp_dir.mkdir(exist_ok=True)
            
            # Copy app to temporary directory
            shutil.copytree(
                app_path,
                tmp_dir / "LAN-WLAN-Scanner.app",
                dirs_exist_ok=True
            )
            
            # Create symlink to Applications
            (tmp_dir / "Applications").symlink_to("/Applications")
            
            # Create DMG using hdiutil
            cmd = [
                "hdiutil", "create",
                "-volname", "LAN-WLAN-Scanner",
                "-srcfolder", str(tmp_dir),
                "-ov",
                "-format", "UDZO",
                str(dmg_path)
            ]
            
            result = subprocess.run(cmd, capture_output=True, text=True, check=True)
            self.log(f"✓ DMG created: {dmg_path}")
            
            # Cleanup
            shutil.rmtree(tmp_dir)
        except subprocess.CalledProcessError as e:
            self.log(f"DMG creation failed: {e.stderr}", "ERROR")
        except Exception as e:
            self.log(f"DMG creation error: {str(e)}", "ERROR")
    
    def _create_linux_installer(self, target_dist: Path) -> None:
        """Create Linux package"""
        self.log("Linux package creation (requires dpkg or rpm tools)")
        # In production: create .deb or .rpm packages
    
    def clean_build_artifacts(self) -> None:
        """Clean previous build artifacts"""
        if self.dist_dir.exists():
            shutil.rmtree(self.dist_dir)
            self.log("Cleaned dist directory")
        
        if self.build_dir.exists():
            shutil.rmtree(self.build_dir)
            self.log("Cleaned build directory")
    
    def _save_build_log(self) -> None:
        """Save build log to JSON file"""
        log_file = self.project_root / "build-log.json"
        
        with open(log_file, 'w') as f:
            json.dump(self.build_log, f, indent=2)
        
        self.log(f"Build log saved: {log_file}")
    
    def package_all(self) -> None:
        """Package all built executables into distribution archive"""
        self.log("\nPackaging all builds...")
        
        archives = []
        
        # Create platform-specific archives
        for target in BuildConfig.TARGETS:
            target_dist = self.dist_dir / target
            if not target_dist.exists():
                continue
            
            archive_name = f"{BuildConfig.APP_NAME.replace(' ', '-')}-{BuildConfig.APP_VERSION}-{target}"
            
            try:
                archive_path = shutil.make_archive(
                    str(self.dist_dir / archive_name),
                    "zip" if platform.system() == "Windows" else "tar.gz",
                    target_dist / "dist"
                )
                archives.append(archive_path)
                self.log(f"✓ Packaged: {Path(archive_path).name}")
            except Exception as e:
                self.log(f"Packaging failed for {target}: {str(e)}", "ERROR")
        
        # Create unified archive with all platforms
        if archives:
            self.log("Creating unified distribution package...")
            try:
                unified = shutil.make_archive(
                    str(self.dist_dir / f"{BuildConfig.APP_NAME.replace(' ', '-')}-{BuildConfig.APP_VERSION}-all"),
                    "zip" if platform.system() == "Windows" else "tar.gz",
                    self.dist_dir
                )
                self.log(f"✓ Unified package: {Path(unified).name}")
            except Exception as e:
                self.log(f"Unified package failed: {str(e)}", "ERROR")


def main():
    """Main entry point"""
    import argparse
    
    parser = argparse.ArgumentParser(
        description="Unified Build System for LAN-WLAN Scanner",
        epilog="Examples:\n"
               "  %(prog)s                  # Build all platforms\n"
               "  %(prog)s --clean          # Clean and rebuild\n"
               "  %(prog)s --verbose        # Verbose output\n"
               "  %(prog)s --package        # Build and package all",
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    
    parser.add_argument(
        "--clean",
        action="store_true",
        help="Clean build artifacts before building"
    )
    
    parser.add_argument(
        "--verbose",
        "-v",
        action="store_true",
        help="Verbose output during build"
    )
    
    parser.add_argument(
        "--package",
        "-p",
        action="store_true",
        help="Package all builds into archives after building"
    )
    
    args = parser.parse_args()
    
    builder = CrossPlatformBuilder(clean=args.clean, verbose=args.verbose)
    success = builder.build_all()
    
    if args.package:
        builder.package_all()
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
