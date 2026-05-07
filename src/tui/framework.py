from __future__ import annotations

import curses
import subprocess
from dataclasses import dataclass, field
from typing import Callable

from src.tui.widgets import MenuItem


KEY_BINDINGS = {
    curses.KEY_UP: "up",
    curses.KEY_DOWN: "down",
    curses.KEY_LEFT: "left",
    curses.KEY_RIGHT: "right",
    curses.KEY_PPAGE: "page_up",
    curses.KEY_NPAGE: "page_down",
    curses.KEY_HOME: "home",
    curses.KEY_END: "end",
    ord("\t"): "toggle_focus",
    ord("q"): "quit",
    ord("Q"): "quit",
    ord("r"): "reload",
    ord("R"): "reload",
    ord("\n"): "activate",
    ord(" "): "activate",
}


@dataclass
class SessionState:
    active_index: int = 0
    scroll_offset: int = 0
    focus: str = "menu"
    should_quit: bool = False
    active_command: str | None = None

    @property
    def menu_focused(self) -> bool:
        return self.focus == "menu"

    @property
    def content_focused(self) -> bool:
        return self.focus == "content"


class TUIFramework:

    def __init__(
        self,
        title: str,
        tagline: str,
        menu_items: list[MenuItem],
        content_provider: Callable[[str, int, int], list[str]],
        settings: object,
        on_reload: Callable[[], None] | None = None,
    ):
        self.title = title
        self.tagline = tagline
        self.menu_items = menu_items
        self.content_provider = content_provider
        self.settings = settings
        self.on_reload = on_reload
        self.session = SessionState()

    def _execute_command(self, command: str) -> subprocess.CompletedProcess | None:
        if not command or " " in command:
            return None
        try:
            result = subprocess.run(
                command,
                shell=True,
                capture_output=True,
                text=True,
                timeout=300,
                stdin=subprocess.DEVNULL,
            )
            return result
        except subprocess.TimeoutExpired:
            return subprocess.CompletedProcess([command], returncode=1, stdout="", stderr="Command timed out")
        except Exception:
            return None

    def run(self, stdscr) -> None:
        try:
            curses.curs_set(0)
        except curses.error:
            pass
        stdscr.keypad(True)
        stdscr.timeout(self.settings.refresh_interval_ms)

        while not self.session.should_quit:
            stdscr.erase()
            self.draw(stdscr)
            key = stdscr.getch()
            action = self._normalize_key(key)
            self.handle_action(action)

    def draw(self, stdscr) -> None:
        height, width = stdscr.getmaxyx()
        menu_width = min(max(24, self.settings.menu_width), max(24, width // 3))
        content_width = width - menu_width - 3

        self._draw_header(stdscr, width)
        self._draw_menu(stdscr, 2, 0, height - 4, menu_width)
        self._draw_content(stdscr, 2, menu_width + 2, height - 4, content_width)
        self._draw_footer(stdscr, height - 1, width)
        stdscr.refresh()

    def handle_action(self, action: str) -> None:
        if action == "quit":
            self.session.should_quit = True
            return
        if action == "toggle_focus":
            self.session.focus = "content" if self.session.menu_focused else "menu"
            return
        if action == "reload" and self.on_reload:
            self.on_reload()
            return
        if self.session.menu_focused:
            self._handle_menu_action(action)
        else:
            self._handle_content_action(action)

    def _handle_menu_action(self, action: str) -> None:
        if action == "up":
            self.session.active_index = max(0, self.session.active_index - 1)
            self.session.scroll_offset = 0
            return
        if action == "down":
            self.session.active_index = min(len(self.menu_items) - 1, self.session.active_index + 1)
            self.session.scroll_offset = 0
            return
        if action == "activate":
            self.session.focus = "content"
            return

    def _handle_content_action(self, action: str) -> None:
        if action == "page_up":
            self.session.scroll_offset = max(0, self.session.scroll_offset - 8)
            return
        if action == "page_down":
            self.session.scroll_offset += 8
            return
        if action == "home":
            self.session.scroll_offset = 0
            return
        if action == "end":
            self.session.scroll_offset = 9999
            return
        if action == "up":
            self.session.scroll_offset = max(0, self.session.scroll_offset - 1)
            return
        if action == "down":
            self.session.scroll_offset += 1
            return

    def _normalize_key(self, raw_key: int) -> str:
        return KEY_BINDINGS.get(raw_key, "unknown")

    def _draw_header(self, stdscr, width: int) -> None:
        title_line = f" {self.title} "
        stdscr.addnstr(0, 0, title_line.ljust(width), width, curses.A_REVERSE)
        stdscr.addnstr(1, 0, self.tagline[: width - 1], width)

    def _draw_menu(self, stdscr, top: int, left: int, height: int, width: int) -> None:
        self._draw_box(stdscr, top, left, height, width, "Menu")
        for index, item in enumerate(self.menu_items):
            if index >= height - 2:
                break
            label = f"{item.label}"
            style = curses.A_REVERSE if index == self.session.active_index and self.session.menu_focused else curses.A_NORMAL
            stdscr.addnstr(top + 1 + index, left + 1, label.ljust(width - 2), width - 2, style)

    def _draw_content(self, stdscr, top: int, left: int, height: int, width: int) -> None:
        active_item = self.menu_items[self.session.active_index]
        lines = self.content_provider(active_item.id, width - 2, height - 2)
        self._draw_box(stdscr, top, left, height, width, active_item.label)
        max_offset = max(0, len(lines) - (height - 2))
        self.session.scroll_offset = min(self.session.scroll_offset, max_offset)
        for line_index in range(min(len(lines) - self.session.scroll_offset, height - 2)):
            line = lines[self.session.scroll_offset + line_index]
            stdscr.addnstr(top + 1 + line_index, left + 1, line.ljust(width - 2), width - 2)

    def _draw_footer(self, stdscr, bottom: int, width: int) -> None:
        try:
            real_height, real_width = stdscr.getmaxyx()
        except curses.error:
            return

        safe_bottom = min(bottom, real_height - 1)
        safe_width  = min(width, real_width)

        if safe_bottom < 0 or safe_width <= 0:
            return

        hint = "TAB focus | UP/DOWN move | PGUP/PGDN scroll | r reload | q quit"
        display = hint[:safe_width].ljust(safe_width)

        body = display[: safe_width - 1]
        if body:
            try:
                stdscr.addnstr(safe_bottom, 0, body, len(body), curses.A_REVERSE)
            except curses.error:
                pass

        last_char = display[-1] if display else " "
        try:
            stdscr.insnstr(safe_bottom, safe_width - 1, last_char, 1, curses.A_REVERSE)
        except curses.error:
            pass

    @staticmethod
    def _draw_box(stdscr, top: int, left: int, height: int, width: int, title: str) -> None:
        for column in range(left, left + width):
            stdscr.addch(top, column, curses.ACS_HLINE)
            stdscr.addch(top + height - 1, column, curses.ACS_HLINE)
        for row in range(top, top + height):
            stdscr.addch(row, left, curses.ACS_VLINE)
            stdscr.addch(row, left + width - 1, curses.ACS_VLINE)
        stdscr.addch(top, left, curses.ACS_ULCORNER)
        stdscr.addch(top, left + width - 1, curses.ACS_URCORNER)
        stdscr.addch(top + height - 1, left, curses.ACS_LLCORNER)
        stdscr.addch(top + height - 1, left + width - 1, curses.ACS_LRCORNER)
        header = f" {title} "
        stdscr.addnstr(top, left + 2, header, width - 4, curses.A_BOLD)