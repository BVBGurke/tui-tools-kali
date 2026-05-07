"""
Settings loading, validation, and persistence.
"""

from __future__ import annotations

import json
from dataclasses import asdict, dataclass
from pathlib import Path

from constants import (
    BASE_DIR,
    DEFAULT_REFRESH_INTERVAL_MS,
    DEFAULT_SETTINGS,
    DENSITY_CHOICES,
    LAYOUT_CHOICES,
    MAX_MENU_WIDTH,
    MIN_MENU_WIDTH,
    SETTINGS_FILE_NAME,
    THEME_CHOICES,
)


@dataclass
class AppSettings:
    """Runtime settings that also persist to disk."""

    theme: str = DEFAULT_SETTINGS["theme"]
    layout: str = DEFAULT_SETTINGS["layout"]
    density: str = DEFAULT_SETTINGS["density"]
    menu_width: int = DEFAULT_SETTINGS["menu_width"]
    show_hints: bool = DEFAULT_SETTINGS["show_hints"]
    start_section: str = DEFAULT_SETTINGS["start_section"]
    refresh_interval_ms: int = DEFAULT_SETTINGS["refresh_interval_ms"]


class SettingsManager:
    """Load and save the application's JSON settings file."""

    def __init__(self, base_dir: Path | None = None):
        self.base_dir = Path(base_dir or BASE_DIR)
        self.path = self.base_dir / SETTINGS_FILE_NAME

    def load(self) -> AppSettings:
        """Load settings from disk and create the file if it does not exist."""
        if not self.path.exists():
            settings = AppSettings()
            self.save(settings)
            return settings

        try:
            raw_data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            settings = AppSettings()
            self.save(settings)
            return settings

        return self._coerce(raw_data)

    def save(self, settings: AppSettings) -> None:
        """Persist settings to disk."""
        self.path.write_text(
            json.dumps(asdict(self._coerce(asdict(settings))), indent=2, sort_keys=True),
            encoding="utf-8",
        )

    def reset(self) -> AppSettings:
        """Reset the settings file back to defaults."""
        settings = AppSettings()
        self.save(settings)
        return settings

    def _coerce(self, raw_data) -> AppSettings:
        """Clamp and normalize raw settings input."""
        theme = raw_data.get("theme", DEFAULT_SETTINGS["theme"])
        if theme not in THEME_CHOICES:
            theme = DEFAULT_SETTINGS["theme"]

        layout = raw_data.get("layout", DEFAULT_SETTINGS["layout"])
        if layout not in LAYOUT_CHOICES:
            layout = DEFAULT_SETTINGS["layout"]

        density = raw_data.get("density", DEFAULT_SETTINGS["density"])
        if density not in DENSITY_CHOICES:
            density = DEFAULT_SETTINGS["density"]

        menu_width = raw_data.get("menu_width", DEFAULT_SETTINGS["menu_width"])
        try:
            menu_width = int(menu_width)
        except (TypeError, ValueError):
            menu_width = DEFAULT_SETTINGS["menu_width"]
        menu_width = max(MIN_MENU_WIDTH, min(MAX_MENU_WIDTH, menu_width))

        show_hints = bool(raw_data.get("show_hints", DEFAULT_SETTINGS["show_hints"]))

        start_section = str(raw_data.get("start_section", DEFAULT_SETTINGS["start_section"]))

        refresh_interval_ms = raw_data.get(
            "refresh_interval_ms", DEFAULT_SETTINGS["refresh_interval_ms"]
        )
        try:
            refresh_interval_ms = int(refresh_interval_ms)
        except (TypeError, ValueError):
            refresh_interval_ms = DEFAULT_REFRESH_INTERVAL_MS
        refresh_interval_ms = max(16, min(150, refresh_interval_ms))

        return AppSettings(
            theme=theme,
            layout=layout,
            density=density,
            menu_width=menu_width,
            show_hints=show_hints,
            start_section=start_section,
            refresh_interval_ms=refresh_interval_ms,
        )
