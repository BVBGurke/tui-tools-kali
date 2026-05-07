"""
Primary application controller.
"""

from __future__ import annotations

import curses

from toolbox.configuration import MIN_SCREEN_HEIGHT, MIN_SCREEN_WIDTH
from toolbox.keys import (
    KEY_ACTIVATE,
    KEY_CONTENT_FOCUS,
    KEY_END,
    KEY_HOME,
    KEY_MENU_FOCUS,
    KEY_MENU_LEFT,
    KEY_MENU_RIGHT,
    KEY_PAGE_DOWN,
    KEY_PAGE_UP,
    KEY_QUIT,
    KEY_SCROLL_DOWN,
    KEY_SCROLL_UP,
    KEY_TOGGLE,
    KEY_UNKNOWN,
    normalize_key,
)
from toolbox.runtime import SessionState
from toolbox.sections import build_sections
from toolbox.sections.base import SectionEnvironment
from toolbox.services import SettingsService, WorkspaceService, build_menu_model
from toolbox.ui import Renderer


class ToolboxApplication:
    """Coordinates services, sections, and the curses renderer."""

    def __init__(self):
        self.settings_service = SettingsService()
        self.workspace_service = WorkspaceService()
        self.workspace_service.ensure_layout()

        self.settings = self.settings_service.load()
        self.menu_model = build_menu_model()
        self.renderer = Renderer()
        self.session = SessionState()

        environment = SectionEnvironment(
            settings_service=self.settings_service,
            workspace_service=self.workspace_service,
            get_settings=self.get_settings,
            apply_settings=self.apply_settings,
            get_section_ids=self.menu_model.leaf_section_ids,
        )
        self.sections = build_sections(environment)

        self.session.active_section_id = self._resolve_start_section()
        self.session.last_section_id = self.session.active_section_id
        self.active_section = self.sections[self.session.active_section_id]
        self.menu_model.select_section(self.session.active_section_id)
        self.active_section.on_enter()

    def get_settings(self):
        """Return the current runtime settings."""
        return self.settings

    def apply_settings(self, settings) -> None:
        """Apply a freshly validated settings object."""
        self.settings = settings
        self.session.theme_dirty = True

    def _resolve_start_section(self) -> str:
        section_id = self.settings.start_section
        if section_id not in self.sections:
            return "dashboard"
        return section_id

    def run(self, stdscr) -> None:
        """Run the main event loop."""
        try:
            curses.curs_set(0)
        except curses.error:
            pass

        if hasattr(curses, "set_escdelay"):
            try:
                curses.set_escdelay(25)
            except curses.error:
                pass

        stdscr.keypad(True)

        while not self.session.should_quit:
            try:
                stdscr.timeout(self.settings.refresh_interval_ms)
                self.draw(stdscr)
                raw_key = stdscr.getch()
                if raw_key != -1:
                    command = normalize_key(raw_key)
                    self.handle_command(command, stdscr)
            except KeyboardInterrupt:
                self.session.should_quit = True
            except curses.error:
                pass

    def draw(self, stdscr) -> None:
        """Render the current frame or a size warning."""
        height, width = stdscr.getmaxyx()
        if height < MIN_SCREEN_HEIGHT or width < MIN_SCREEN_WIDTH:
            stdscr.erase()
            message = (
                f"Terminal too small. Minimum size: {MIN_SCREEN_WIDTH}x{MIN_SCREEN_HEIGHT}. "
                "Resize the terminal to continue."
            )
            stdscr.addstr(0, 0, message[: max(0, width - 1)])
            stdscr.refresh()
            return

        if self.session.theme_dirty:
            self.renderer.ensure_theme(self.settings)
            self.session.theme_dirty = False

        section_lines = self.active_section.build_lines(max(20, width - 40))
        breadcrumb = self.menu_model.breadcrumb_for_section(self.session.active_section_id)
        footer = self._build_footer()
        self.renderer.render(
            stdscr=stdscr,
            settings=self.settings,
            session_state=self.session,
            menu_model=self.menu_model,
            section=self.active_section,
            section_lines=section_lines,
            breadcrumb=breadcrumb,
            footer_text=footer,
        )

    def handle_command(self, command: str, stdscr) -> None:
        """Route normalized commands based on the current focus area."""
        if command == KEY_UNKNOWN:
            return
        if command == KEY_QUIT:
            self.session.should_quit = True
            return

        if self.session.focus.menu:
            self._handle_menu_command(command)
        else:
            self._handle_content_command(command, stdscr)

    def _handle_menu_command(self, command: str) -> None:
        if command == KEY_SCROLL_UP:
            self.menu_model.move(-1)
            return
        if command == KEY_SCROLL_DOWN:
            self.menu_model.move(1)
            return
        if command == KEY_MENU_LEFT:
            self.menu_model.collapse_current()
            return
        if command == KEY_MENU_RIGHT:
            current = self.menu_model.current_view().node
            if current.is_group:
                self.menu_model.expand_current()
            elif current.section_id:
                self.open_section(current.section_id, focus_content=True)
            return
        if command in (KEY_ACTIVATE, KEY_TOGGLE):
            section_id = self.menu_model.open_current()
            if section_id:
                self.open_section(section_id, focus_content=True)
            return
        if command == KEY_CONTENT_FOCUS:
            self.session.focus.area = "content"

    def _handle_content_command(self, command: str, stdscr) -> None:
        if command == KEY_MENU_FOCUS:
            self.session.focus.area = "menu"
            self.menu_model.select_section(self.session.active_section_id)
            return

        if self.active_section.handle_command(command):
            return

        page_height = max(5, stdscr.getmaxyx()[0] - 6)
        scroll = self.session.scroll

        if command == KEY_SCROLL_UP:
            scroll.offset -= 1
        elif command == KEY_SCROLL_DOWN:
            scroll.offset += 1
        elif command == KEY_PAGE_UP:
            scroll.offset -= max(1, page_height - 2)
        elif command == KEY_PAGE_DOWN:
            scroll.offset += max(1, page_height - 2)
        elif command == KEY_HOME:
            scroll.offset = 0
        elif command == KEY_END:
            scroll.offset = scroll.max_offset
        scroll.clamp()

    def open_section(self, section_id: str, focus_content: bool) -> None:
        """Switch to a new section and reset scroll state."""
        if section_id not in self.sections:
            return

        if section_id != self.session.active_section_id:
            self.active_section.on_leave()
            self.session.switch_section(section_id)
            self.active_section = self.sections[section_id]
            self.active_section.on_enter()
            if self.settings.remember_last_section:
                self.settings = self.settings_service.remember_section(self.settings, section_id)
                self.session.theme_dirty = True

        self.menu_model.select_section(section_id)
        self.session.focus.area = "content" if focus_content else "menu"

    def _build_footer(self) -> str:
        focus_hint = self.active_section.footer_hint()
        if self.session.focus.menu:
            focus_hint = "UP/DOWN move | LEFT collapse | RIGHT expand/open | ENTER open | TAB content | q quit"
        position = f"scroll {self.session.scroll.offset}/{self.session.scroll.max_offset}"
        if not self.settings.show_footer_hints:
            return position
        return f"{focus_hint} | {position}"

    def cleanup(self) -> None:
        """Release resources owned by sections."""
        for section in self.sections.values():
            section.on_leave()
