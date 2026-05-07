"""
Layout computation for the scroll-first application shell.
"""

from __future__ import annotations

from dataclasses import dataclass

from toolbox.configuration import (
    CONTENT_MARGIN_X,
    CONTENT_MARGIN_Y,
    MAX_MENU_WIDTH,
    MIN_MENU_WIDTH,
)


@dataclass
class LayoutFrame:
    """Rectangular area used by the renderer."""

    x: int
    y: int
    width: int
    height: int

    @property
    def right(self) -> int:
        return self.x + self.width

    @property
    def bottom(self) -> int:
        return self.y + self.height


@dataclass
class LayoutMetrics:
    """Full layout model for the current terminal size."""

    screen_width: int
    screen_height: int
    menu_width: int
    header_frame: LayoutFrame
    menu_frame: LayoutFrame
    content_frame: LayoutFrame
    footer_frame: LayoutFrame
    separator_x: int


def resolve_menu_width(screen_width: int, settings) -> int:
    """Resolve menu width from settings and the active screen width."""
    requested = settings.menu_width
    if settings.layout == "wide":
        requested = max(MIN_MENU_WIDTH, requested - 3)
    elif settings.layout == "compact-menu":
        requested = max(MIN_MENU_WIDTH, requested - 5)

    max_allowed = min(MAX_MENU_WIDTH, max(MIN_MENU_WIDTH, screen_width // 3))
    return max(MIN_MENU_WIDTH, min(max_allowed, requested))


def build_layout(screen_width: int, screen_height: int, settings) -> LayoutMetrics:
    """Build the current UI geometry."""
    menu_width = resolve_menu_width(screen_width, settings)
    separator_x = menu_width + 2

    header_frame = LayoutFrame(x=1, y=0, width=screen_width - 2, height=2)
    menu_frame = LayoutFrame(
        x=1,
        y=3,
        width=menu_width,
        height=max(4, screen_height - 5),
    )
    content_frame = LayoutFrame(
        x=separator_x + CONTENT_MARGIN_X,
        y=CONTENT_MARGIN_Y + 2,
        width=max(20, screen_width - separator_x - CONTENT_MARGIN_X - 2),
        height=max(6, screen_height - CONTENT_MARGIN_Y - 5),
    )
    footer_frame = LayoutFrame(x=1, y=screen_height - 1, width=screen_width - 2, height=1)

    return LayoutMetrics(
        screen_width=screen_width,
        screen_height=screen_height,
        menu_width=menu_width,
        header_frame=header_frame,
        menu_frame=menu_frame,
        content_frame=content_frame,
        footer_frame=footer_frame,
        separator_x=separator_x,
    )
