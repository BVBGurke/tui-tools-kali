"""
Derived summary helpers for dashboards and overview screens.
"""

from __future__ import annotations

from toolbox.content.dashboard_catalog import (
    DASHBOARD_GROUP_SUMMARIES,
    DASHBOARD_INTRO_CARDS,
    DASHBOARD_ROADMAP_ITEMS,
    DASHBOARD_WORKFLOW_LANES,
)


class SummaryService:
    """Builds reusable dashboard- and overview-oriented summaries."""

    def build_dashboard_lines(self, snapshot, settings, settings_path) -> list[str]:
        """Return a high-level dashboard summary payload."""
        lines = [
            "Workspace totals",
            f"- total files: {snapshot.total_files}",
            f"- non-empty categories: {snapshot.non_empty_categories}",
            f"- settings file: {settings_path}",
            f"- theme: {settings.theme}",
            f"- layout: {settings.layout}",
            f"- density: {settings.density}",
        ]
        return lines

    def build_intro_cards(self) -> list[dict]:
        """Return high-level dashboard cards."""
        return list(DASHBOARD_INTRO_CARDS)

    def build_group_summaries(self) -> list[dict]:
        """Return one-line descriptions for each major menu group."""
        return list(DASHBOARD_GROUP_SUMMARIES)

    def build_workflow_lanes(self) -> list[dict]:
        """Return recommended workflows for new and returning users."""
        return list(DASHBOARD_WORKFLOW_LANES)

    def build_roadmap_lines(self) -> list[str]:
        """Return an extensibility-oriented roadmap."""
        return [f"- {item}" for item in DASHBOARD_ROADMAP_ITEMS]
