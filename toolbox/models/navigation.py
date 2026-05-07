"""
Navigation tree models.

The menu is represented as a typed tree so the renderer and the navigation
controller can operate on a predictable, reusable structure.
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class MenuNode:
    """Single node in the navigation tree."""

    node_id: str
    label: str
    section_id: str | None = None
    description: str = ""
    shortcut: str = ""
    icon: str = ""
    children: list["MenuNode"] = field(default_factory=list)
    expanded: bool = False
    parent_id: str | None = None
    metadata: dict[str, str] = field(default_factory=dict)

    @property
    def is_group(self) -> bool:
        return bool(self.children)

    @property
    def is_leaf(self) -> bool:
        return not self.children and self.section_id is not None

    def clone_with_parent(self, parent_id: str | None) -> "MenuNode":
        """Return a copy with parent metadata preserved."""
        return MenuNode(
            node_id=self.node_id,
            label=self.label,
            section_id=self.section_id,
            description=self.description,
            shortcut=self.shortcut,
            icon=self.icon,
            children=self.children,
            expanded=self.expanded,
            parent_id=parent_id,
            metadata=dict(self.metadata),
        )


@dataclass
class MenuItemView:
    """Visible menu item plus render-specific context."""

    node: MenuNode
    depth: int
    index: int
    is_active: bool = False
    is_cursor: bool = False

    @property
    def indent(self) -> str:
        return "  " * self.depth

    @property
    def prefix(self) -> str:
        if self.node.is_group:
            return "[-]" if self.node.expanded else "[+]"
        return " *" if self.node.section_id else "  "


class MenuModel:
    """In-memory navigation tree with cursor and expansion behavior."""

    def __init__(self, roots: list[MenuNode]):
        self.roots = roots
        self.nodes_by_id: dict[str, MenuNode] = {}
        self.cursor = 0
        self._index_nodes(self.roots, None)

    def _index_nodes(self, nodes: list[MenuNode], parent_id: str | None) -> None:
        for node in nodes:
            node.parent_id = parent_id
            self.nodes_by_id[node.node_id] = node
            if node.children:
                self._index_nodes(node.children, node.node_id)

    def visible_nodes(self) -> list[MenuItemView]:
        """Return the currently visible tree as a flat list."""
        result: list[MenuItemView] = []

        def visit(node: MenuNode, depth: int) -> None:
            result.append(MenuItemView(node=node, depth=depth, index=len(result)))
            if node.is_group and node.expanded:
                for child in node.children:
                    visit(child, depth + 1)

        for root in self.roots:
            visit(root, 0)
        return result

    def current_view(self) -> MenuItemView:
        """Return the visible item currently under the cursor."""
        visible = self.visible_nodes()
        if not visible:
            raise IndexError("The menu contains no visible items.")
        self.cursor = max(0, min(self.cursor, len(visible) - 1))
        item = visible[self.cursor]
        item.is_cursor = True
        return item

    def move(self, delta: int) -> None:
        """Move the cursor forward or backward across visible items."""
        visible = self.visible_nodes()
        if not visible:
            self.cursor = 0
            return
        self.cursor = (self.cursor + delta) % len(visible)

    def expand_current(self) -> None:
        """Expand the group at the cursor."""
        current = self.current_view().node
        if current.is_group:
            current.expanded = True

    def collapse_current(self) -> None:
        """Collapse the current node or move focus to its parent."""
        current = self.current_view().node
        if current.is_group and current.expanded:
            current.expanded = False
            return
        if current.parent_id:
            self.select_node(current.parent_id)

    def toggle_current(self) -> None:
        """Toggle the group at the cursor."""
        current = self.current_view().node
        if current.is_group:
            current.expanded = not current.expanded

    def open_current(self) -> str | None:
        """Open the current section or toggle groups when appropriate."""
        current = self.current_view().node
        if current.is_group:
            current.expanded = not current.expanded
            return None
        return current.section_id

    def select_node(self, node_id: str) -> bool:
        """Select a specific node if it is visible."""
        visible = self.visible_nodes()
        for index, item in enumerate(visible):
            if item.node.node_id == node_id:
                self.cursor = index
                return True
        return False

    def select_section(self, section_id: str) -> bool:
        """Reveal and select the leaf node that owns a section."""
        target = None
        for node in self.nodes_by_id.values():
            if node.section_id == section_id:
                target = node
                break
        if target is None:
            return False

        self._expand_ancestors(target)
        return self.select_node(target.node_id)

    def _expand_ancestors(self, node: MenuNode) -> None:
        current = node
        while current.parent_id:
            parent = self.nodes_by_id[current.parent_id]
            parent.expanded = True
            current = parent

    def leaf_section_ids(self) -> list[str]:
        """Return all leaf section identifiers."""
        values: list[str] = []
        for node in self.nodes_by_id.values():
            if node.is_leaf and node.section_id is not None:
                values.append(node.section_id)
        return values

    def max_depth(self) -> int:
        """Return the deepest currently indexed menu level."""
        return max((view.depth for view in self.visible_nodes()), default=0)

    def breadcrumb_for_section(self, section_id: str) -> list[str]:
        """Build a breadcrumb list for a leaf section."""
        target = None
        for node in self.nodes_by_id.values():
            if node.section_id == section_id:
                target = node
                break
        if target is None:
            return []

        names = [target.label]
        current = target
        while current.parent_id:
            parent = self.nodes_by_id[current.parent_id]
            names.append(parent.label)
            current = parent
        names.reverse()
        return names
