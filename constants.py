"""
Shared constants for the rebuilt TUI application.
"""

from pathlib import Path

APP_NAME = "Hacking Toolbox"
APP_TAGLINE = "Modular workspace with scrollable sections and editable settings"

BASE_DIR = Path(__file__).resolve().parent
SETTINGS_FILE_NAME = "settings.json"
TOOL_DATA_DIR_NAME = "tool-data"

MIN_HEIGHT = 24
MIN_WIDTH = 90
MIN_MENU_WIDTH = 22
MAX_MENU_WIDTH = 38

DEFAULT_REFRESH_INTERVAL_MS = 30
LOG_BUFFER_MAX_LINES = 500
CONTENT_PADDING_X = 2
CONTENT_PADDING_Y = 1

THEME_CHOICES = ("matrix", "amber", "ice")
LAYOUT_CHOICES = ("balanced", "wide")
DENSITY_CHOICES = ("comfortable", "compact")

DEFAULT_SETTINGS = {
    "theme": "matrix",
    "layout": "balanced",
    "density": "comfortable",
    "menu_width": 28,
    "show_hints": True,
    "start_section": "dashboard",
    "refresh_interval_ms": DEFAULT_REFRESH_INTERVAL_MS,
}
