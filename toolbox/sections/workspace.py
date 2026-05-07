"""
Workspace-oriented sections.
"""

from __future__ import annotations

from toolbox.content import WORKSPACE_CATEGORY_CATALOG
from toolbox.sections.base import Section


class WorkspaceOverviewSection(Section):
    """Overview of the managed workspace tree."""

    section_id = "workspace:overview"
    title = "WORKSPACE OVERVIEW"
    subtitle = "Managed categories, ready-made subfolders, and meaningful empty states"

    def build_lines(self, content_width: int) -> list[str]:
        snapshot = self.environment.workspace_service.build_snapshot()
        lines = [
            f"Workspace root: {snapshot.root_path}",
            "The workspace tree is always present so the application stays useful before files exist.",
        ]
        lines.extend(self.spacing())
        for category in snapshot.categories:
            lines.append(f"{category.label}")
            lines.append(f"  path: {category.path}")
            lines.append(f"  description: {category.description}")
            lines.append(f"  file count: {category.file_count}")
            lines.append(f"  subfolders: {', '.join(category.subfolders)}")
            if category.is_empty:
                lines.append(f"  empty state: {category.empty_message}")
            else:
                for preview in category.preview_files[:3]:
                    lines.append(
                        f"  preview: {preview.relative_path} | {preview.size_bytes} bytes | {preview.modified_label}"
                    )
            lines.extend(self.spacing())
        return lines


class WorkspaceCategorySection(Section):
    """Detailed section for a single workspace category."""

    def __init__(self, environment, category_id: str):
        super().__init__(environment)
        meta = WORKSPACE_CATEGORY_CATALOG[category_id]
        self.category_id = category_id
        self.section_id = f"workspace:{category_id}"
        self.title = f"WORKSPACE / {meta['label'].upper()}"
        self.subtitle = meta["description"]

    def build_lines(self, content_width: int) -> list[str]:
        details = self.environment.workspace_service.get_category_details(self.category_id)
        snapshot = details["snapshot"]
        lines = [
            f"Category path: {snapshot.path}",
            f"Files inside category: {snapshot.file_count}",
            snapshot.empty_message if snapshot.is_empty else "Recent files and subfolders are listed below.",
        ]
        lines.extend(self.spacing())

        for card in details["cards"]:
            lines.extend(self.card(card["title"], card["body"]))
            lines.extend(self.spacing())

        lines.extend(self.section_block("Workflow notes", self.bullets(details["workflow_notes"])))
        lines.extend(self.spacing())
        lines.extend(self.section_block("Subfolders", self._subfolder_lines(details["subfolders"])))
        lines.extend(self.spacing())
        lines.extend(self.section_block("Recent files", self._recent_file_lines(snapshot)))
        return lines

    def _subfolder_lines(self, subfolders: list[dict]) -> list[str]:
        lines: list[str] = []
        for subfolder in subfolders:
            status = f"{subfolder['file_count']} file(s)" if subfolder["file_count"] else "empty"
            lines.append(f"- {subfolder['name']}/ -> {status}")
            lines.append(f"  {subfolder['description']}")
            if subfolder["previews"]:
                for preview in subfolder["previews"]:
                    lines.append(
                        f"    {preview.relative_path} | {preview.size_bytes} bytes | {preview.modified_label}"
                    )
            else:
                lines.append("    drop files here when you are ready")
        return lines

    @staticmethod
    def _recent_file_lines(snapshot) -> list[str]:
        if not snapshot.preview_files:
            return ["No files yet. The structure is ready and waiting."]
        return [
            f"- {preview.relative_path} | {preview.size_bytes} bytes | {preview.modified_label}"
            for preview in snapshot.preview_files
        ]
