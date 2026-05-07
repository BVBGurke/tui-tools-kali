"""
Theme conversion and color-pair setup.
"""

from __future__ import annotations

from dataclasses import dataclass

from toolbox.configuration import THEME_PALETTES

try:
    import curses
except ModuleNotFoundError:  # pragma: no cover - guarded at runtime
    curses = None

COLOR_PAIR_PRIMARY = 1
COLOR_PAIR_MUTED = 2
COLOR_PAIR_ACCENT = 3
COLOR_PAIR_REVERSE = 4
COLOR_PAIR_SUBTLE = 5

COLOR_NAME_TO_CURSES = {
    "black": 0 if curses is None else curses.COLOR_BLACK,
    "red": 1 if curses is None else curses.COLOR_RED,
    "green": 2 if curses is None else curses.COLOR_GREEN,
    "yellow": 3 if curses is None else curses.COLOR_YELLOW,
    "blue": 4 if curses is None else curses.COLOR_BLUE,
    "magenta": 5 if curses is None else curses.COLOR_MAGENTA,
    "cyan": 6 if curses is None else curses.COLOR_CYAN,
    "white": 7 if curses is None else curses.COLOR_WHITE,
}


@dataclass
class ThemeState:
    """Resolved theme metadata used by the renderer."""

    theme_id: str
    display_name: str
    description: str
    primary_color_name: str
    accent_color_name: str
    muted_color_name: str
    reverse_fg_name: str
    reverse_bg_name: str


def build_theme_state(theme_id: str) -> ThemeState:
    """Return a resolved theme structure for a theme identifier."""
    palette = THEME_PALETTES.get(theme_id, THEME_PALETTES["matrix"])
    return ThemeState(
        theme_id=theme_id,
        display_name=palette["name"],
        description=palette["description"],
        primary_color_name=palette["primary"],
        accent_color_name=palette["accent"],
        muted_color_name=palette["muted"],
        reverse_fg_name=palette["reverse_fg"],
        reverse_bg_name=palette["reverse_bg"],
    )


def _color(name: str) -> int:
    return COLOR_NAME_TO_CURSES.get(name, COLOR_NAME_TO_CURSES["white"])


def apply_theme(settings) -> ThemeState:
    """Initialize curses color pairs from the active settings."""
    theme_state = build_theme_state(settings.theme)
    if curses is None:  # pragma: no cover
        return theme_state

    curses.start_color()
    try:
        curses.use_default_colors()
    except curses.error:
        pass

    curses.init_pair(COLOR_PAIR_PRIMARY, _color(theme_state.primary_color_name), -1)
    curses.init_pair(COLOR_PAIR_MUTED, _color(theme_state.muted_color_name), -1)
    curses.init_pair(COLOR_PAIR_ACCENT, _color(theme_state.accent_color_name), -1)
    curses.init_pair(
        COLOR_PAIR_REVERSE,
        _color(theme_state.reverse_fg_name),
        _color(theme_state.reverse_bg_name),
    )
    curses.init_pair(COLOR_PAIR_SUBTLE, _color(theme_state.accent_color_name), -1)
    return theme_state


def primary_attr() -> int:
    return 0 if curses is None else curses.color_pair(COLOR_PAIR_PRIMARY)


def muted_attr() -> int:
    return 0 if curses is None else curses.color_pair(COLOR_PAIR_MUTED)


def accent_attr() -> int:
    return 0 if curses is None else curses.color_pair(COLOR_PAIR_ACCENT)


def reverse_attr() -> int:
    return 0 if curses is None else curses.color_pair(COLOR_PAIR_REVERSE)


def subtle_attr() -> int:
    return 0 if curses is None else curses.color_pair(COLOR_PAIR_SUBTLE)
