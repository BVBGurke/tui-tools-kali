"""
Settings and settings-schema models.

The application stores a compact JSON file on disk, but the runtime uses
typed dataclasses so sections and renderers do not manipulate raw dicts.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass, field

from toolbox.configuration import DEFAULT_SETTINGS


@dataclass
class ToolboxSettings:
    """Persisted user preferences that influence layout and behavior."""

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

    def to_dict(self) -> dict:
        """Serialize settings as a dictionary."""
        return asdict(self)


@dataclass
class SettingField:
    """Editable field used by the in-app settings UI."""

    key: str
    label: str
    group: str
    field_type: str
    description: str
    choices: list[str] = field(default_factory=list)
    min_value: int | None = None
    max_value: int | None = None
    step: int = 1
    placeholder: str = ""
    preview_label: str = ""


@dataclass
class SettingGroup:
    """Group of related settings fields shown in the UI."""

    group_id: str
    label: str
    description: str
    fields: list[SettingField] = field(default_factory=list)

    def field_keys(self) -> list[str]:
        """Return the keys owned by the group."""
        return [field.key for field in self.fields]
