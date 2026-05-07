from __future__ import annotations

import sys

from src.config.settings import SettingsService
from src.config.workspace import WorkspaceService

try:
    import curses
except ModuleNotFoundError:
    curses = None


def launch() -> int:
    workspace_service = WorkspaceService()
    settings_service = SettingsService()

    workspace_service.ensure_layout()
    settings_service.load()

    if curses is None:
        print("This application requires Python's curses module.")
        print(f"Settings path: {settings_service.path}")
        print(f"Workspace root: {workspace_service.root}")
        return 1

    from src.tui.app import ToolboxApplication

    def _main(stdscr):
        app = ToolboxApplication()
        try:
            app.run(stdscr)
        finally:
            app.cleanup()

    try:
        curses.wrapper(_main)
    except KeyboardInterrupt:
        print("\nExiting...")
        return 0
    return 0
