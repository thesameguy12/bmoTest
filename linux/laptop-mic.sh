#!/usr/bin/env bash
# Creates a virtual microphone "laptop_mic_in" that the laptop streams its mic into
# (windows/laptop-mic.bat) and makes it the default mic, so BMO hears through it.
# Run once after each login/reboot, before starting BMO. Needs: sudo apt install pulseaudio-utils
#   ./laptop-mic.sh        create it
#   ./laptop-mic.sh off    remove it
STATE="${XDG_RUNTIME_DIR:-/tmp}/bmo-old-mic"
if [ "$1" = "off" ]; then
    [ -f "$STATE" ] && pactl set-default-source "$(cat "$STATE")" && rm -f "$STATE"
    pactl list short modules | grep -E "laptop_mic" | cut -f1 | xargs -r -n1 pactl unload-module
    echo "laptop mic removed"
    exit 0
fi

if pactl list short sources | grep -q laptop_mic_in; then
    echo "laptop mic already exists"
    exit 0
fi

SINK="$(pactl get-default-sink)"
pactl get-default-source > "$STATE"     # remembered for "off"
pactl load-module module-null-sink sink_name=laptop_mic \
    sink_properties=device.description=Laptop_mic_receiver >/dev/null
pactl load-module module-remap-source master=laptop_mic.monitor source_name=laptop_mic_in \
    source_properties=device.description=Laptop_mic >/dev/null
pactl set-default-sink "$SINK"      # keep the speakers as the output, not the virtual device
pactl set-default-source laptop_mic_in
echo "laptop mic ready: start windows/laptop-mic.bat on the laptop"
