from __future__ import annotations

import json
from pathlib import Path
from typing import Any


def ensure_directory(path: Path) -> Path:
    """Create a directory path if it does not already exist."""
    path.mkdir(parents=True, exist_ok=True)
    return path


def read_json(path: Path, default: dict[str, Any] | None = None) -> dict[str, Any]:
    """Read a JSON file and return a dictionary payload."""
    if not path.exists():
        return default or {}
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return default or {}


def write_json(path: Path, payload: dict[str, Any]) -> None:
    """Write a dictionary as formatted JSON to disk."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(payload, indent=2, sort_keys=True), encoding="utf-8")


def path_is_ready(path: Path) -> bool:
    """Return True if the target path exists and is accessible."""
    return path.exists() and path.parent.exists()
