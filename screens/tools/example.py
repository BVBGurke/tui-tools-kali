"""Example placeholder tool screen."""

from textual.app import ComposeResult
from textual.containers import Container
from textual.screen import Screen
from textual.widgets import Footer, Label


class ExampleToolScreen(Screen):
    """Safe placeholder screen for future tool implementations."""

    def compose(self) -> ComposeResult:
        with Container(id="tool-container"):
            yield Label("Tool 1 - Example", id="tool-title")
            yield Label(
                "This is a harmless placeholder tool screen.\n"
                "Press Backspace to return to the main menu.",
                id="tool-message",
            )
        yield Footer()

    def action_go_back(self) -> None:
        self.app.pop_screen()
