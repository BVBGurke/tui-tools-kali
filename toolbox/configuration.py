"""
Shared configuration values used throughout the rebuilt application.

This module intentionally gathers:

- filesystem paths
- layout thresholds
- default configuration payloads
- static theme and style catalogs
- reusable textual labels

Keeping these values here prevents hardcoded numbers from spreading across
renderers, sections, and services.
"""

from __future__ import annotations

from pathlib import Path

APP_NAME = "Hacking Toolbox"
APP_VERSION = "2.0"
APP_TAGLINE = "A modular scroll-first workspace for simulated operations"

PROJECT_ROOT = Path(__file__).resolve().parent.parent
TOOLBOX_PACKAGE_ROOT = Path(__file__).resolve().parent

SETTINGS_FILE_NAME = "settings.json"
SETTINGS_PATH = PROJECT_ROOT / SETTINGS_FILE_NAME

WORKSPACE_ROOT_NAME = "tool-data"
WORKSPACE_ROOT = PROJECT_ROOT / WORKSPACE_ROOT_NAME

README_PATH = PROJECT_ROOT / "README.md"

MIN_SCREEN_WIDTH = 96
MIN_SCREEN_HEIGHT = 28

DEFAULT_MENU_WIDTH = 30
MIN_MENU_WIDTH = 24
MAX_MENU_WIDTH = 40

DEFAULT_REFRESH_INTERVAL_MS = 30
MIN_REFRESH_INTERVAL_MS = 16
MAX_REFRESH_INTERVAL_MS = 160

DEFAULT_SCROLL_STEP = 1
DEFAULT_PAGE_SCROLL_PADDING = 2

CONTENT_MARGIN_X = 2
CONTENT_MARGIN_Y = 3

ASCII_HEADER_MIN_WIDTH = 28
ASCII_HEADER_HORIZONTAL = "="
ASCII_HEADER_VERTICAL = "|"
ASCII_HEADER_CORNER = "+"

THEME_MATRIX = "matrix"
THEME_AMBER = "amber"
THEME_ICE = "ice"
THEME_SLATE = "slate"

THEME_CHOICES = (
    THEME_MATRIX,
    THEME_AMBER,
    THEME_ICE,
    THEME_SLATE,
)

LAYOUT_BALANCED = "balanced"
LAYOUT_WIDE = "wide"
LAYOUT_COMPACT_MENU = "compact-menu"

LAYOUT_CHOICES = (
    LAYOUT_BALANCED,
    LAYOUT_WIDE,
    LAYOUT_COMPACT_MENU,
)

DENSITY_COMFORTABLE = "comfortable"
DENSITY_COMPACT = "compact"
DENSITY_SPACIOUS = "spacious"

DENSITY_CHOICES = (
    DENSITY_COMFORTABLE,
    DENSITY_COMPACT,
    DENSITY_SPACIOUS,
)

START_SECTION_DEFAULT = "dashboard"

DEFAULT_SETTINGS = {
    "theme": THEME_MATRIX,
    "layout": LAYOUT_BALANCED,
    "density": DENSITY_COMFORTABLE,
    "menu_width": DEFAULT_MENU_WIDTH,
    "show_footer_hints": True,
    "show_startup_overview": True,
    "remember_last_section": True,
    "start_section": START_SECTION_DEFAULT,
    "refresh_interval_ms": DEFAULT_REFRESH_INTERVAL_MS,
    "smooth_scrolling": True,
    "ascii_header_style": "boxed",
}

THEME_PALETTES = {
    THEME_MATRIX: {
        "primary": "green",
        "accent": "white",
        "muted": "green",
        "reverse_fg": "black",
        "reverse_bg": "green",
        "name": "Matrix Green",
        "description": "Classic green-on-dark terminal palette.",
    },
    THEME_AMBER: {
        "primary": "yellow",
        "accent": "white",
        "muted": "yellow",
        "reverse_fg": "black",
        "reverse_bg": "yellow",
        "name": "Amber CRT",
        "description": "Warm amber palette inspired by early monitors.",
    },
    THEME_ICE: {
        "primary": "cyan",
        "accent": "white",
        "muted": "cyan",
        "reverse_fg": "black",
        "reverse_bg": "cyan",
        "name": "Ice Blue",
        "description": "Cool blue palette for a cleaner modern feel.",
    },
    THEME_SLATE: {
        "primary": "white",
        "accent": "cyan",
        "muted": "white",
        "reverse_fg": "black",
        "reverse_bg": "white",
        "name": "Slate",
        "description": "Neutral monochrome look with subtle cyan accents.",
    },
}

WORKSPACE_LAYOUT = {
    "exploits": ["linux", "windows", "web", "local", "research", "drafts"],
    "payloads": ["shells", "web", "staged", "custom", "templates"],
    "scans": ["quick", "full", "notes", "history", "exports"],
    "wordlists": ["users", "passwords", "custom", "merged"],
    "loot": ["creds", "hashes", "files", "reports"],
    "notes": ["targets", "findings", "ideas", "retros"],
    "scripts": ["recon", "privesc", "helpers", "automation"],
}

SECTION_GROUP_LABELS = {
    "dashboard": "Dashboard",
    "workspace": "Workspace",
    "operations": "Operations",
    "settings": "Settings",
    "help": "Help",
}

FOOTER_HINTS = {
    "menu": "UP/DOWN move | LEFT collapse | RIGHT expand/open | ENTER open | TAB content | q quit",
    "content": "UP/DOWN scroll | PgUp/PgDn page | HOME/END jump | TAB menu | q quit",
    "settings": "UP/DOWN select | LEFT/RIGHT change | r reset | TAB menu | q quit",
    "operations": "UP/DOWN scroll | r rerun | TAB menu | q quit",
}

ASCII_HEADER_STYLES = {
    "boxed": {
        "horizontal": "=",
        "vertical": "|",
        "corner": "+",
    },
    "double": {
        "horizontal": "#",
        "vertical": "#",
        "corner": "#",
    },
    "minimal": {
        "horizontal": "-",
        "vertical": "|",
        "corner": "+",
    },
}
