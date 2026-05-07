#!/usr/bin/env python3
"""
Textual-based TUI Application

Migrated from the curses-based toolbox system to leverage Textual's
differential rendering, reactive components, and modern terminal features.
"""

from textual.app import App, ComposeResult
from textual.containers import Horizontal, VerticalScroll
from textual.widgets import Footer, Header, Static, Tree
from textual import events
from textual.binding import Binding
from textual.widgets.tree import TreeNode

from toolbox.models.navigation import MenuModel, MenuNode
from toolbox.runtime import SessionState
from toolbox.services.settings_service import SettingsService


class ToolboxApp(App):
    """Main Textual application for the hacking toolbox."""

    TITLE = "Hacking Toolbox"
    SUB_TITLE = "Terminal User Interface"
    CSS_PATH = "styles.tcss"

    # Reactive state
    BINDINGS = [
        Binding("ctrl+c", "quit", "Quit"),
        Binding("tab", "toggle_focus", "Toggle Focus"),
        Binding("up", "scroll_up", "Scroll Up"),
        Binding("down", "scroll_down", "Scroll Down"),
        Binding("pageup", "page_up", "Page Up"),
        Binding("pagedown", "page_down", "Page Down"),
    ]

    def __init__(self):
        super().__init__()
        self.runtime = SessionState()
        self.settings = SettingsService()
        # Create basic menu structure
        roots = [
            MenuNode("architecture", "Architecture", section_id="architecture"),
            MenuNode("dashboard", "Dashboard", section_id="dashboard"),
            MenuNode("help", "Help", section_id="help"),
            MenuNode("operations", "Operations", section_id="operations"),
            MenuNode("settings", "Settings", section_id="settings"),
            MenuNode("tools", "Tools", section_id="tools"),
            MenuNode("workspace", "Workspace", section_id="workspace"),
        ]
        self.navigation = MenuModel(roots)

    def compose(self) -> ComposeResult:
        """Compose the UI layout."""
        yield Header()

        with Horizontal():
            # Menu tree
            yield Tree("Menu", id="menu")

            # Content area
            with VerticalScroll(id="content"):
                yield Static("Welcome to the Toolbox!", id="welcome")

        yield Footer()

    def on_mount(self) -> None:
        """Initialize on app mount."""
        self._setup_menu()
        self._load_initial_section()

    def _setup_menu(self) -> None:
        """Setup the navigation menu tree."""
        menu = self.query_one("#menu", Tree)
        menu.clear()
        
        def add_node(parent, node):
            tree_node = parent.add(node.label)
            if node.children:
                for child in node.children:
                    add_node(tree_node, child)
        
        for root in self.navigation.roots:
            add_node(menu.root, root)

    def _load_initial_section(self) -> None:
        """Load the initial section content."""
        self._update_content()

    def _update_content(self) -> None:
        """Update the content area based on active section."""
        content = self.query_one("#content", VerticalScroll)
        content.query("Static").remove()  # Clear existing
        
        section_id = self.runtime.active_section_id
        text = f"Content for {section_id}\n\nThis is placeholder content."
        content.mount(Static(text, id="section-content"))

    def action_toggle_focus(self) -> None:
        """Toggle focus between menu and content."""
        if self.runtime.focus.menu:
            self.runtime.focus.area = "content"
            self.query_one("#content").focus()
        else:
            self.runtime.focus.area = "menu"
            self.query_one("#menu").focus()

    def action_scroll_up(self) -> None:
        """Scroll content up."""
        content = self.query_one("#content", VerticalScroll)
        content.scroll_up()

    def action_scroll_down(self) -> None:
        """Scroll content down."""
        content = self.query_one("#content", VerticalScroll)
        content.scroll_down()

    def action_page_up(self) -> None:
        """Page up in content."""
        content = self.query_one("#content", VerticalScroll)
        content.scroll_page_up()

    def action_page_down(self) -> None:
        """Page down in content."""
        content = self.query_one("#content", VerticalScroll)
        content.scroll_page_down()

    def on_tree_node_selected(self, event: Tree.NodeSelected) -> None:
        """Handle menu node selection."""
        node = event.node
        # Find the corresponding MenuNode
        # For simplicity, assume label matches section_id
        section_id = node.label.lower()
        if section_id in ["architecture", "dashboard", "help", "operations", "settings", "tools", "workspace"]:
            self.runtime.switch_section(section_id)
            self._update_content()


if __name__ == "__main__":
    app = ToolboxApp()
    app.run()