#!/bin/bash
# Create a DMG installer for macOS distribution

APP_NAME="LAN-WLAN-Scanner"
APP_PATH="dist/macos/${APP_NAME}.app"
DMG_PATH="dist/macos/${APP_NAME}.dmg"
VOLUME_NAME="LAN-WLAN Scanner"

if [ ! -d "$APP_PATH" ]; then
    echo "[ERROR] App not found at $APP_PATH"
    echo "Please run build_macos.sh first"
    exit 1
fi

echo "Creating DMG installer..."

# Remove existing DMG
rm -f "$DMG_PATH"

# Create temporary directory for DMG contents
TEMP_DIR="/tmp/${APP_NAME}_dmg"
rm -rf "$TEMP_DIR"
mkdir -p "$TEMP_DIR"

# Copy app and create symlink to Applications
cp -r "$APP_PATH" "$TEMP_DIR/"
ln -s /Applications "$TEMP_DIR/Applications"

# Create DMG
hdiutil create \
    -volname "$VOLUME_NAME" \
    -srcfolder "$TEMP_DIR" \
    -ov \
    -format UDZO \
    "$DMG_PATH"

# Cleanup
rm -rf "$TEMP_DIR"

echo "✓ DMG created successfully!"
echo "Location: $DMG_PATH"
echo
echo "Distribution ready for upload."
