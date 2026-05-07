from __future__ import annotations

from src.config.metadata import WORKSPACE_LAYOUT
from src.config.paths import APP_NAME, APP_TAGLINE
from src.config.settings import SettingsService
from src.config.workspace import WorkspaceService
from src.tui.framework import TUIFramework
from src.tui.widgets import MenuItem


class ToolboxApplication:
    """Curses-based toolbox application using the new keyboard-first framework."""

    def __init__(self):
        self.settings_service = SettingsService()
        self.workspace_service = WorkspaceService()
        self.workspace_service.ensure_layout()
        self.settings = self.settings_service.load()
        self.menu_items = self._build_menu_items()
        self.framework = TUIFramework(
            title=APP_NAME,
            tagline=APP_TAGLINE,
            menu_items=self.menu_items,
            content_provider=self._render_active_content,
            settings=self.settings,
            on_reload=self._reload_settings,
        )

    def run(self, stdscr) -> None:
        self.framework.run(stdscr)

    def cleanup(self) -> None:
        pass

    def _build_menu_items(self) -> list[MenuItem]:
        return [
            MenuItem(id=category, label=category.capitalize(), description="Workspace category")
            for category in WORKSPACE_LAYOUT
        ]

    def _reload_settings(self) -> None:
        self.settings = self.settings_service.load()
        self.framework.settings = self.settings

    def _render_active_content(self, category_id: str, width: int, height: int) -> list[str]:
        lines = [f"Workspace category: {category_id}", "", f"Root path: {self.workspace_service.root}", ""]
        lines.append("Subfolders:")
        for folder in WORKSPACE_LAYOUT.get(category_id, []):
            lines.append(f"  - {folder}")
        lines.append("")
        lines.append("Keyboard hints:")
        lines.append("  - TAB: switch focus")
        lines.append("  - UP/DOWN: move selection or scroll")
        lines.append("  - R: reload settings")
        lines.append("  - Q: quit")
        return lines[: max(0, height)]
