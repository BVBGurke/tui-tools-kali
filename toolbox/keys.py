"""
Keyboard helpers and normalized command names.

The application keeps key interpretation separate from sections and the main
controller so the interaction model stays easy to test and evolve.
"""

from __future__ import annotations

try:
    import curses
except ModuleNotFoundError:  # pragma: no cover - only relevant without curses
    curses = None

KEY_QUIT = "quit"
KEY_MENU_FOCUS = "menu-focus"
KEY_CONTENT_FOCUS = "content-focus"
KEY_MENU_UP = "menu-up"
KEY_MENU_DOWN = "menu-down"
KEY_MENU_LEFT = "menu-left"
KEY_MENU_RIGHT = "menu-right"
KEY_ACTIVATE = "activate"
KEY_SCROLL_UP = "scroll-up"
KEY_SCROLL_DOWN = "scroll-down"
KEY_PAGE_UP = "page-up"
KEY_PAGE_DOWN = "page-down"
KEY_HOME = "home"
KEY_END = "end"
KEY_RESET = "reset"
KEY_START = "start"
KEY_REFRESH = "refresh"
KEY_TOGGLE = "toggle"
KEY_UNKNOWN = "unknown"

ENTER_KEYS = {10, 13}
if curses is not None:
    ENTER_KEYS.add(curses.KEY_ENTER)


def normalize_key(raw_key: int) -> str:
    """Map a raw key code to a semantic command name."""
    if raw_key in (ord("q"), ord("Q")):
        return KEY_QUIT
    if raw_key in (9,):
        return KEY_MENU_FOCUS
    if raw_key in (27,):
        return KEY_MENU_FOCUS
    if raw_key in ENTER_KEYS:
        return KEY_ACTIVATE
    if raw_key in (ord("r"), ord("R")):
        return KEY_REFRESH
    if raw_key in (ord("s"), ord("S")):
        return KEY_START
    if raw_key in (ord(" "),):
        return KEY_TOGGLE

    if curses is None:
        return KEY_UNKNOWN

    key_map = {
        curses.KEY_UP: KEY_SCROLL_UP,
        curses.KEY_DOWN: KEY_SCROLL_DOWN,
        curses.KEY_LEFT: KEY_MENU_LEFT,
        curses.KEY_RIGHT: KEY_MENU_RIGHT,
        curses.KEY_PPAGE: KEY_PAGE_UP,
        curses.KEY_NPAGE: KEY_PAGE_DOWN,
        curses.KEY_HOME: KEY_HOME,
        curses.KEY_END: KEY_END,
    }
    return key_map.get(raw_key, KEY_UNKNOWN)


def is_scroll_command(command: str) -> bool:
    """Return True when the command adjusts the content viewport."""
    return command in {
        KEY_SCROLL_UP,
        KEY_SCROLL_DOWN,
        KEY_PAGE_UP,
        KEY_PAGE_DOWN,
        KEY_HOME,
        KEY_END,
    }


def is_menu_motion(command: str) -> bool:
    """Return True when the command primarily navigates the menu tree."""
    return command in {
        KEY_SCROLL_UP,
        KEY_SCROLL_DOWN,
        KEY_MENU_LEFT,
        KEY_MENU_RIGHT,
        KEY_ACTIVATE,
        KEY_TOGGLE,
    }
