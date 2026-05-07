"""
Architecture- and UX-oriented reference content.

This catalog supports the help and about sections with structured copy that
describes the redesigned system from both a technical and experiential angle.
"""

from __future__ import annotations

ARCHITECTURE_OVERVIEW_ITEMS = [
    {
        "layer": "Configuration",
        "detail": "Owns immutable defaults, filesystem paths, palette definitions, and layout thresholds.",
    },
    {
        "layer": "Models",
        "detail": "Provide typed representations for navigation, settings, and workspace state.",
    },
    {
        "layer": "Content catalogs",
        "detail": "Describe menus, workspace metadata, help copy, operations, and settings schema in a data-driven way.",
    },
    {
        "layer": "Services",
        "detail": "Handle persistence, workspace snapshots, simulation runners, summaries, and menu construction.",
    },
    {
        "layer": "Sections",
        "detail": "Prepare human-readable documents for each feature area without knowing how curses draws them.",
    },
    {
        "layer": "UI",
        "detail": "Computes layout, resolves themes, renders ASCII headers, and paints the single scrollable surface.",
    },
]

UX_MANIFESTO = [
    {
        "title": "A document before a dashboard",
        "body": "The interface is organized around one readable surface. That reduces context switching and makes the application feel calmer than a collection of disconnected widgets.",
    },
    {
        "title": "Panels only when necessary",
        "body": "The redesign deliberately avoids multiple permanent panes. A navigation rail is enough; everything else should flow through content.",
    },
    {
        "title": "Visible orientation at all times",
        "body": "Large ASCII headers and breadcrumbs make it obvious where you are, even after long scrolling sessions or fast menu changes.",
    },
    {
        "title": "Configuration is part of the product",
        "body": "Settings are not hidden implementation detail. The application treats them as a first-class feature and exposes them directly in the interface.",
    },
    {
        "title": "Every empty state should still be useful",
        "body": "A professional tool should help even before it has data. Ready-made folder structures and explanatory notes keep the workspace meaningful from day one.",
    },
]

EXTENSIBILITY_CHECKLIST = [
    "Add a new catalog entry if the feature introduces metadata or copy that should stay data-driven.",
    "Create a section class when the feature needs its own content document or interaction behavior.",
    "Add a service only when logic deserves reuse or persistence beyond one section.",
    "Keep curses drawing inside the UI layer; sections should build lines, not windows.",
    "Prefer typed models over free-form dictionaries once state is shared across modules.",
]

QUALITY_GUARDS = [
    "No right-side execution panel should be reintroduced unless a feature proves that the scroll-first model cannot support it.",
    "All live activity should default to the same content stream model before a more complex interaction pattern is considered.",
    "Settings changes should remain validated and file-backed to avoid drift between runtime and persisted state.",
    "New sections should expose meaningful subtitles so ASCII headers continue to orient the user quickly.",
    "Menu growth should favor deeper groups instead of a bloated top-level list.",
]
