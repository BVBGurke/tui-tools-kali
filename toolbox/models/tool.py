"""
Tool definitions for built-in utilities and external plugin extensions.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable


@dataclass
class ToolDefinition:
    """Defines a built-in or plugin-provided tool."""

    tool_id: str
    label: str
    description: str
    category: str
    command_groups: list[tuple[str, list[str]]] = field(default_factory=list)
    check_function: Callable[[], list[str]] | None = None
    interactive: bool = False

    @property
    def is_runnable(self) -> bool:
        return bool(self.command_groups or self.check_function)


@dataclass
class ToolSummary:
    """A lightweight tool description used by overview screens."""

    tool_id: str
    label: str
    description: str
    category: str
    is_runnable: bool
