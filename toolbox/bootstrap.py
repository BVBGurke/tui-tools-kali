"""
Launch helpers for the rebuilt toolbox.
"""

from __future__ import annotations

import sys

from toolbox.configuration import SETTINGS_PATH, WORKSPACE_ROOT
from toolbox.services import SettingsService, WorkspaceService

try:
    import curses
except ModuleNotFoundError:
    curses = None


def launch() -> int:
    """Launch the application and return an exit code."""
    WorkspaceService().ensure_layout()
    SettingsService().load()

    if curses is None:
        print(
            "This application requires Python's curses module. "
            "On Windows, run it inside WSL/Linux or install the 'windows-curses' package."
        )
        print(f"Settings file prepared at: {SETTINGS_PATH}")
        print(f"Workspace root prepared at: {WORKSPACE_ROOT}")
        return 1

    from toolbox.app import ToolboxApplication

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


if __name__ == "__main__":
    raise SystemExit(launch())
