from __future__ import annotations

from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[2]
APP_NAME = "Hacking Toolbox"
APP_VERSION = "2.0"
APP_TAGLINE = "Keyboard-first Kali workflow for WSL2 and pentest operations"

SETTINGS_FILE_NAME = "settings.json"
SETTINGS_PATH = PROJECT_ROOT / SETTINGS_FILE_NAME
WORKSPACE_ROOT = PROJECT_ROOT / "tool-data"
README_PATH = PROJECT_ROOT / "README.md"
