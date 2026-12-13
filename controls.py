"""Turns keyboard keys and mouse clicks into logical BMO buttons (dpad, green, red, triangle).
config.BUTTONS says which key or mouse button each one is: a pygame key name ("z", "return",
"up"...) or "mouse_left" / "mouse_middle" / "mouse_right"."""
import pygame
import config

MOUSE = {"mouse_left": 1, "mouse_middle": 2, "mouse_right": 3}
_keys, _mouse = {}, {}


def _build():
    for logical, name in config.BUTTONS.items():
        if name in MOUSE:
            _mouse[MOUSE[name]] = logical
            continue
        try:
            _keys[pygame.key.key_code(name)] = logical
        except ValueError:
            print(f"[controls] unknown key name '{name}' for button '{logical}'")


def to_button(key):
    if not _keys and not _mouse:
        _build()
    return _keys.get(key)


def mouse_to_button(number):
    """Mouse button number (1 left, 2 middle, 3 right) -> logical button, or None."""
    if not _keys and not _mouse:
        _build()
    return _mouse.get(number)


def event_for(logical):
    """The pygame event a press of this logical button makes (used by the Arduino), or None."""
    name = config.BUTTONS.get(logical)
    if not name:
        return None
    if name in MOUSE:
        return pygame.event.Event(pygame.MOUSEBUTTONDOWN, button=MOUSE[name], pos=(0, 0), touch=False)
    try:
        return pygame.event.Event(pygame.KEYDOWN, key=pygame.key.key_code(name), unicode="", mod=0)
    except ValueError:
        print(f"[controls] unknown key '{name}' for button '{logical}' in config.BUTTONS")
        return None
