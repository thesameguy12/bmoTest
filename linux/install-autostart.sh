#!/usr/bin/env bash
# Starts BMO automatically when the desktop session starts (Xfce, GNOME, KDE...).
#   ./install-autostart.sh        turn autostart on
#   ./install-autostart.sh off    turn it off
DIR="$(cd "$(dirname "$0")" && pwd)"
FILE="$HOME/.config/autostart/bmo.desktop"
if [ "$1" = "off" ]; then
    rm -f "$FILE" && echo "autostart off"
    exit 0
fi
mkdir -p "$(dirname "$FILE")"
cat > "$FILE" <<DESKTOP
[Desktop Entry]
Type=Application
Name=BMO
Exec=sh -c "sleep 5; '$DIR/bmo-toggle.sh'"
X-GNOME-Autostart-enabled=true
DESKTOP
echo "autostart on: $FILE"
echo "To start without typing a password at boot, turn on automatic login for $USER (see README)."
