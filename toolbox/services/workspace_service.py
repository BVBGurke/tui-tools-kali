"""
Workspace filesystem service.
"""

from __future__ import annotations

from datetime import datetime
from pathlib import Path

from toolbox.configuration import WORKSPACE_LAYOUT, WORKSPACE_ROOT
from toolbox.content import WORKSPACE_CATEGORY_CATALOG
from toolbox.models.workspace import (
    WorkspaceCategorySnapshot,
    WorkspaceFilePreview,
    WorkspaceSnapshot,
)


class WorkspaceService:
    """Ensure and summarize the managed workspace tree."""

    def __init__(self, root: Path = WORKSPACE_ROOT):
        self.root = root

    def ensure_layout(self) -> Path:
        """Create the root workspace and known subfolders."""
        self.root.mkdir(parents=True, exist_ok=True)
        for category, subfolders in WORKSPACE_LAYOUT.items():
            category_path = self.root / category
            category_path.mkdir(exist_ok=True)
            for subfolder in subfolders:
                (category_path / subfolder).mkdir(exist_ok=True)
        return self.root

    def build_snapshot(self) -> WorkspaceSnapshot:
        """Return a full snapshot of the workspace."""
        self.ensure_layout()
        categories = [self.get_category_snapshot(category_id) for category_id in WORKSPACE_LAYOUT]
        return WorkspaceSnapshot(root_path=self.root, categories=categories)

    def get_category_snapshot(self, category_id: str) -> WorkspaceCategorySnapshot:
        """Return one category snapshot with previews and documentation copy."""
        self.ensure_layout()
        if category_id not in WORKSPACE_LAYOUT:
            raise KeyError(f"Unknown workspace category: {category_id}")

        category_path = self.root / category_id
        meta = WORKSPACE_CATEGORY_CATALOG[category_id]
        files = [path for path in category_path.rglob("*") if path.is_file()]
        files.sort(key=lambda path: path.stat().st_mtime if path.exists() else 0, reverse=True)
        preview_files = [self._build_preview(category_path, path) for path in files[:8]]

        return WorkspaceCategorySnapshot(
            category_id=category_id,
            label=meta["label"],
            description=meta["description"],
            path=category_path,
            subfolders=list(meta["subfolders"].keys()),
            file_count=len(files),
            preview_files=preview_files,
            empty_message=meta["empty_message"],
            workflow_notes=list(meta["workflow_notes"]),
        )

    def get_category_details(self, category_id: str) -> dict:
        """Return richer information used by detailed workspace pages."""
        snapshot = self.get_category_snapshot(category_id)
        meta = WORKSPACE_CATEGORY_CATALOG[category_id]
        subfolders = []
        category_path = snapshot.path

        for subfolder, description in meta["subfolders"].items():
            subfolder_path = category_path / subfolder
            subfolder_files = [path for path in subfolder_path.rglob("*") if path.is_file()]
            subfolder_files.sort(
                key=lambda path: path.stat().st_mtime if path.exists() else 0,
                reverse=True,
            )
            subfolders.append(
                {
                    "name": subfolder,
                    "description": description,
                    "path": subfolder_path,
                    "file_count": len(subfolder_files),
                    "previews": [self._build_preview(category_path, path) for path in subfolder_files[:4]],
                }
            )

        return {
            "snapshot": snapshot,
            "cards": list(meta["section_cards"]),
            "subfolders": subfolders,
            "workflow_notes": list(meta["workflow_notes"]),
        }

    def get_root_summary_lines(self) -> list[str]:
        """Return compact human-readable summary lines."""
        snapshot = self.build_snapshot()
        lines = [
            f"Workspace root: {snapshot.root_path}",
            f"Categories: {len(snapshot.categories)}",
            f"Total files: {snapshot.total_files}",
            f"Non-empty categories: {snapshot.non_empty_categories}",
        ]
        for category in snapshot.categories:
            status = f"{category.file_count} file(s)" if category.file_count else "ready and empty"
            lines.append(f"  - {category.label}: {status}")
        return lines

    @staticmethod
    def _build_preview(category_path: Path, file_path: Path) -> WorkspaceFilePreview:
        stat = file_path.stat()
        modified = datetime.fromtimestamp(stat.st_mtime).strftime("%Y-%m-%d %H:%M")
        return WorkspaceFilePreview(
            relative_path=file_path.relative_to(category_path).as_posix(),
            size_bytes=stat.st_size,
            modified_label=modified,
        )
