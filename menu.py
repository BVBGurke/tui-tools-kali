"""
Structured menu model with expandable groups and leaf sections.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class MenuNode:
    """A single node in the navigation tree."""

    node_id: str
    label: str
    section_id: str | None = None
    children: list["MenuNode"] = field(default_factory=list)
    expanded: bool = False
    parent_id: str | None = None

    @property
    def is_group(self) -> bool:
        return bool(self.children)

    @property
    def is_leaf(self) -> bool:
        return not self.children and self.section_id is not None


@dataclass
class VisibleMenuItem:
    """Menu node plus depth for tree rendering."""

    node: MenuNode
    depth: int


class MenuModel:
    """Tree navigation state and helpers."""

    def __init__(self, roots: list[MenuNode]):
        self.roots = roots
        self.nodes_by_id = {}
        self._index_nodes(self.roots, None)
        self.cursor = 0

    def visible_items(self) -> list[VisibleMenuItem]:
        """Return the flattened visible tree."""
        items = []

        def visit(node: MenuNode, depth: int) -> None:
            items.append(VisibleMenuItem(node=node, depth=depth))
            if node.is_group and node.expanded:
                for child in node.children:
                    visit(child, depth + 1)

        for root in self.roots:
            visit(root, 0)
        return items

    def current_item(self) -> VisibleMenuItem:
        """Return the currently highlighted visible item."""
        items = self.visible_items()
        self.cursor = max(0, min(self.cursor, len(items) - 1))
        return items[self.cursor]

    def move(self, delta: int) -> None:
        """Move the cursor up or down in the visible tree."""
        items = self.visible_items()
        if not items:
            self.cursor = 0
            return
        self.cursor = (self.cursor + delta) % len(items)

    def expand_current(self) -> None:
        """Expand the current group if possible."""
        item = self.current_item().node
        if item.is_group:
            item.expanded = True

    def collapse_current(self) -> None:
        """Collapse the current group or jump to its parent."""
        item = self.current_item().node
        if item.is_group and item.expanded:
            item.expanded = False
            return

        if not item.parent_id:
            return

        parent = self.nodes_by_id[item.parent_id]
        self.select_node(parent.node_id)

    def toggle_current(self) -> None:
        """Toggle the current group's expanded state."""
        item = self.current_item().node
        if item.is_group:
            item.expanded = not item.expanded

    def open_current_section(self) -> str | None:
        """Return the selected leaf section id, if any."""
        item = self.current_item().node
        if item.is_group:
            item.expanded = not item.expanded
            return None
        return item.section_id

    def select_section(self, section_id: str) -> bool:
        """Reveal and highlight the leaf that maps to a section."""
        for node in self.nodes_by_id.values():
            if node.section_id == section_id:
                self._expand_ancestors(node)
                return self.select_node(node.node_id)
        return False

    def select_node(self, node_id: str) -> bool:
        """Highlight a node by id if it is visible."""
        visible = self.visible_items()
        for index, item in enumerate(visible):
            if item.node.node_id == node_id:
                self.cursor = index
                return True
        return False

    def leaf_section_ids(self) -> list[str]:
        """Return all addressable section ids from the tree."""
        return [
            node.section_id
            for node in self.nodes_by_id.values()
            if node.section_id is not None and node.is_leaf
        ]

    def _index_nodes(self, nodes: list[MenuNode], parent_id: str | None) -> None:
        for node in nodes:
            node.parent_id = parent_id
            self.nodes_by_id[node.node_id] = node
            self._index_nodes(node.children, node.node_id)

    def _expand_ancestors(self, node: MenuNode) -> None:
        current = node
        while current.parent_id:
            parent = self.nodes_by_id[current.parent_id]
            parent.expanded = True
            current = parent


def build_default_menu() -> MenuModel:
    """Create the default navigation tree."""
    roots = [
        MenuNode("dashboard", "Dashboard", section_id="dashboard"),
        MenuNode(
            "workspace",
            "Workspace",
            expanded=True,
            children=[
                MenuNode("workspace-overview", "Overview", section_id="workspace:overview"),
                MenuNode("workspace-exploits", "Exploits", section_id="workspace:exploits"),
                MenuNode("workspace-payloads", "Payloads", section_id="workspace:payloads"),
                MenuNode("workspace-wordlists", "Wordlists", section_id="workspace:wordlists"),
                MenuNode("workspace-scans", "Scans", section_id="workspace:scans"),
                MenuNode("workspace-loot", "Loot", section_id="workspace:loot"),
                MenuNode("workspace-notes", "Notes", section_id="workspace:notes"),
                MenuNode("workspace-scripts", "Scripts", section_id="workspace:scripts"),
            ],
        ),
        MenuNode(
            "operations",
            "Operations",
            expanded=True,
            children=[
                MenuNode("ops-scan", "Network Scan", section_id="operations:scan"),
                MenuNode("ops-brute", "Brute Force", section_id="operations:brute"),
                MenuNode("ops-progress", "Progress Demo", section_id="operations:progress"),
            ],
        ),
        MenuNode(
            "preferences",
            "Preferences",
            expanded=True,
            children=[
                MenuNode("settings-ui", "UI Settings", section_id="settings:ui"),
                MenuNode("settings-app", "About This Build", section_id="about"),
            ],
        ),
    ]
    return MenuModel(roots)
