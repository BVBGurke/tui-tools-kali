"""
Dashboard and landing sections.
"""

from __future__ import annotations

from toolbox.configuration import APP_NAME, APP_TAGLINE, SETTINGS_PATH, WORKSPACE_ROOT
from toolbox.content import DASHBOARD_GROUP_SUMMARIES, DASHBOARD_ROADMAP_ITEMS, DASHBOARD_WORKFLOW_LANES
from toolbox.sections.base import Section
from toolbox.services.summary_service import SummaryService


class DashboardSection(Section):
    """High-level entry point for the application."""

    section_id = "dashboard"
    title = "DASHBOARD"
    subtitle = "A calm landing page for the workspace, configuration, and active design model"

    def __init__(self, environment):
        super().__init__(environment)
        self.summary_service = SummaryService()

    def build_lines(self, content_width: int) -> list[str]:
        settings = self.current_settings()
        snapshot = self.environment.workspace_service.build_snapshot()
        lines = [
            f"{APP_NAME} is now structured as a scroll-first, modular application shell.",
            APP_TAGLINE,
        ]
        lines.extend(self.spacing())
        lines.extend(
            self.card(
                "Current mode",
                "The interface uses a single content surface instead of fragmented execution panels. All live views, workspace pages, and settings screens follow the same reading pattern.",
            )
        )
        lines.extend(self.spacing())
        lines.extend(self.card("Workspace root", str(WORKSPACE_ROOT)))
        lines.extend(self.spacing())
        lines.extend(self.summary_service.build_dashboard_lines(snapshot, settings, SETTINGS_PATH))
        lines.extend(self.spacing())
        lines.extend(self.section_block("Workspace status", self._workspace_summary(snapshot)))
        lines.extend(self.spacing())
        lines.extend(self.section_block("Navigation groups", self._group_summaries()))
        lines.extend(self.spacing())
        lines.extend(self.section_block("Suggested flows", self._workflow_lanes()))
        lines.extend(self.spacing())
        lines.extend(self.section_block("What to explore next", self._recommended_routes()))
        lines.extend(self.spacing())
        lines.extend(self.section_block("Extensibility roadmap", [f"- {item}" for item in DASHBOARD_ROADMAP_ITEMS]))
        return lines

    def _workspace_summary(self, snapshot) -> list[str]:
        lines = [
            f"Total files: {snapshot.total_files}",
            f"Categories with content: {snapshot.non_empty_categories}/{len(snapshot.categories)}",
        ]
        for category in snapshot.categories:
            status = f"{category.file_count} file(s)" if category.file_count else "ready and empty"
            lines.append(f"- {category.label}: {status}")
        return lines

    @staticmethod
    def _recommended_routes() -> list[str]:
        return [
            "Open Workspace -> Overview to inspect the managed folder tree.",
            "Open Workspace subpages to review category-specific empty states and previews.",
            "Open Operations -> Overview before jumping into a live view.",
            "Open Settings -> Editor to adjust theme, density, layout, and startup behavior.",
            "Open Help -> Design Notes for a quick summary of the redesign decisions.",
        ]

    @staticmethod
    def _group_summaries() -> list[str]:
        return [f"- {item['group']}: {item['summary']}" for item in DASHBOARD_GROUP_SUMMARIES]

    @staticmethod
    def _workflow_lanes() -> list[str]:
        lines: list[str] = []
        for lane in DASHBOARD_WORKFLOW_LANES:
            lines.append(f"- {lane['title']}")
            for step in lane["steps"]:
                lines.append(f"    {step}")
        return lines
