"""
Navigation tree construction helpers.
"""

from __future__ import annotations

from toolbox.content import build_menu_nodes
from toolbox.models.navigation import MenuModel


def build_menu_model() -> MenuModel:
    """Create the default menu model for the application."""
    return MenuModel(build_menu_nodes())
