from __future__ import annotations

import subprocess
from pathlib import Path

from src.tui.framework import TUIFramework

TERMINAL_COMMANDS_PATH = Path(__file__).parent.parent.parent / "terminal_commands.txt"


def load_terminal_commands() -> dict[str, str]:
    """Lädt Befehle aus terminal_commands.txt."""
    commands = {}
    try:
        content = TERMINAL_COMMANDS_PATH.read_text(encoding="utf-8")
        for line in content.splitlines():
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split(None, 1)
            if len(parts) >= 2:
                key, value = parts
                commands[key.strip()] = value.strip()
    except Exception:
        pass
    return commands


def content_provider_execute_command(
    command_id: str,
    width: int,
    height: int,
) -> list[str]:
    """Content provider für execute_command."""
    commands = load_terminal_commands()
    command = commands.get(command_id)
    if not command:
        return [f"Unknown command: {command_id}"]
    if command_id == "clear":
        return []
    result = TUIFramework._execute_command(command)
    lines = result.stdout.strip().splitlines() if result.stdout else []
    if result.stderr:
        lines.extend(result.stderr.strip().splitlines())
    return lines[:height - 2]


def content_provider_file_viewer(
    filename: str,
    width: int,
    height: int,
) -> list[str]:
    """Content provider für dateibasierte Tools."""
    try:
        path = Path(filename)
        if not path.exists():
            return [f"Error: File not found: {filename}"]
        content = path.read_text(encoding="utf-8")
        lines = content.splitlines()
        return lines[:height - 2]
    except Exception as e:
        return [f"Error reading file: {e}"]


def content_provider_help(
    topic: str,
    width: int,
    height: int,
) -> list[str]:
    """Content provider für Help-Themen."""
    topic_lower = topic.lower()
    help_text = {
        "about": """TUI Tools Framework
----------------------
Ein TUI-Framework für die Erstellung von terminalbasierten Werkzeugen.

Mögliche Befehle:
  execute_command  - Startet einen Kommandozeilenbefehl
  file_viewer      - Zeigt einen Dateiinhalt an
  help             - Zeigt Hilfe-Informationen
  clear            - Reinigt den Inhalt

Steuerung:
  TAB           Fokus wechseln zwischen Menü und Inhalt
  UP/DOWN       Navigation im Menü
  PGUP/PGDN     Scrollen im Inhalt
  HOME/END      Scrollen zum Anfang/Ende
  r             Neuladen
  q             Beenden
""",
        "tools": """Verfügbare Tools:
------------------
- execute_command: Startet Systemkommandos
- file_viewer: Zeigt Dateiinhalt an
- help: Zeigt Hilfedokumentation

Falls keine Tools aktiv sind, können Tools über toolbox/plugins/ registriert werden.
""",
    }
    text = help_text.get(topic_lower, "Unknown help topic.")
    lines = text.splitlines()
    return lines[:height - 2]