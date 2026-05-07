"""
Kali Linux utility sections and tool-driven runtime content.
"""

from __future__ import annotations

from toolbox.keys import KEY_ACTIVATE, KEY_REFRESH
from toolbox.sections.base import Section
from toolbox.services.tool_service import ToolService


class ToolsOverviewSection(Section):
    """Overview of the built-in Kali utility tools."""

    section_id = "tools:overview"
    title = "TOOLS OVERVIEW"
    subtitle = "Built-in Kali utilities and a plugin-friendly extension surface."

    def build_lines(self, content_width: int) -> list[str]:
        service = ToolService()
        categories = service.list_categories()
        lines = [
            "This section presents the built-in Kali Linux utility tools available in the application.",
            "Each tool is designed to be safe, read-only, and easy to extend through plugins.",
        ]
        lines.extend(self.spacing())

        lines.append("Available tool categories:")
        for category in categories:
            lines.append(f"- {category}")
        lines.extend(self.spacing())

        lines.append("Useful tools")
        for tool in service.list_tools():
            lines.append(f"- {tool.label}: {tool.description}")
        lines.extend(self.spacing())

        lines.append("Run any tools by opening one of the dedicated tool sections and pressing r to refresh.")
        return lines


class ToolSection(Section):
    """Base section for one named tool execution document."""

    footer_hint_key = "operations"

    def __init__(self, environment, tool_id: str, title: str, subtitle: str):
        super().__init__(environment)
        self.tool_service = ToolService()
        self.tool_id = tool_id
        self.title = title
        self.subtitle = subtitle
        self.output_lines: list[str] = []

    def on_enter(self) -> None:
        self._refresh()

    def handle_command(self, command: str) -> bool:
        if command in (KEY_REFRESH, KEY_ACTIVATE):
            self._refresh()
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        if not self.output_lines:
            self._refresh()

        lines = [
            f"Press r or ENTER to refresh the tool output.",
        ]
        lines.extend(self.spacing())
        lines.extend(self.output_lines)
        return lines

    def _refresh(self) -> None:
        self.output_lines = self.tool_service.execute_tool(self.tool_id)


class SystemInfoSection(ToolSection):
    section_id = "tools:system"

    def __init__(self, environment):
        super().__init__(environment, "system-info", "SYSTEM INFORMATION", "Collect host and resource data from the current Kali environment.")


class NetworkInfoSection(ToolSection):
    section_id = "tools:network"

    def __init__(self, environment):
        super().__init__(environment, "network-info", "NETWORK INFORMATION", "Inspect interfaces, routing, and socket state.")


class SecurityAuditSection(ToolSection):
    section_id = "tools:security"

    def __init__(self, environment):
        super().__init__(environment, "security-audit", "SECURITY AUDIT", "Check the availability of common Kali security tools.")
