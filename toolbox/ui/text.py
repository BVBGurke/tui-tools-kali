"""
Text formatting utilities shared across sections and renderers.
"""

from __future__ import annotations

import textwrap


def wrap(text: str, width: int) -> list[str]:
    """Wrap a text block without aggressively stripping spaces."""
    if width <= 0:
        return [text]
    if not text:
        return [""]
    wrapper = textwrap.TextWrapper(
        width=width,
        replace_whitespace=False,
        drop_whitespace=False,
    )
    return wrapper.wrap(text) or [""]


def wrap_lines(lines: list[str], width: int) -> list[str]:
    """Wrap many lines while preserving blank lines."""
    output: list[str] = []
    for line in lines:
        if not line:
            output.append("")
            continue
        output.extend(wrap(line, width))
    return output


def ellipsis(text: str, width: int) -> str:
    """Trim a string to fit a width with a small suffix when needed."""
    if width <= 0:
        return ""
    if len(text) <= width:
        return text
    if width <= 3:
        return text[:width]
    return text[: width - 3] + "..."


def pad(text: str, width: int) -> str:
    """Pad or trim text to an exact width."""
    trimmed = ellipsis(text, width)
    return trimmed.ljust(width)


def bullet_list(items: list[str], bullet: str = "-") -> list[str]:
    """Return a bullet list from plain strings."""
    return [f"{bullet} {item}" for item in items]


def labelled_block(label: str, value: str) -> str:
    """Create a human-readable label/value line."""
    return f"{label}: {value}"


def divider(label: str = "") -> str:
    """Return a simple textual divider."""
    if not label:
        return "-" * 12
    return f"-- {label} --"


def join_columns(left: str, right: str, left_width: int, gap: int = 2) -> str:
    """Combine two short strings into a simple two-column line."""
    return pad(left, left_width) + (" " * gap) + right
