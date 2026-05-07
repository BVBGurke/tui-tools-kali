"""
Rendering helpers for the rebuilt TUI.
"""

from __future__ import annotations

import curses
import textwrap

from constants import APP_NAME, APP_TAGLINE, MAX_MENU_WIDTH, MIN_MENU_WIDTH, MIN_WIDTH

COLOR_PRIMARY = 1
COLOR_MUTED = 2
COLOR_ACCENT = 3
COLOR_REVERSE = 4

THEME_PALETTES = {
    "matrix": {"primary": curses.COLOR_GREEN, "accent": curses.COLOR_WHITE},
    "amber": {"primary": curses.COLOR_YELLOW, "accent": curses.COLOR_WHITE},
    "ice": {"primary": curses.COLOR_CYAN, "accent": curses.COLOR_WHITE},
}


def initialize_theme(settings) -> None:
    """Initialize the active color palette."""
    palette = THEME_PALETTES.get(settings.theme, THEME_PALETTES["matrix"])

    curses.start_color()
    try:
        curses.use_default_colors()
    except curses.error:
        pass

    curses.init_pair(COLOR_PRIMARY, palette["primary"], -1)
    curses.init_pair(COLOR_MUTED, palette["accent"], -1)
    curses.init_pair(COLOR_ACCENT, palette["primary"], -1)
    curses.init_pair(COLOR_REVERSE, curses.COLOR_BLACK, palette["primary"])


def safe_addstr(stdscr, y: int, x: int, text: str, attr: int = 0) -> None:
    """Draw clipped text inside the current terminal bounds."""
    height, width = stdscr.getmaxyx()
    if y < 0 or y >= height or x < 0 or x >= width:
        return

    clipped = text[: max(0, width - x - 1)]
    if not clipped:
        return

    try:
        stdscr.addstr(y, x, clipped, attr)
    except curses.error:
        pass


def wrap_text(text: str, width: int) -> list[str]:
    """Wrap a single paragraph without stripping intentional spaces."""
    if not text:
        return [""]
    wrapper = textwrap.TextWrapper(
        width=max(10, width),
        replace_whitespace=False,
        drop_whitespace=False,
    )
    return wrapper.wrap(text) or [""]


def build_ascii_header(title: str, subtitle: str, width: int) -> list[str]:
    """Build the section header shown at the top of the scrollable content area."""
    inner_width = max(24, width - 2)
    border = "+" + ("-" * inner_width) + "+"
    lines = [border]

    for title_line in wrap_text(title.upper(), inner_width - 2):
        lines.append(f"| {title_line[: inner_width - 2].ljust(inner_width - 2)} |")

    if subtitle:
        lines.append(f"| {'':<{inner_width - 2}} |")
        for subtitle_line in wrap_text(subtitle, inner_width - 2):
            lines.append(f"| {subtitle_line[: inner_width - 2].ljust(inner_width - 2)} |")

    lines.append(border)
    return lines


def resolve_menu_width(screen_width: int, settings) -> int:
    """Resolve the active menu width from the screen and layout settings."""
    menu_width = settings.menu_width
    if settings.layout == "wide":
        menu_width = max(MIN_MENU_WIDTH, menu_width - 4)

    max_allowed = min(MAX_MENU_WIDTH, max(MIN_MENU_WIDTH, (screen_width // 3)))
    menu_width = max(MIN_MENU_WIDTH, min(max_allowed, menu_width))

    if screen_width < MIN_WIDTH + 10:
        menu_width = max(MIN_MENU_WIDTH, min(menu_width, 24))
    return menu_width


def draw_app_shell(stdscr, settings, focus_label: str, menu_width: int) -> None:
    """Draw the global app title and the single vertical separator."""
    height, width = stdscr.getmaxyx()

    title = f"{APP_NAME} | {APP_TAGLINE}"
    safe_addstr(stdscr, 0, 1, title, curses.color_pair(COLOR_ACCENT) | curses.A_BOLD)

    meta = f"theme={settings.theme} layout={settings.layout} focus={focus_label}"
    safe_addstr(stdscr, 1, 1, meta, curses.color_pair(COLOR_MUTED))

    separator_x = menu_width + 2
    for y in range(height):
        safe_addstr(stdscr, y, separator_x, "|", curses.color_pair(COLOR_MUTED))


def draw_menu(stdscr, menu_items, cursor: int, active_section_id: str, has_focus: bool, width: int) -> None:
    """Draw the expandable navigation tree."""
    safe_addstr(stdscr, 3, 1, "NAVIGATION", curses.color_pair(COLOR_ACCENT) | curses.A_BOLD)

    top = 5
    available_height = max(1, stdscr.getmaxyx()[0] - top - 2)
    start_index = 0
    if cursor >= available_height:
        start_index = cursor - available_height + 1

    for row_offset, item in enumerate(menu_items[start_index : start_index + available_height]):
        node = item.node
        row = top + row_offset
        prefix = "  "
        if node.is_group:
            prefix = "[-]" if node.expanded else "[+]"
        elif node.section_id == active_section_id:
            prefix = " *"

        label = f"{'  ' * item.depth}{prefix} {node.label}"
        attr = curses.color_pair(COLOR_PRIMARY)
        visible_index = start_index + row_offset

        if visible_index == cursor:
            attr = curses.color_pair(COLOR_REVERSE if has_focus else COLOR_PRIMARY)
        elif node.section_id == active_section_id:
            attr = curses.color_pair(COLOR_ACCENT) | curses.A_BOLD

        safe_addstr(stdscr, row, 1, label[: max(0, width - 2)], attr)


def build_content_lines(section, content_width: int, settings) -> list[str]:
    """Compose the final scrollable content with ASCII header included."""
    body_lines = section.build_lines(content_width, settings)
    lines = build_ascii_header(section.title, section.subtitle, content_width)
    lines.append("")
    for line in body_lines:
        wrapped_lines = wrap_text(line, max(10, content_width - 1)) if line else [""]
        lines.extend(wrapped_lines)
    return lines


def draw_content(stdscr, lines: list[str], scroll: int, x: int, y: int, width: int, height: int) -> int:
    """Draw the scrollable content viewport and return the max scroll value."""
    max_scroll = max(0, len(lines) - height)
    scroll = max(0, min(scroll, max_scroll))
    visible_lines = lines[scroll : scroll + height]

    for row_offset, line in enumerate(visible_lines):
        safe_addstr(stdscr, y + row_offset, x, line[: max(0, width - 1)], curses.color_pair(COLOR_PRIMARY))

    return max_scroll


def draw_footer(stdscr, text: str) -> None:
    """Draw the footer hint line."""
    height, width = stdscr.getmaxyx()
    safe_addstr(stdscr, height - 1, 1, text[: max(0, width - 2)], curses.color_pair(COLOR_MUTED))
