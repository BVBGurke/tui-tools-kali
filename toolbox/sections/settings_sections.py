"""
Settings-related sections.
"""

from __future__ import annotations

import json
from pathlib import Path

from toolbox.configuration import SETTINGS_PATH
from toolbox.content import build_setting_groups
from toolbox.keys import KEY_ACTIVATE, KEY_MENU_LEFT, KEY_MENU_RIGHT, KEY_REFRESH, KEY_SCROLL_DOWN, KEY_SCROLL_UP
from toolbox.sections.base import Section


class SettingsOverviewSection(Section):
    """Overview of the settings subsystem."""

    section_id = "settings:overview"
    title = "SETTINGS OVERVIEW"
    subtitle = "Preferences are persisted in a real JSON file and editable in-app"

    def build_lines(self, content_width: int) -> list[str]:
        settings = self.current_settings()
        groups = build_setting_groups(self.environment.get_section_ids())
        lines = [
            f"Settings file: {SETTINGS_PATH}",
            "This application validates settings before saving them and applies changes immediately where possible.",
        ]
        lines.extend(self.spacing())
        lines.extend(
            self.labelled_rows(
                [
                    ("Theme", settings.theme),
                    ("Layout", settings.layout),
                    ("Density", settings.density),
                    ("Menu width", str(settings.menu_width)),
                    ("Refresh delay", f"{settings.refresh_interval_ms} ms"),
                    ("Remember last", str(settings.remember_last_section)),
                    ("Start section", settings.start_section),
                    ("Smooth scrolling", str(settings.smooth_scrolling)),
                ]
            )
        )
        lines.extend(self.spacing())
        lines.append("Editable groups")
        for group in groups:
            lines.append(f"- {group.label}: {group.description}")
            for field in group.fields:
                lines.append(f"  {field.label} -> {field.description}")
        return lines


class SettingsEditorSection(Section):
    """Interactive settings editor."""

    section_id = "settings:editor"
    title = "SETTINGS EDITOR"
    subtitle = "Use arrow keys to select and change values. Changes are written immediately."
    footer_hint_key = "settings"

    def __init__(self, environment):
        super().__init__(environment)
        self.selected_index = 0

    def handle_command(self, command: str) -> bool:
        fields = self._flat_fields()
        if not fields:
            return False

        if command == KEY_SCROLL_UP:
            self.selected_index = (self.selected_index - 1) % len(fields)
            return True
        if command == KEY_SCROLL_DOWN:
            self.selected_index = (self.selected_index + 1) % len(fields)
            return True
        if command == KEY_MENU_LEFT:
            self._change_selected(-1)
            return True
        if command in (KEY_MENU_RIGHT, KEY_ACTIVATE):
            self._change_selected(1)
            return True
        if command == KEY_REFRESH:
            settings = self.environment.settings_service.reset()
            self.update_settings(settings)
            self.selected_index = 0
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        settings = self.current_settings()
        groups = build_setting_groups(self.environment.get_section_ids())
        flat_fields = self._flat_fields()
        self.selected_index = max(0, min(self.selected_index, max(0, len(flat_fields) - 1)))

        lines = [f"Settings file: {SETTINGS_PATH}", "Changes apply immediately after every adjustment."]
        lines.extend(self.spacing())

        absolute_index = 0
        for group in groups:
            lines.append(group.label)
            lines.append(f"  {group.description}")
            for field in group.fields:
                prefix = ">" if absolute_index == self.selected_index else " "
                value = getattr(settings, field.key)
                lines.append(
                    f"{prefix} {field.label:<18} {str(value):<18} {field.description}"
                )
                absolute_index += 1
            lines.extend(self.spacing())

        lines.append("JSON preview")
        lines.extend(json.dumps(settings.to_dict(), indent=2).splitlines())
        return lines

    def _flat_fields(self):
        fields = []
        for group in build_setting_groups(self.environment.get_section_ids()):
            fields.extend(group.fields)
        return fields

    def _change_selected(self, direction: int) -> None:
        fields = self._flat_fields()
        if not fields:
            return
        field = fields[self.selected_index]
        settings = self.current_settings()
        current_value = getattr(settings, field.key)
        service = self.environment.settings_service

        if field.field_type == "choice":
            next_value = service.cycle_choice(current_value, field.choices, direction)
        elif field.field_type == "bool":
            next_value = not bool(current_value)
        elif field.field_type == "int":
            next_value = int(current_value) + (field.step * direction)
        else:
            return

        updated = service.update_field(settings, field.key, next_value)
        self.update_settings(updated)


class SettingsFileSection(Section):
    """Raw JSON preview section."""

    section_id = "settings:file"
    title = "RAW SETTINGS JSON"
    subtitle = "Readable view of the persisted configuration file"

    def build_lines(self, content_width: int) -> list[str]:
        path = Path(SETTINGS_PATH)
        lines = [f"File path: {path}"]
        lines.extend(self.spacing())
        try:
            lines.extend(path.read_text(encoding="utf-8").splitlines())
        except OSError as exc:
            lines.append(f"Unable to read settings file: {exc}")
        return lines
