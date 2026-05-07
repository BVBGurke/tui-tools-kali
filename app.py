"""Textual-based TUI toolkit entry point."""

from textual.app import App

from screens.main_menu import MainMenuScreen
from screens.tools.example import ExampleToolScreen


class ToolkitApp(App):
    """Main application that manages screen registration and navigation."""

    CSS = """
    Screen {
        align: center middle;
        background: #0b1020;
        color: #e5e7eb;
    }

    #menu-container, #tool-container {
        width: 72;
        max-width: 90%;
        border: round #7c3aed;
        padding: 1 2;
        background: #111827;
    }

    #menu-title, #tool-title {
        content-align: center middle;
        text-style: bold;
        color: #c4b5fd;
        margin-bottom: 1;
    }

    ListView {
        border: round #a78bfa;
        height: auto;
        max-height: 12;
        background: #0f172a;
    }

    ListItem.--highlight {
        background: #6d28d9 30%;
        color: #f5f3ff;
        text-style: bold;
    }

    #tool-message {
        margin-top: 1;
        color: #d1d5db;
    }

    Footer {
        dock: bottom;
        background: #1f2937;
        color: #c4b5fd;
    }
    """

    BINDINGS = [
        ("up", "focus_previous", "Up: Navigate"),
        ("down", "focus_next", "Down: Navigate"),
        ("enter", "activate_selected", "Enter: Select"),
        ("backspace", "go_back", "Backspace: Back/Quit"),
    ]

    def on_mount(self) -> None:
        self.install_screen(MainMenuScreen(), name="main_menu")
        self.install_screen(ExampleToolScreen(), name="tool_example")
        self.push_screen("main_menu")


if __name__ == "__main__":
    ToolkitApp().run()
