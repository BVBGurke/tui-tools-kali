"""
Workspace snapshot models.

The workspace browser is intentionally data-driven: sections receive compact
snapshot objects instead of walking the filesystem directly while rendering.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path


@dataclass
class WorkspaceFilePreview:
    """Short description of a file inside a workspace category."""

    relative_path: str
    size_bytes: int
    modified_label: str


@dataclass
class WorkspaceCategorySnapshot:
    """Summary of a single managed workspace category."""

    category_id: str
    label: str
    description: str
    path: Path
    subfolders: list[str]
    file_count: int
    preview_files: list[WorkspaceFilePreview] = field(default_factory=list)
    empty_message: str = ""
    workflow_notes: list[str] = field(default_factory=list)

    @property
    def is_empty(self) -> bool:
        return self.file_count == 0


@dataclass
class WorkspaceSnapshot:
    """Top-level workspace summary used by dashboards and overview screens."""

    root_path: Path
    categories: list[WorkspaceCategorySnapshot]

    @property
    def total_files(self) -> int:
        return sum(category.file_count for category in self.categories)

    @property
    def non_empty_categories(self) -> int:
        return sum(1 for category in self.categories if category.file_count > 0)
