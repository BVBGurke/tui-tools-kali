"""
Section controllers for the modular, scrollable TUI.
"""

from __future__ import annotations

import curses
import json
import threading
import time
from dataclasses import asdict, dataclass, replace
from typing import Callable

from constants import APP_NAME, DENSITY_CHOICES, LAYOUT_CHOICES, THEME_CHOICES
from logger import ThreadSafeLogger
from settings import AppSettings, SettingsManager
from storage import get_category_snapshot, get_storage_root, get_workspace_snapshot


def _gap_lines(settings: AppSettings, count: int = 1) -> list[str]:
    """Return spacing lines based on the configured density."""
    if settings.density == "compact":
        return []
    return [""] * count


class Section:
    """Base contract for every content section."""

    section_id = "section"
    title = "SECTION"
    subtitle = ""

    def on_enter(self) -> None:
        """Called when the section becomes active."""

    def on_leave(self) -> None:
        """Called when the section is left."""

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        """Return the full scrollable body for the section."""
        return []

    def handle_input(self, key: int) -> bool:
        """Return True when the section consumes the key press."""
        return False

    def get_help_text(self) -> str:
        """Footer text while this section is active."""
        return "UP/DOWN: Scroll | TAB: Menu | q: Exit"


class DashboardSection(Section):
    """Landing page with tool summary and settings."""

    section_id = "dashboard"
    title = "DASHBOARD"
    subtitle = "Overview of Kali Tools, active preferences, and quick actions"

    def __init__(self, get_settings: Callable[[], AppSettings], settings_manager: SettingsManager):
        self.get_settings = get_settings
        self.settings_manager = settings_manager

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        from constants import TOOLS
        
        lines = [
            f"Welcome to {APP_NAME}.",
            "The interface is content-first: browse tools seamlessly.",
        ]
        lines.extend(_gap_lines(settings))
        lines.extend(
            [
                "Quick actions",
                "  - Browse Kali Tools by category.",
                "  - Review tool descriptions quickly without leaving the app.",
                "  - Open Preferences -> UI Settings to edit the settings file from inside the app.",
            ]
        )
        lines.extend(_gap_lines(settings))
        lines.append(f"Settings file: {self.settings_manager.path}")
        lines.append(
            "Active preferences: "
            f"theme={settings.theme}, layout={settings.layout}, density={settings.density}, "
            f"menu_width={settings.menu_width}, refresh={settings.refresh_interval_ms}ms"
        )
        lines.extend(_gap_lines(settings))
        lines.append("Tools Summary")
        for cat, tools in TOOLS.items():
            lines.append(f"  - {cat}: {len(tools)} tools")
        return lines


class ToolCategorySection(Section):
    """View for a specific Kali Tools category."""

    def __init__(self, category_name: str):
        from constants import TOOLS
        self.category_name = category_name
        self.section_id = f"category:{category_name.lower().replace(' ', '_').replace('&', 'and')}"
        self.title = category_name.upper()
        self.subtitle = "List of tools"
        self.tools = TOOLS[category_name]
        self.selected_index = 0

    def handle_input(self, key: int) -> bool:
        if key == curses.KEY_UP:
            self.selected_index = max(0, self.selected_index - 1)
            return True
        if key == curses.KEY_DOWN:
            self.selected_index = min(len(self.tools) - 1, self.selected_index + 1)
            return True
        return False

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        lines = [f"{self.category_name} Tools:"]
        lines.extend(_gap_lines(settings))
        for i, t in enumerate(self.tools):
            prefix = ">" if i == self.selected_index else " "
            lines.append(f"{prefix} {t['name']:<16} - {t['desc']}")
        
        lines.extend(_gap_lines(settings, count=2))
        lines.append("Note: Command execution in TUI is mock-only. Use the GTK GUI for real execution.")
        return lines

    def get_help_text(self) -> str:
        return "UP/DOWN: Select | TAB: Menu | q: Exit"


@dataclass
class SettingField:
    """Definition for one editable setting row."""

    key: str
    label: str
    kind: str
    description: str
    choices: list[str] | None = None
    min_value: int | None = None
    max_value: int | None = None
    step: int = 1


