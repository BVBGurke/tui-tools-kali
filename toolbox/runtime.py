"""
Runtime state models for the application shell.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class ScrollState:
    """Tracks vertical position within the active content document."""

    offset: int = 0
    max_offset: int = 0
    last_viewport_height: int = 0

    def clamp(self) -> None:
        """Clamp the current offset to the known scroll range."""
        self.offset = max(0, min(self.offset, self.max_offset))


@dataclass
class FocusState:
    """Tracks which area currently receives keyboard input."""

    area: str = "menu"

    @property
    def menu(self) -> bool:
        return self.area == "menu"

    @property
    def content(self) -> bool:
        return self.area == "content"


@dataclass
class SessionState:
    """Long-lived runtime state that survives section switches."""

    active_section_id: str = "dashboard"
    last_section_id: str = "dashboard"
    focus: FocusState = field(default_factory=FocusState)
    scroll: ScrollState = field(default_factory=ScrollState)
    should_quit: bool = False
    theme_dirty: bool = True
    footer_message: str = ""

    def switch_section(self, section_id: str) -> None:
        """Move to another section and reset scroll state."""
        self.last_section_id = self.active_section_id
        self.active_section_id = section_id
        self.scroll.offset = 0
        self.scroll.max_offset = 0
