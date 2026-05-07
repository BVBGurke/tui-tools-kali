"""
Rich dashboard content used by the landing and about sections.

The goal of this module is twofold:

1. Keep high-level explanatory content out of the section controller itself.
2. Provide structured material that can later be reused in onboarding,
   empty states, or exports without changing the dashboard implementation.
"""

from __future__ import annotations

DASHBOARD_INTRO_CARDS = [
    {
        "title": "Scroll-first shell",
        "body": "The application now behaves like a document workspace. Every major feature writes into the same reading surface, which removes panel fatigue and makes the interface easier to understand at a glance.",
    },
    {
        "title": "Expandable navigation",
        "body": "Feature groups stay compact until you need them. The menu tree is deliberately shallow at the top level and more detailed only when a group is expanded.",
    },
    {
        "title": "In-app configuration",
        "body": "Theme, density, layout, and session behavior all live in a real JSON file that can also be edited directly from within the application.",
    },
]

DASHBOARD_WORKFLOW_LANES = [
    {
        "title": "Explore",
        "steps": [
            "Open Dashboard to get oriented and inspect active settings.",
            "Use Workspace -> Overview to confirm the folder tree is ready.",
            "Move into a category page when you want more detailed context or previews.",
        ],
    },
    {
        "title": "Operate",
        "steps": [
            "Open Operations -> Overview before entering a live simulation.",
            "Use Network Scan or Brute Force when you want to inspect how streamed output behaves inside the content area.",
            "Use Progress Demo to validate that refresh, density, and theme changes still feel responsive.",
        ],
    },
    {
        "title": "Tune",
        "steps": [
            "Open Settings -> Overview to see what the JSON file controls.",
            "Switch to Settings -> Editor to change values without leaving the application.",
            "Use Settings -> Raw JSON when you want to verify the persisted output directly.",
        ],
    },
]

DASHBOARD_GROUP_SUMMARIES = [
    {
        "group": "Dashboard",
        "summary": "The landing surface for orientation, current state, and quick routes into the rest of the system.",
    },
    {
        "group": "Workspace",
        "summary": "Managed content folders that remain meaningful before and after files are added.",
    },
    {
        "group": "Operations",
        "summary": "Live, scrollable simulations that prove the interface no longer needs a detached execution panel.",
    },
    {
        "group": "Settings",
        "summary": "A persistent configuration system that is both file-backed and interactive.",
    },
    {
        "group": "Help",
        "summary": "Design notes and guidance that explain the interaction model without requiring external documentation.",
    },
]

DASHBOARD_ROADMAP_ITEMS = [
    "Attach richer workspace previews for text and markdown files.",
    "Introduce optional filters and search across workspace categories.",
    "Add more live sections that reuse the same content-surface event stream model.",
    "Support plugin-style section registration through a data-driven registry.",
    "Add richer report/export pipelines that reuse the same catalogs shown in-app.",
]
