"""
Main curses renderer.
"""

from __future__ import annotations

import curses

from toolbox.configuration import APP_NAME, APP_TAGLINE, APP_VERSION
from toolbox.ui.ascii_headers import build_ascii_header, build_breadcrumb_line
from toolbox.ui.layout import build_layout
from toolbox.ui.text import ellipsis, wrap_lines
from toolbox.ui.theme import accent_attr, apply_theme, muted_attr, primary_attr, reverse_attr


class Renderer:
    """Responsible for drawing the full application shell."""

    def __init__(self):
        self.theme_state = None

    def ensure_theme(self, settings) -> None:
        """Apply the active theme and cache its metadata."""
        self.theme_state = apply_theme(settings)

    def render(self, stdscr, settings, session_state, menu_model, section, section_lines, breadcrumb, footer_text):
        """Draw the full application frame."""
        stdscr.erase()
        height, width = stdscr.getmaxyx()
        layout = build_layout(width, height, settings)
        self._draw_shell(stdscr, layout, settings, session_state)
        self._draw_menu(stdscr, layout, menu_model, session_state.active_section_id, session_state.focus.menu)
        max_scroll = self._draw_content(
            stdscr,
            layout,
            settings,
            section,
            section_lines,
            breadcrumb,
            session_state.scroll.offset,
        )
        session_state.scroll.max_offset = max_scroll
        session_state.scroll.clamp()
        self._draw_footer(stdscr, layout, footer_text)
        stdscr.noutrefresh()
        curses.doupdate()

    def _draw_shell(self, stdscr, layout, settings, session_state) -> None:
        title = f"{APP_NAME} {APP_VERSION} | {APP_TAGLINE}"
        meta = f"theme={settings.theme} layout={settings.layout} density={settings.density} focus={session_state.focus.area}"

        self._safe_addstr(stdscr, layout.header_frame.y, 1, ellipsis(title, layout.header_frame.width), accent_attr() | curses.A_BOLD)
        self._safe_addstr(stdscr, layout.header_frame.y + 1, 1, ellipsis(meta, layout.header_frame.width), muted_attr())

        for y in range(layout.screen_height):
            self._safe_addstr(stdscr, y, layout.separator_x, "|", muted_attr())

    def _draw_menu(self, stdscr, layout, menu_model, active_section_id: str, has_focus: bool) -> None:
        self._safe_addstr(stdscr, layout.menu_frame.y - 1, 1, "NAVIGATION", accent_attr() | curses.A_BOLD)
        visible = menu_model.visible_nodes()

        start_index = 0
        if menu_model.cursor >= layout.menu_frame.height:
            start_index = menu_model.cursor - layout.menu_frame.height + 1

        for row_index, item in enumerate(visible[start_index : start_index + layout.menu_frame.height]):
            row = layout.menu_frame.y + row_index
            node = item.node
            prefix = "  "
            if node.is_group:
                prefix = "[-]" if node.expanded else "[+]"
            elif node.section_id == active_section_id:
                prefix = " *"

            label = f"{item.indent}{prefix} {node.label}"
            attr = primary_attr()
            absolute_index = start_index + row_index
            if absolute_index == menu_model.cursor:
                attr = reverse_attr() if has_focus else accent_attr() | curses.A_BOLD
            elif node.section_id == active_section_id:
                attr = accent_attr() | curses.A_BOLD
            self._safe_addstr(stdscr, row, 1, ellipsis(label, layout.menu_frame.width), attr)

    def _draw_content(self, stdscr, layout, settings, section, section_lines, breadcrumb, scroll_offset: int) -> int:
        content_width = layout.content_frame.width
        header_lines = build_ascii_header(
            section.title,
            section.subtitle,
            content_width - 1,
            settings.ascii_header_style,
        )
        breadcrumb_line = build_breadcrumb_line(breadcrumb, content_width - 1)

        content_lines = list(header_lines)
        if breadcrumb_line:
            content_lines.append("")
            content_lines.append(breadcrumb_line)
        content_lines.append("")
        content_lines.extend(wrap_lines(section_lines, content_width - 1))

        max_scroll = max(0, len(content_lines) - layout.content_frame.height)
        scroll_offset = max(0, min(scroll_offset, max_scroll))
        visible = content_lines[scroll_offset : scroll_offset + layout.content_frame.height]

        for row_offset, line in enumerate(visible):
            self._safe_addstr(
                stdscr,
                layout.content_frame.y + row_offset,
                layout.content_frame.x,
                ellipsis(line, layout.content_frame.width - 1),
                primary_attr(),
            )
        return max_scroll

    def _draw_footer(self, stdscr, layout, footer_text: str) -> None:
        self._safe_addstr(stdscr, layout.footer_frame.y, 1, ellipsis(footer_text, layout.footer_frame.width), muted_attr())

    @staticmethod
    def _safe_addstr(stdscr, y: int, x: int, text: str, attr: int = 0) -> None:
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