class SettingsSection(Section):
    """Editable settings page that persists changes to the JSON file."""

    section_id = "settings:ui"
    title = "UI SETTINGS"
    subtitle = "Edit the JSON config directly from inside the application"

    def __init__(
        self,
        settings_manager: SettingsManager,
        get_settings: Callable[[], AppSettings],
        apply_settings: Callable[[AppSettings], None],
        get_start_section_choices: Callable[[], list[str]],
    ):
        self.settings_manager = settings_manager
        self.get_settings = get_settings
        self.apply_settings = apply_settings
        self.get_start_section_choices = get_start_section_choices
        self.selected_index = 0

    def handle_input(self, key: int) -> bool:
        fields = self._fields()
        if key == curses.KEY_UP:
            self.selected_index = (self.selected_index - 1) % len(fields)
            return True
        if key == curses.KEY_DOWN:
            self.selected_index = (self.selected_index + 1) % len(fields)
            return True
        if key == curses.KEY_LEFT:
            self._change_selected(-1)
            return True
        if key == curses.KEY_RIGHT:
            self._change_selected(1)
            return True
        if key in (10, 13, curses.KEY_ENTER):
            self._change_selected(1)
            return True
        if key in (ord("r"), ord("R")):
            settings = self.settings_manager.reset()
            self.apply_settings(settings)
            self.selected_index = 0
            return True
        return False

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        fields = self._fields()
        lines = [
            f"Settings file: {self.settings_manager.path}",
            "Changes are saved immediately from this screen.",
            "",
            "Editable fields",
        ]

        for index, field in enumerate(fields):
            prefix = ">" if index == self.selected_index else " "
            value = getattr(settings, field.key)
            lines.append(f"{prefix} {field.label:<16} {str(value):<14} {field.description}")

        lines.extend(_gap_lines(settings, count=2))
        lines.append("JSON preview")
        lines.extend(json.dumps(asdict(settings), indent=2).splitlines())
        return lines

    def get_help_text(self) -> str:
        return "UP/DOWN: Select | LEFT/RIGHT: Change | PgUp/PgDn: Scroll | r: Reset | TAB: Menu | q: Exit"

    def _fields(self) -> list[SettingField]:
        return [
            SettingField("theme", "Theme", "choice", "Color palette", list(THEME_CHOICES)),
            SettingField("layout", "Layout", "choice", "Navigation balance", list(LAYOUT_CHOICES)),
            SettingField("density", "Density", "choice", "Content spacing", list(DENSITY_CHOICES)),
            SettingField("menu_width", "Menu Width", "int", "Navigation width", min_value=22, max_value=38, step=2),
            SettingField("show_hints", "Footer Hints", "bool", "Show shortcut hints"),
            SettingField(
                "start_section",
                "Start Section",
                "choice",
                "Section opened on launch",
                self.get_start_section_choices(),
            ),
            SettingField(
                "refresh_interval_ms",
                "Refresh (ms)",
                "int",
                "Input/render pace",
                min_value=16,
                max_value=150,
                step=5,
            ),
        ]

    def _change_selected(self, direction: int) -> None:
        settings = self.get_settings()
        field = self._fields()[self.selected_index]
        current_value = getattr(settings, field.key)

        if field.kind == "choice":
            choices = field.choices or []
            if not choices:
                return
            if current_value not in choices:
                next_value = choices[0]
            else:
                next_index = (choices.index(current_value) + direction) % len(choices)
                next_value = choices[next_index]
        elif field.kind == "bool":
            next_value = not bool(current_value)
        elif field.kind == "int":
            next_value = int(current_value) + (field.step * direction)
            if field.min_value is not None:
                next_value = max(field.min_value, next_value)
            if field.max_value is not None:
                next_value = min(field.max_value, next_value)
        else:
            return

        updated = replace(settings, **{field.key: next_value})
        self.settings_manager.save(updated)
        self.apply_settings(updated)


class AboutSection(Section):
    """Static section describing the rebuilt application."""

    section_id = "about"
    title = "ABOUT THIS BUILD"
    subtitle = "Architecture and UX goals for the rebuilt interface"

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        return [
            "This rebuild focuses on usability first:",
            "  - the old right-side execution panel is gone",
            "  - the main content area scrolls naturally",
            "  - navigation is grouped into expandable menus",
            "  - settings persist in a real JSON file and can be edited in-app",
            "",
            "The code is split into settings, menu, sections, storage, and UI layers so new features can be added without rewriting the shell.",
        ]


def build_sections(
    settings_manager: SettingsManager,
    get_settings: Callable[[], AppSettings],
    apply_settings: Callable[[AppSettings], None],
    get_start_section_choices: Callable[[], list[str]],
) -> dict[str, Section]:
    """Create the section registry for the app."""
    from constants import TOOLS
    
    sections: dict[str, Section] = {
        "dashboard": DashboardSection(get_settings, settings_manager),
    }
    
    for cat in TOOLS.keys():
        sec = ToolCategorySection(cat)
        sections[sec.section_id] = sec
        
    sections["settings:ui"] = SettingsSection(
        settings_manager=settings_manager,
        get_settings=get_settings,
        apply_settings=apply_settings,
        get_start_section_choices=get_start_section_choices,
    )
    sections["about"] = AboutSection()
    return sections
