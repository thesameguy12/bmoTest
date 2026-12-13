"""Front-panel buttons from an Arduino over USB serial.

The Arduino sends one text line per press, e.g. "up", "green", "triangle"
(the sketch in hardware/buttons.ino sends "green 1" on press and "green 0" on release).
Each press is turned into the same key event the keyboard would make, so games,
menus and volume all work without the BMO window needing keyboard focus."""
import re
import threading
import time

import pygame

import config

NAMES = ("up", "down", "left", "right", "green", "red", "triangle")
ALIASES = {"u": "up", "d": "down", "l": "left", "r": "right",
           "g": "green", "a": "green", "ok": "green",
           "b": "red", "back": "red",
           "t": "triangle", "tri": "triangle"}
RELEASED = {"0", "off", "release", "released", "false"}
HINTS = ("arduino", "ch340", "ch341", "cp210", "ftdi", "wch", "usb serial", "usb-serial", "usb2.0-ser")


def parse(line):
    """'green 1' / 'GREEN' / 'dpad_up' / 'up:1' -> button name. Releases and junk -> None."""
    parts = [p for p in re.split(r"[\s:=,;]+", line.strip().lower()) if p]
    if not parts:
        return None
    if len(parts) > 1 and parts[1] in RELEASED:
        return None
    name = re.sub(r"^(dpad|btn|button|key)[_\-]?", "", parts[0])
    name = getattr(config, "ARDUINO_ALIASES", {}).get(name, ALIASES.get(name, name))
    return name if name in NAMES else None


def _press(name):
    key_name = config.BUTTONS.get(name)
    if not key_name:
        return
    try:
        key = pygame.key.key_code(key_name)
    except ValueError:
        print(f"[arduino] unknown key '{key_name}' for button '{name}' in config.BUTTONS")
        return
    pygame.event.post(pygame.event.Event(pygame.KEYDOWN, key=key, unicode="", mod=0))


def _find_port(list_ports):
    ports = list(list_ports.comports())
    for p in ports:
        if any(h in f"{p.description} {p.manufacturer}".lower() for h in HINTS):
            return p.device
    for p in ports:                                   # fall back to any USB serial device
        if "usb" in p.device.lower() or "acm" in p.device.lower():
            return p.device
    return None


def _run():
    try:
        import serial
        from serial.tools import list_ports
    except ImportError:
        print("[arduino] pyserial is not installed (pip install pyserial) - buttons disabled")
        return
    wanted = getattr(config, "ARDUINO_PORT", None)
    baud = getattr(config, "ARDUINO_BAUD", 115200)
    told = False
    while True:                                       # reconnects if the cable is unplugged
        port = wanted or _find_port(list_ports)
        if not port:
            if not told:
                print("[arduino] no board found yet, waiting for one...")
                told = True
            time.sleep(3)
            continue
        try:
            with serial.Serial(port, baud, timeout=1) as ser:
                print(f"[arduino] connected on {port}")
                told = False
                time.sleep(2)                         # the board restarts when the port opens
                ser.reset_input_buffer()
                while True:
                    line = ser.readline().decode(errors="ignore").strip()
                    if not line:
                        continue
                    name = parse(line)
                    if name:
                        _press(name)
                    elif getattr(config, "ARDUINO_DEBUG", False):
                        print("[arduino] ignored:", repr(line))
        except Exception as e:
            print("[arduino] connection problem:", e)
            time.sleep(3)


def start():
    if getattr(config, "ARDUINO", True):
        threading.Thread(target=_run, daemon=True).start()
