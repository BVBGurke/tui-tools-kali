"""
Settings schema catalog.

The settings screen renders from these definitions instead of hardcoding every
field inside the view logic. This makes it easier to add future preferences.
"""

from __future__ import annotations

from toolbox.configuration import (
    ASCII_HEADER_STYLES,
    DENSITY_CHOICES,
    LAYOUT_CHOICES,
    MAX_MENU_WIDTH,
    MAX_REFRESH_INTERVAL_MS,
    MIN_MENU_WIDTH,
    MIN_REFRESH_INTERVAL_MS,
    THEME_CHOICES,
)
from toolbox.models.settings import SettingField, SettingGroup


def build_setting_groups(start_sections: list[str]) -> list[SettingGroup]:
    """Build the ordered setting groups used by the settings UI."""
    appearance_fields = [
        SettingField(
            key="theme",
            label="Theme",
            group="appearance",
            field_type="choice",
            description="Controls the active color palette used by the renderer.",
            choices=list(THEME_CHOICES),
            preview_label="palette",
        ),
        SettingField(
            key="ascii_header_style",
            label="Header Style",
            group="appearance",
            field_type="choice",
            description="Changes the border characters used by the section header.",
            choices=list(ASCII_HEADER_STYLES.keys()),
            preview_label="header",
        ),
    ]

    layout_fields = [
        SettingField(
            key="layout",
            label="Layout",
            group="layout",
            field_type="choice",
            description="Balances how much width the menu tree receives.",
            choices=list(LAYOUT_CHOICES),
            preview_label="layout",
        ),
        SettingField(
            key="density",
            label="Density",
            group="layout",
            field_type="choice",
            description="Controls how much vertical breathing room sections use.",
            choices=list(DENSITY_CHOICES),
            preview_label="spacing",
        ),
        SettingField(
            key="menu_width",
            label="Menu Width",
            group="layout",
            field_type="int",
            description="Preferred width of the navigation rail.",
            min_value=MIN_MENU_WIDTH,
            max_value=MAX_MENU_WIDTH,
            step=2,
            preview_label="columns",
        ),
    ]

    behavior_fields = [
        SettingField(
            key="refresh_interval_ms",
            label="Refresh Delay",
            group="behavior",
            field_type="int",
            description="Input and redraw cadence in milliseconds.",
            min_value=MIN_REFRESH_INTERVAL_MS,
            max_value=MAX_REFRESH_INTERVAL_MS,
            step=4,
            preview_label="ms",
        ),
        SettingField(
            key="smooth_scrolling",
            label="Smooth Scroll",
            group="behavior",
            field_type="bool",
            description="Keeps the scroll model responsive across long sections.",
            preview_label="toggle",
        ),
        SettingField(
            key="show_footer_hints",
            label="Footer Hints",
            group="behavior",
            field_type="bool",
            description="Shows compact interaction hints at the bottom of the screen.",
            preview_label="toggle",
        ),
        SettingField(
            key="show_startup_overview",
            label="Startup Overview",
            group="behavior",
            field_type="bool",
            description="Keeps the dashboard useful as a landing page on launch.",
            preview_label="toggle",
        ),
        SettingField(
            key="remember_last_section",
            label="Remember Section",
            group="behavior",
            field_type="bool",
            description="Returns to the last section instead of the configured default when enabled.",
            preview_label="toggle",
        ),
    ]

    session_fields = [
        SettingField(
            key="start_section",
            label="Start Section",
            group="session",
            field_type="choice",
            description="Default section opened when no remembered section is available.",
            choices=list(start_sections),
            preview_label="section",
        ),
    ]

    return [
        SettingGroup(
            group_id="appearance",
            label="Appearance",
            description="Color palette and header style preferences.",
            fields=appearance_fields,
        ),
        SettingGroup(
            group_id="layout",
            label="Layout",
            description="Screen real-estate and spacing preferences.",
            fields=layout_fields,
        ),
        SettingGroup(
            group_id="behavior",
            label="Behavior",
            description="Refresh, guidance, and interaction toggles.",
            fields=behavior_fields,
        ),
        SettingGroup(
            group_id="session",
            label="Session",
            description="How the application restores and initializes user flow.",
            fields=session_fields,
        ),
    ]
