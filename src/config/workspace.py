from __future__ import annotations

from pathlib import Path

from src.core.filesystem import ensure_directory
from .metadata import WORKSPACE_LAYOUT
from .paths import WORKSPACE_ROOT


class WorkspaceService:
    """Ensure the workspace tree and summarize managed folders."""

    def __init__(self, root: Path = WORKSPACE_ROOT):
        self.root = root

    def ensure_layout(self) -> Path:
        ensure_directory(self.root)
        for category, subfolders in WORKSPACE_LAYOUT.items():
            category_path = self.root / category
            ensure_directory(category_path)
            for subfolder in subfolders:
                ensure_directory(category_path / subfolder)
        return self.root

    def get_root_summary_lines(self) -> list[str]:
        self.ensure_layout()
        lines: list[str] = [f"Workspace root: {self.root}", "Categories:"]
        for category, subfolders in WORKSPACE_LAYOUT.items():
            category_path = self.root / category
            count = sum(1 for _ in category_path.rglob("*") if _.is_file())
            status = f"{count} files" if count else "ready and empty"
            lines.append(f"  - {category}: {status}")
        return lines
