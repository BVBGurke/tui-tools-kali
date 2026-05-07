"""
Settings persistence and validation.
"""

from __future__ import annotations

import json
from dataclasses import replace
from typing import Iterable

from toolbox.configuration import (
    ASCII_HEADER_STYLES,
    DEFAULT_SETTINGS,
    DEFAULT_MENU_WIDTH,
    DEFAULT_REFRESH_INTERVAL_MS,
    DENSITY_CHOICES,
    LAYOUT_CHOICES,
    MAX_MENU_WIDTH,
    MAX_REFRESH_INTERVAL_MS,
    MIN_MENU_WIDTH,
    MIN_REFRESH_INTERVAL_MS,
    SETTINGS_PATH,
    THEME_CHOICES,
)
from toolbox.models.settings import ToolboxSettings


class SettingsService:
    """Load, validate, save, and mutate application settings."""

    def __init__(self, path=SETTINGS_PATH):
        self.path = path

    def load(self) -> ToolboxSettings:
        """Load settings from disk, creating defaults when needed."""
        if not self.path.exists():
            settings = ToolboxSettings()
            self.save(settings)
            return settings

        try:
            payload = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            settings = ToolboxSettings()
            self.save(settings)
            return settings

        return self.coerce(payload)

    def save(self, settings: ToolboxSettings) -> None:
        """Persist settings to the JSON file."""
        self.path.write_text(
            json.dumps(self.coerce(settings.to_dict()).to_dict(), indent=2, sort_keys=True),
            encoding="utf-8",
        )

    def reset(self) -> ToolboxSettings:
        """Restore default settings and persist them."""
        settings = ToolboxSettings()
        self.save(settings)
        return settings

    def remember_section(self, settings: ToolboxSettings, section_id: str) -> ToolboxSettings:
        """Persist a new start section when the user wants session memory."""
        if not settings.remember_last_section:
            return settings
        updated = replace(settings, start_section=section_id)
        self.save(updated)
        return updated

    def update_field(self, settings: ToolboxSettings, key: str, value) -> ToolboxSettings:
        """Update one field, validate the result, and persist it."""
        if not hasattr(settings, key):
            return settings

        updated = replace(settings, **{key: value})
        updated = self.coerce(updated.to_dict())
        self.save(updated)
        return updated

    def coerce(self, payload: dict) -> ToolboxSettings:
        """Coerce raw dictionary data into a valid settings object."""
        theme = payload.get("theme", DEFAULT_SETTINGS["theme"])
        if theme not in THEME_CHOICES:
            theme = DEFAULT_SETTINGS["theme"]

        layout = payload.get("layout", DEFAULT_SETTINGS["layout"])
        if layout not in LAYOUT_CHOICES:
            layout = DEFAULT_SETTINGS["layout"]

        density = payload.get("density", DEFAULT_SETTINGS["density"])
        if density not in DENSITY_CHOICES:
            density = DEFAULT_SETTINGS["density"]

        header_style = payload.get("ascii_header_style", DEFAULT_SETTINGS["ascii_header_style"])
        if header_style not in ASCII_HEADER_STYLES:
            header_style = DEFAULT_SETTINGS["ascii_header_style"]

        menu_width = self._coerce_int(
            payload.get("menu_width", DEFAULT_MENU_WIDTH),
            minimum=MIN_MENU_WIDTH,
            maximum=MAX_MENU_WIDTH,
            fallback=DEFAULT_MENU_WIDTH,
        )

        refresh_interval_ms = self._coerce_int(
            payload.get("refresh_interval_ms", DEFAULT_REFRESH_INTERVAL_MS),
            minimum=MIN_REFRESH_INTERVAL_MS,
            maximum=MAX_REFRESH_INTERVAL_MS,
            fallback=DEFAULT_REFRESH_INTERVAL_MS,
        )

        return ToolboxSettings(
            theme=theme,
            layout=layout,
            density=density,
            menu_width=menu_width,
            show_footer_hints=bool(
            payload.get(
                "show_footer_hints",
                payload.get("show_hints", DEFAULT_SETTINGS["show_footer_hints"]),
            )
        ),
        show_startup_overview=bool(payload.get("show_startup_overview", DEFAULT_SETTINGS["show_startup_overview"])),
            remember_last_section=bool(payload.get("remember_last_section", DEFAULT_SETTINGS["remember_last_section"])),
            start_section=str(payload.get("start_section", DEFAULT_SETTINGS["start_section"])),
            refresh_interval_ms=refresh_interval_ms,
            smooth_scrolling=bool(payload.get("smooth_scrolling", DEFAULT_SETTINGS["smooth_scrolling"])),
            ascii_header_style=header_style,
        )

    def cycle_choice(self, current_value: str, choices: Iterable[str], direction: int) -> str:
        """Cycle through a finite list of values."""
        values = list(choices)
        if not values:
            return current_value
        if current_value not in values:
            return values[0]
        index = values.index(current_value)
        return values[(index + direction) % len(values)]

    @staticmethod
    def _coerce_int(raw_value, minimum: int, maximum: int, fallback: int) -> int:
        try:
            value = int(raw_value)
        except (TypeError, ValueError):
            value = fallback
        return max(minimum, min(maximum, value))
