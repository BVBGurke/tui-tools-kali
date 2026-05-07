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

    def execute_tool(self, tool_id: str, timeout: float = 15.0) -> list[str]:
        """Run a tool and return the output lines."""
        tool = self.get_tool(tool_id)
        if tool is None:
            return [f"Unknown tool: {tool_id}"]

        lines: list[str] = [tool.label, tool.description, ""]

        # Interactive tool handling - simplified single-command execution
        if tool.interactive:
            lines.extend(self._run_interactive_command(tool_id, timeout))
            return lines

        # Execute pre-defined command groups
        if tool.command_groups:
            for step_label, command in tool.command_groups:
                lines.append(f"[{step_label}]")
                lines.append(f"  {' '.join(shlex.quote(arg) for arg in command)}")
                lines.extend(self._run_command(command, timeout))
                lines.append("")
            return lines

        # Check function callback
        if tool.check_function is not None:
            lines.extend(tool.check_function())
            return lines

        return ["This tool has no configured action."]

    def _run_interactive_command(self, tool_id: str, timeout: float) -> list[str]:
        """Execute interactive command with user input loop."""
        lines: list[str] = []
        
        import sys
        import tty
        import termios
        
        if sys.stdin.isatty():
            # Enable non-blocking input mode
            fd = sys.stdin.fileno()
            old_settings = termios.tcgetattr(fd)
            tty.setcbreak(fd)
            
            try:
                while True:
                    try:
                        user_input = input("➜ ")
                        
                        if user_input.strip():
                            # Process command
                            lines.extend(self._process_command(user_input.strip(), timeout))
                            
                            # Exit on Ctrl+D (EOF)
                            if user_input.strip() in ["exit", "quit", "exit-interactive", "exit-shell"]:
                                lines.append("")
                                lines.append("└──[+] Exiting interactive mode.")
                                break
                    
                    except EOFError:
                        lines.extend([
                            "",
                            "└──[+] No more input received.",
                            ""
                        ])
                        break
            
            finally:
                # Restore terminal settings
                termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
        else:
            # Non-TTY: execute default commands
            lines.append("[+] Interactive mode not available (non-TTY)")
            lines.append("")
            lines.extend(self._run_command(["ls", "-la"], timeout))
        
        return lines

    def _process_command(self, command: str, timeout: float) -> list[str]:
        """Process a single command from user input."""
        lines: list[str] = []
        
        # Exit commands
        if command in ["exit", "quit", "exit-interactive", "exit-shell", "q"]:
            lines.append("└──[+] Exiting interactive mode.")
            return lines
        
        # Help command
        if command.lower() in ["help", "?"]:
            lines.extend([
                "├──[+] Available commands:",
                "  help        - Show this help message",
                "  exit/quit   - Exit interactive mode",
                "",
            ])
            lines.append("└──[+] Type your shell command to execute:")
            return lines
        
        # Execute the command
        lines.extend(self._run_command(command, timeout))
        
        return lines

    def _run_interactive_command_single(self, command: str, timeout: float) -> list[str]:
        """Execute a single command from user input."""
        lines: list[str] = []
        
        if not command:
            lines.append("└──[!] No command provided.")
            return lines
        
        try:
            # Parse command
            quoted_command = shlex.split(command)
        except ValueError as e:
            lines.extend([
                "└──[!] Invalid command syntax:",
                f"  {command}"
            ])
            return lines
        
        # Check if command exists
        if shutil.which(quoted_command[0]) is None:
            lines.extend([
                "└──[!] Command not found:",
                f"  {command}"
            ])
            return lines
        
        # Execute command
        lines.append("├──[+] Executing:")
        lines.append(f"  {command}")
        lines.append("")
        
        try:
            result = subprocess.run(
                command if len(quoted_command) == 1 else quoted_command,
                check=False,
                capture_output=True,
                text=True,
                timeout=timeout,
            )
            
            # Output results
            if result.stdout:
                for line in result.stdout.rstrip("\n").split("\n"):
                    lines.append(f"  {line}")
            
            if result.stderr and not result.stdout:
                for line in result.stderr.rstrip("\n").split("\n"):
                    lines.append(f"  {line}")
            
            # Exit status
            if result.returncode == 0:
                lines.append("")
                lines.append("└──[+] Command completed successfully.")
            else:
                lines.extend([
                    "",
                    "└──[!] Command failed with exit code:",
                    f"  {result.returncode}"
                ])
                
        except subprocess.TimeoutExpired:
            lines.extend([
                "└──[!] Command timed out after",
                f"  {timeout} seconds",
                ""
            ])
        except Exception as exc:
            lines.extend([
                "└──[!] Command execution failed:",
                f"  {exc}"
            ])
        
        return lines

    def _run_command(self, command: list[str], timeout: float) -> list[str]:
        """Execute a shell command and return output lines."""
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

        # Combine stdout and stderr
        output = result.stdout.strip() or result.stderr.strip() or "(no output)"
        return output.splitlines()