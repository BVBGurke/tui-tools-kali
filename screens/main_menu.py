"""Main menu screen for the Textual toolkit."""

from textual.app import ComposeResult
from textual.containers import Container
from textual.screen import Screen
from textual.widgets import Footer, Label, ListItem, ListView


class MainMenuScreen(Screen):
    """Displays top-level tool selections."""

    def compose(self) -> ComposeResult:
        with Container(id="menu-container"):
            yield Label("TUI Tools - Main Menu", id="menu-title")
            menu = ListView(
                ListItem(Label("Tool 1 - Example"), id="tool_example"),
                ListItem(Label("Quit"), id="quit_app"),
                id="main-menu-list",
            )
            yield menu
        yield Footer()

    def on_mount(self) -> None:
        menu = self.query_one("#main-menu-list", ListView)
        menu.index = 0

    def action_focus_next(self) -> None:
        self.query_one("#main-menu-list", ListView).action_cursor_down()

    def action_focus_previous(self) -> None:
        self.query_one("#main-menu-list", ListView).action_cursor_up()

    def action_activate_selected(self) -> None:
        menu = self.query_one("#main-menu-list", ListView)
        if menu.index is None:
            return
        selected = menu.children[menu.index]
        if selected.id == "tool_example":
            self.app.push_screen("tool_example")
        elif selected.id == "quit_app":
            self.app.exit()

    def action_go_back(self) -> None:
        self.app.exit()
