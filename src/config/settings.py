from __future__ import annotations

from dataclasses import dataclass, replace
from pathlib import Path
from typing import Iterable

from src.core.filesystem import read_json, write_json
from .metadata import (
    ASCII_HEADER_STYLES,
    DEFAULT_SETTINGS,
    DENSITY_CHOICES,
    LAYOUT_CHOICES,
    THEME_CHOICES,
)
from .paths import SETTINGS_PATH


@dataclass
class ToolboxSettings:
    theme: str = DEFAULT_SETTINGS["theme"]
    layout: str = DEFAULT_SETTINGS["layout"]
    density: str = DEFAULT_SETTINGS["density"]
    menu_width: int = DEFAULT_SETTINGS["menu_width"]
    show_footer_hints: bool = DEFAULT_SETTINGS["show_footer_hints"]
    show_startup_overview: bool = DEFAULT_SETTINGS["show_startup_overview"]
    remember_last_section: bool = DEFAULT_SETTINGS["remember_last_section"]
    start_section: str = DEFAULT_SETTINGS["start_section"]
    refresh_interval_ms: int = DEFAULT_SETTINGS["refresh_interval_ms"]
    smooth_scrolling: bool = DEFAULT_SETTINGS["smooth_scrolling"]
    ascii_header_style: str = DEFAULT_SETTINGS["ascii_header_style"]

    def to_dict(self) -> dict[str, object]:
        return {
            "theme": self.theme,
            "layout": self.layout,
            "density": self.density,
            "menu_width": self.menu_width,
            "show_footer_hints": self.show_footer_hints,
            "show_startup_overview": self.show_startup_overview,
            "remember_last_section": self.remember_last_section,
            "start_section": self.start_section,
            "refresh_interval_ms": self.refresh_interval_ms,
            "smooth_scrolling": self.smooth_scrolling,
            "ascii_header_style": self.ascii_header_style,
        }


class SettingsService:
    """Load, validate, and persist application settings."""

    def __init__(self, path: Path = SETTINGS_PATH):
        self.path = path

    def load(self) -> ToolboxSettings:
        payload = read_json(self.path, default=DEFAULT_SETTINGS)
        if not payload:
            payload = DEFAULT_SETTINGS
        settings = self.coerce(payload)
        self.save(settings)
        return settings

    def save(self, settings: ToolboxSettings) -> None:
        write_json(self.path, settings.to_dict())

    def reset(self) -> ToolboxSettings:
        settings = ToolboxSettings()
        self.save(settings)
        return settings

    def remember_section(self, settings: ToolboxSettings, section_id: str) -> ToolboxSettings:
        if not settings.remember_last_section:
            return settings
        updated = replace(settings, start_section=section_id)
        self.save(updated)
        return updated

    def update_field(self, settings: ToolboxSettings, key: str, value) -> ToolboxSettings:
        if not hasattr(settings, key):
            return settings
        updated = replace(settings, **{key: value})
        updated = self.coerce(updated.to_dict())
        self.save(updated)
        return updated

    def coerce(self, payload: dict[str, object]) -> ToolboxSettings:
        theme = str(payload.get("theme", DEFAULT_SETTINGS["theme"]))
        if theme not in THEME_CHOICES:
            theme = DEFAULT_SETTINGS["theme"]

        layout = str(payload.get("layout", DEFAULT_SETTINGS["layout"]))
        if layout not in LAYOUT_CHOICES:
            layout = DEFAULT_SETTINGS["layout"]

        density = str(payload.get("density", DEFAULT_SETTINGS["density"]))
        if density not in DENSITY_CHOICES:
            density = DEFAULT_SETTINGS["density"]

        header_style = str(payload.get("ascii_header_style", DEFAULT_SETTINGS["ascii_header_style"]))
        if header_style not in ASCII_HEADER_STYLES:
            header_style = DEFAULT_SETTINGS["ascii_header_style"]

        menu_width = self._coerce_int(payload.get("menu_width", DEFAULT_SETTINGS["menu_width"]), 24, 40, DEFAULT_SETTINGS["menu_width"])
        refresh_interval_ms = self._coerce_int(payload.get("refresh_interval_ms", DEFAULT_SETTINGS["refresh_interval_ms"]), 16, 160, DEFAULT_SETTINGS["refresh_interval_ms"])

        return ToolboxSettings(
            theme=theme,
            layout=layout,
            density=density,
            menu_width=menu_width,
            show_footer_hints=bool(payload.get("show_footer_hints", DEFAULT_SETTINGS["show_footer_hints"])),
            show_startup_overview=bool(payload.get("show_startup_overview", DEFAULT_SETTINGS["show_startup_overview"])),
            remember_last_section=bool(payload.get("remember_last_section", DEFAULT_SETTINGS["remember_last_section"])),
            start_section=str(payload.get("start_section", DEFAULT_SETTINGS["start_section"])),
            refresh_interval_ms=refresh_interval_ms,
            smooth_scrolling=bool(payload.get("smooth_scrolling", DEFAULT_SETTINGS["smooth_scrolling"])),
            ascii_header_style=header_style,
        )

    @staticmethod
    def _coerce_int(raw_value, minimum: int, maximum: int, fallback: int) -> int:
        try:
            value = int(raw_value)
        except (TypeError, ValueError):
            value = fallback
        return max(minimum, min(maximum, value))
