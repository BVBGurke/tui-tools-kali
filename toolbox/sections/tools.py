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


class ExecuteCommandSection(ToolSection):
    """Interactive shell execution section for running arbitrary shell commands."""

    section_id = "tools:execute"

    def __init__(self, environment):
        super().__init__(environment, "execute-command", "EXECUTE COMMAND", "Run arbitrary shell commands. Type your command and press Enter. Press Ctrl+D or Ctrl+C to exit.")


class DashboardSection(Section):
    """Dashboard section combining multiple tools for quick reference."""

    section_id = "tools:dashboard"
    title = "TOOLS DASHBOARD"
    subtitle = "Quick access to essential Kali utilities"

    def __init__(self, environment):
        super().__init__(environment)
        self.tool_service = ToolService()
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
            "┌───[+] Dashboard - Quick access to tools:",
        ]

        tools = self.tool_service.list_tools()
        for tool in tools:
            lines.append(f"│ ━ {tool.label:<30} [{tool.tool_id}]")
            lines.append(f"│     {tool.description}")

        lines.extend(self.spacing())

        lines.append("└──[+] Press ENTER to open a tool in detail mode.")
        lines.append("    Press r to refresh the dashboard.")
        return lines

    def _refresh(self) -> None:
        self.output_lines = [
            "┌───[+] Dashboard - Quick access to tools:",
        ]

        tools = self.tool_service.list_tools()
        for tool in tools:
            lines = [
                f"│ ━ {tool.label:<30} [{tool.tool_id}]",
                f"│     {tool.description}",
            ]
            self.output_lines.extend(lines)

        self.output_lines.extend(self.spacing())
        self.output_lines.append("└──[+] Press ENTER to open a tool in detail mode.")
        self.output_lines.append("    Press r to refresh the dashboard.")


class HelpAboutSection(Section):
    """Help and about section for application metadata."""

    section_id = "help:about"
    title = "ABOUT THIS APPLICATION"
    subtitle = "Kali Linux Utility Tools"

    def build_lines(self, content_width: int) -> list[str]:
        from importlib.metadata import version

        from toolbox.ui.ascii_headers import APP_HEADER

        lines = [
            APP_HEADER,
            "┌───[+] Kali Linux Utility Tools",
            f"├───[+] Version: {version('toolbox')}",
            "├───[+] Description:",
            "│     A TUI application that provides easy access to common Kali Linux utility",
            "│     tools for security testing and analysis. This is a safe, read-only",
            "│     demonstration environment - no actual exploits or destructive tools",
            "│     are executed here.",
            "├───[+] Features:",
            "│     - Safe execution of built-in Kali utilities",
            "│     - No actual exploits or destructive actions",
            "│     - Plugin system for easy extension",
            "│     - Read-only, demonstration environment",
            "",
            "├───[+] Navigation:",
            "│     - Use arrow keys to navigate",
            "│     - Press r to refresh",
            "│     - Press q to quit",
            "│     - Press ? to show help",
            "",
            "└───[+] Disclaimer:",
            "    This application is for educational purposes only. All tools shown",
            "    here are read-only demonstrations. No actual exploits or destructive",
            "    actions are performed in this environment.",
            "",
        ]
        return lines


class OperationsSection(Section):
    """Operations section for system-level operations and settings."""

    section_id = "operations:system"
    title = "OPERATIONS"
    subtitle = "System-level operations and configuration"

    def build_lines(self, content_width: int) -> list[str]:
        lines = [
            "┌───[+] System operations and settings:",
        ]

        lines.extend(self.spacing())

        lines.append("Available operations:")
        lines.append("  - System Information")
        lines.append("  - Network Information")
        lines.append("  - Execute Command")
        lines.append("  - Security Audit")
        lines.extend(self.spacing())

        lines.append("Use the tools section to access these tools individually.")
        return lines