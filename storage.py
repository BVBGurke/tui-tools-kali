"""
Helpers for the managed workspace folder structure.
"""

from __future__ import annotations

from pathlib import Path

from constants import BASE_DIR, TOOL_DATA_DIR_NAME

STORAGE_LAYOUT = {
    "exploits": ["linux", "windows", "web", "local"],
    "payloads": ["shells", "web", "staged", "custom"],
    "scans": ["quick", "full", "notes"],
    "wordlists": ["users", "passwords", "custom"],
    "loot": ["creds", "hashes", "files"],
    "notes": ["targets", "findings", "ideas"],
    "scripts": ["recon", "privesc", "helpers"],
}


def get_storage_root() -> Path:
    """Return the managed workspace root."""
    return BASE_DIR / TOOL_DATA_DIR_NAME


def ensure_storage_layout() -> Path:
    """Create the managed workspace tree if it does not exist yet."""
    root = get_storage_root()
    root.mkdir(parents=True, exist_ok=True)

    for category, subfolders in STORAGE_LAYOUT.items():
        category_path = root / category
        category_path.mkdir(exist_ok=True)
        for subfolder in subfolders:
            (category_path / subfolder).mkdir(exist_ok=True)

    return root


def get_workspace_snapshot() -> list[dict]:
    """Return a compact summary for each managed category."""
    ensure_storage_layout()
    snapshot = []

    for category, subfolders in STORAGE_LAYOUT.items():
        category_path = get_storage_root() / category
        files = [item for item in category_path.rglob("*") if item.is_file()]
        snapshot.append(
            {
                "category": category,
                "path": category_path,
                "subfolders": list(subfolders),
                "file_count": len(files),
            }
        )

    return snapshot


def get_category_snapshot(category: str) -> dict:
    """Return full details for a single workspace category."""
    ensure_storage_layout()
    category = category.lower()
    if category not in STORAGE_LAYOUT:
        raise KeyError(f"Unknown category: {category}")

    category_path = get_storage_root() / category
    files = sorted(item for item in category_path.rglob("*") if item.is_file())

    subfolder_summary = []
    for subfolder in STORAGE_LAYOUT[category]:
        subfolder_path = category_path / subfolder
        subfolder_files = sorted(item for item in subfolder_path.rglob("*") if item.is_file())
        subfolder_summary.append(
            {
                "name": subfolder,
                "path": subfolder_path,
                "file_count": len(subfolder_files),
                "files": [item.relative_to(category_path).as_posix() for item in subfolder_files[:5]],
            }
        )

    return {
        "category": category,
        "path": category_path,
        "file_count": len(files),
        "files": [item.relative_to(category_path).as_posix() for item in files[:10]],
        "subfolders": subfolder_summary,
    }
