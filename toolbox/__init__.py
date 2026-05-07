"""
Top-level package for the rebuilt Hacking Toolbox application.

The package is intentionally split into:

- configuration and immutable defaults
- typed models for navigation, settings, and workspace data
- services for persistence and derived state
- section controllers that provide feature-specific content
- UI rendering helpers that keep curses-specific code isolated

The root-level modules in the project act as thin compatibility wrappers
around this package so the application remains easy to launch with
``python main.py`` while the internal architecture stays modular.
"""

from .bootstrap import launch

__all__ = ["launch"]
