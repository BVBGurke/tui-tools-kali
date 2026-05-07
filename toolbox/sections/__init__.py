"""
Section registry helpers.
"""

from __future__ import annotations

from toolbox.sections.base import SectionEnvironment
from toolbox.sections.dashboard import DashboardSection
from toolbox.sections.help_about import HelpAboutSection, HelpDesignSection, HelpGuideSection
from toolbox.sections.operations import (
    BruteForceSection,
    NetworkScanSection,
    OperationsOverviewSection,
    ProgressSection,
)
from toolbox.sections.settings_sections import (
    SettingsEditorSection,
    SettingsFileSection,
    SettingsOverviewSection,
)
from toolbox.sections.tools import (
    NetworkInfoSection,
    SecurityAuditSection,
    SystemInfoSection,
    ToolsOverviewSection,
)
from toolbox.sections.workspace import WorkspaceCategorySection, WorkspaceOverviewSection


def build_sections(environment: SectionEnvironment) -> dict:
    """Build the section registry for the application."""
    return {
        "dashboard": DashboardSection(environment),
        "workspace:overview": WorkspaceOverviewSection(environment),
        "workspace:exploits": WorkspaceCategorySection(environment, "exploits"),
        "workspace:payloads": WorkspaceCategorySection(environment, "payloads"),
        "workspace:scans": WorkspaceCategorySection(environment, "scans"),
        "workspace:wordlists": WorkspaceCategorySection(environment, "wordlists"),
        "workspace:loot": WorkspaceCategorySection(environment, "loot"),
        "workspace:notes": WorkspaceCategorySection(environment, "notes"),
        "workspace:scripts": WorkspaceCategorySection(environment, "scripts"),
        "operations:overview": OperationsOverviewSection(environment),
        "operations:scan": NetworkScanSection(environment),
        "operations:brute": BruteForceSection(environment),
        "operations:progress": ProgressSection(environment),
        "tools:overview": ToolsOverviewSection(environment),
        "tools:system": SystemInfoSection(environment),
        "tools:network": NetworkInfoSection(environment),
        "tools:security": SecurityAuditSection(environment),
        "settings:overview": SettingsOverviewSection(environment),
        "settings:editor": SettingsEditorSection(environment),
        "settings:file": SettingsFileSection(environment),
        "help:guide": HelpGuideSection(environment),
        "help:design": HelpDesignSection(environment),
        "help:about": HelpAboutSection(environment),
    }
