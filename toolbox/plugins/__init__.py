"""
Plugin support for third-party or future extensions.

Plugins can add additional tools by exposing a register_tools() function that
returns iterable ToolDefinition objects.
"""

from __future__ import annotations

# This package intentionally remains lightweight. Plugin modules live under
# toolbox/plugins and are discovered dynamically by ToolService.

__all__ = []
