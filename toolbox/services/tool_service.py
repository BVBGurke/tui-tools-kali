"""
Service layer for safe built-in tool execution and discovery.
"""

from __future__ import annotations

import importlib
import pkgutil
import shlex
import shutil
import subprocess
from pathlib import Path
from typing import Iterable

from toolbox.content.tools_catalog import TOOL_CATALOG
from toolbox.models.tool import ToolDefinition


class ToolService:
    """Locate, run, and summarize built-in and plugin-provided tools."""

    def __init__(self):
        self.tools = {tool.tool_id: tool for tool in self._load_tools()}

    def _load_tools(self) -> Iterable[ToolDefinition]:
        """Load built-in tool definitions plus any plugin-provided definitions."""
        yield from TOOL_CATALOG
        yield from self._discover_plugin_tools()

    def _discover_plugin_tools(self) -> Iterable[ToolDefinition]:
        try:
            import toolbox.plugins as plugins_pkg
        except ImportError:
            return []

        if not hasattr(plugins_pkg, "__path__"):
            return []

        for finder, name, ispkg in pkgutil.iter_modules(plugins_pkg.__path__):
            if name == "__pycache__":
                continue
            module = importlib.import_module(f"{plugins_pkg.__name__}.{name}")
            register = getattr(module, "register_tools", None)
            if callable(register):
                yield from register()

    def list_tools(self, category: str | None = None) -> list[ToolDefinition]:
        """Return tools optionally filtered by category."""
        tools = list(self.tools.values())
        if category is not None:
            tools = [tool for tool in tools if tool.category == category]
        return sorted(tools, key=lambda item: (item.category, item.label))

    def list_categories(self) -> list[str]:
        """Return all available tool categories."""
        categories = {tool.category for tool in self.tools.values()}
        return sorted(categories)

    def get_tool(self, tool_id: str) -> ToolDefinition | None:
        """Return the selected tool definition."""
        return self.tools.get(tool_id)

    def execute_tool(self, tool_id: str, timeout: float = 8.0) -> list[str]:
        """Run a tool and return the output lines."""
        tool = self.get_tool(tool_id)
        if tool is None:
            return [f"Unknown tool: {tool_id}"]

        lines: list[str] = [f"{tool.label}", f"{tool.description}", ""]

        if tool.command_groups:
            for step_label, command in tool.command_groups:
                lines.append(f"[{step_label}] {' '.join(shlex.quote(arg) for arg in command)}")
                lines.extend(self._run_command(command, timeout))
                lines.append("")
            return lines

        if tool.check_function is not None:
            lines.extend(tool.check_function())
            return lines

        return ["This tool has no configured action."]

    def _run_command(self, command: list[str], timeout: float) -> list[str]:
        if not command:
            return ["No command configured."]

        if shutil.which(command[0]) is None:
            return [f"Command not found: {command[0]}"]

        try:
            result = subprocess.run(
                command,
                check=False,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
        except subprocess.TimeoutExpired:
            return ["Command timed out."]
        except OSError as exc:
            return [f"Unable to execute command: {exc}"]

        output = result.stdout.strip() or result.stderr.strip() or "(no output)"
        return output.splitlines()
