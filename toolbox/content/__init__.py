"""
Data catalogs that describe menus, sections, workspace categories, and settings.
"""

from .help_catalog import (
    ABOUT_FACTS,
    DESIGN_PRINCIPLES,
    HELP_CARDS,
    INTERACTION_MODEL_NOTES,
    KEYBOARD_GUIDE,
)
from .dashboard_catalog import (
    DASHBOARD_GROUP_SUMMARIES,
    DASHBOARD_INTRO_CARDS,
    DASHBOARD_ROADMAP_ITEMS,
    DASHBOARD_WORKFLOW_LANES,
)
from .architecture_catalog import (
    ARCHITECTURE_OVERVIEW_ITEMS,
    EXTENSIBILITY_CHECKLIST,
    QUALITY_GUARDS,
    UX_MANIFESTO,
)
from .menu_definitions import build_menu_nodes, get_menu_definition
from .operations_catalog import OPERATION_LIBRARY
from .settings_schema import build_setting_groups
from .tools_catalog import TOOL_CATALOG
from .workspace_catalog import WORKSPACE_CATEGORY_CATALOG

__all__ = [
    "TOOL_CATALOG",
    "ABOUT_FACTS",
    "ARCHITECTURE_OVERVIEW_ITEMS",
    "DASHBOARD_GROUP_SUMMARIES",
    "DASHBOARD_INTRO_CARDS",
    "DASHBOARD_ROADMAP_ITEMS",
    "DASHBOARD_WORKFLOW_LANES",
    "DESIGN_PRINCIPLES",
    "EXTENSIBILITY_CHECKLIST",
    "HELP_CARDS",
    "INTERACTION_MODEL_NOTES",
    "KEYBOARD_GUIDE",
    "OPERATION_LIBRARY",
    "QUALITY_GUARDS",
    "UX_MANIFESTO",
    "WORKSPACE_CATEGORY_CATALOG",
    "build_menu_nodes",
    "build_setting_groups",
    "get_menu_definition",
]
