"""
Base section abstractions and shared document helpers.
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable

from toolbox.configuration import FOOTER_HINTS
from toolbox.models.settings import ToolboxSettings
from toolbox.services.settings_service import SettingsService
from toolbox.services.workspace_service import WorkspaceService


@dataclass
class SectionEnvironment:
    """Dependencies shared by all sections."""

    settings_service: SettingsService
    workspace_service: WorkspaceService
    get_settings: Callable[[], ToolboxSettings]
    apply_settings: Callable[[ToolboxSettings], None]
    get_section_ids: Callable[[], list[str]]


class Section:
    """Base contract for all content sections."""

    section_id = "section"
    title = "SECTION"
    subtitle = ""
    footer_hint_key = "content"

    def __init__(self, environment: SectionEnvironment):
        self.environment = environment

    def on_enter(self) -> None:
        """Called when the section becomes active."""

    def on_leave(self) -> None:
        """Called when the section loses focus or becomes inactive."""

    def build_lines(self, content_width: int) -> list[str]:
        """Return the full document body for the section."""
        return []

    def handle_command(self, command: str) -> bool:
        """Handle a normalized command. Return True if it was consumed."""
        return False

    def footer_hint(self) -> str:
        """Return the footer hint associated with the section."""
        return FOOTER_HINTS.get(self.footer_hint_key, FOOTER_HINTS["content"])

    def current_settings(self) -> ToolboxSettings:
        """Convenience accessor for active settings."""
        return self.environment.get_settings()

    def update_settings(self, settings: ToolboxSettings) -> None:
        """Apply a new runtime settings object."""
        self.environment.apply_settings(settings)

    def spacing(self, lines: int = 1) -> list[str]:
        """Return layout spacing based on the current density preference."""
        density = self.current_settings().density
        if density == "compact":
            return []
        if density == "spacious":
            return [""] * max(lines + 1, 2)
        return [""] * lines

    @staticmethod
    def card(title: str, body: str) -> list[str]:
        """Return a simple card-style text block."""
        return [
            f"[ {title} ]",
            body,
        ]

    @staticmethod
    def bullets(items: list[str], prefix: str = "-") -> list[str]:
        """Return list items with a consistent prefix."""
        return [f"{prefix} {item}" for item in items]

    @staticmethod
    def labelled_rows(rows: list[tuple[str, str]], label_width: int = 18) -> list[str]:
        """Return aligned label/value rows."""
        output: list[str] = []
        for label, value in rows:
            output.append(f"{label:<{label_width}} {value}")
        return output

    @staticmethod
    def section_block(title: str, lines: list[str]) -> list[str]:
        """Return a titled block."""
        result = [title]
        result.extend(lines)
        return result
