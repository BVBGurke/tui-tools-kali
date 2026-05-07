"""
Reusable line-building helpers for sections.

These helpers stay text-oriented on purpose: the application renders a single
scrollable document surface, so widgets are expressed as lists of lines rather
than nested curses windows.
"""

from __future__ import annotations


def stat_table(rows: list[tuple[str, str]], label_width: int = 18) -> list[str]:
    """Render a compact aligned statistics table."""
    return [f"{label:<{label_width}} {value}" for label, value in rows]


def card_lines(title: str, body: str) -> list[str]:
    """Render a small textual card."""
    return [
        f"[ {title} ]",
        body,
    ]


def titled_block(title: str, lines: list[str]) -> list[str]:
    """Wrap a set of lines under a simple heading."""
    return [title, *lines]


def numbered_steps(title: str, steps: list[str]) -> list[str]:
    """Render numbered instructions or flows."""
    lines = [title]
    for index, step in enumerate(steps, start=1):
        lines.append(f"{index}. {step}")
    return lines


def two_column_pairs(pairs: list[tuple[str, str]], split_at: int = 20) -> list[str]:
    """Render label/value pairs with fixed-width labels."""
    lines = []
    for left, right in pairs:
        lines.append(f"{left:<{split_at}} {right}")
    return lines
