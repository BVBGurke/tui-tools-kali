"""
ASCII heading helpers for section rendering.
"""

from __future__ import annotations

from toolbox.configuration import (
    ASCII_HEADER_CORNER,
    ASCII_HEADER_HORIZONTAL,
    ASCII_HEADER_MIN_WIDTH,
    ASCII_HEADER_STYLES,
    ASCII_HEADER_VERTICAL,
)
from toolbox.ui.text import pad, wrap


def build_ascii_header(title: str, subtitle: str, width: int, style_id: str = "boxed") -> list[str]:
    """Build a boxed ASCII header for the active section."""
    style = ASCII_HEADER_STYLES.get(style_id, ASCII_HEADER_STYLES["boxed"])
    horizontal = style.get("horizontal", ASCII_HEADER_HORIZONTAL)
    vertical = style.get("vertical", ASCII_HEADER_VERTICAL)
    corner = style.get("corner", ASCII_HEADER_CORNER)

    inner_width = max(ASCII_HEADER_MIN_WIDTH, width - 2)
    top = corner + (horizontal * inner_width) + corner
    lines = [top]

    for line in wrap(title.upper(), inner_width - 2):
        lines.append(f"{vertical} {pad(line, inner_width - 2)} {vertical}")

    if subtitle:
        lines.append(f"{vertical} {pad('', inner_width - 2)} {vertical}")
        for line in wrap(subtitle, inner_width - 2):
            lines.append(f"{vertical} {pad(line, inner_width - 2)} {vertical}")

    lines.append(top)
    return lines


def build_breadcrumb_line(parts: list[str], width: int) -> str:
    """Build a readable breadcrumb line for the active section."""
    if not parts:
        return ""
    raw = " / ".join(parts)
    return raw[:width]
