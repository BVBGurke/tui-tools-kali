"""
Static copy for the help and about sections.
"""

from __future__ import annotations

KEYBOARD_GUIDE = [
    {
        "title": "Navigation focus",
        "lines": [
            "The application has two focus zones: the menu tree and the content surface.",
            "Use TAB or ESC to move focus back to the menu from content.",
            "Once the content area is focused, normal scrolling keys stay consistent across sections.",
        ],
    },
    {
        "title": "Menu tree",
        "lines": [
            "UP and DOWN move through the visible tree.",
            "LEFT collapses groups or moves focus to a parent node.",
            "RIGHT expands groups or opens a leaf section.",
            "ENTER toggles groups or opens the current leaf.",
        ],
    },
    {
        "title": "Scrolling",
        "lines": [
            "UP and DOWN scroll one line at a time.",
            "PgUp and PgDn move by larger chunks.",
            "HOME jumps to the start; END jumps to the bottom.",
            "Because every section is a document, the same scrolling pattern works everywhere.",
        ],
    },
    {
        "title": "Settings",
        "lines": [
            "The settings interface edits the real JSON file used by the application.",
            "LEFT and RIGHT change the selected value in place.",
            "Press r to reset settings back to their defaults.",
            "Changes take effect immediately where possible.",
        ],
    },
]

HELP_CARDS = [
    {
        "title": "Why the execution panel is gone",
        "body": "Instead of splitting attention between content and a detached output rail, live activity now streams inside the same document surface as everything else. That makes the application calmer and easier to read.",
    },
    {
        "title": "Why the layout scrolls",
        "body": "Scrolling lets sections grow naturally without forcing every feature into a tiny fixed box. It also keeps the UI simpler because you only learn one reading pattern.",
    },
    {
        "title": "Why the menu expands",
        "body": "Expandable groups keep the top-level navigation concise while still leaving space for future modules and deeper feature sets.",
    },
    {
        "title": "Why settings live in-app",
        "body": "Editing preferences from inside the tool reduces friction and makes the configuration system visible instead of hidden behind a manual file edit.",
    },
]

INTERACTION_MODEL_NOTES = [
    "The interface behaves more like a document workspace than a dashboard of panels.",
    "Section headers are intentionally large and explicit so orientation never depends on memory.",
    "A single footer hint line keeps controls visible without cluttering the body of each page.",
    "Workspace sections use real filesystem snapshots so the structure stays useful before and after files exist.",
    "Settings are validated before saving so the configuration file remains stable over time.",
]

DESIGN_PRINCIPLES = [
    {
        "title": "Clarity over spectacle",
        "detail": "Every line on screen should either orient the user, expose meaningful content, or improve confidence in what the application is doing.",
    },
    {
        "title": "One mental model",
        "detail": "The same scroll behavior, section header pattern, and footer hint system apply everywhere possible.",
    },
    {
        "title": "Data-driven first",
        "detail": "Menus, workspace categories, settings, and section summaries are described by catalogs so new features can be added without rewriting the shell.",
    },
    {
        "title": "Small cohesive modules",
        "detail": "Services manage state, sections prepare content, and the renderer only draws; this keeps the architecture easier to evolve.",
    },
    {
        "title": "Graceful empty states",
        "detail": "The tool remains helpful even before the user has created any files or personalized any settings.",
    },
]

ABOUT_FACTS = [
    {"label": "Application", "value": "Hacking Toolbox"},
    {
        "label": "Goal",
        "value": "A modular, scroll-first terminal workspace that feels more like a focused desktop tool than a panel-based prototype.",
    },
    {
        "label": "Architecture",
        "value": "Separated into catalogs, models, services, sections, and UI rendering helpers.",
    },
    {
        "label": "Configuration",
        "value": "Stored in a JSON settings file and editable from the built-in settings interface.",
    },
    {
        "label": "Workspace",
        "value": "Managed folder tree under tool-data with meaningful empty states and future-ready categories.",
    },
]
