"""
Operation and simulation catalog.

The application simulates operational views inside the main scrollable content
surface. These metadata entries describe those views for dashboards, menus,
and help sections.
"""

from __future__ import annotations

OPERATION_LIBRARY = {
    "scan": {
        "label": "Network Scan",
        "title": "NETWORK SCAN",
        "subtitle": "Live output streamed directly into the main document view",
        "summary": "A lightweight scan simulator that streams port states into the scrollable content surface.",
        "why_it_exists": [
            "Demonstrates a fluid log view without using a dedicated execution sidebar.",
            "Shows how long-running activity can coexist with normal document-like scrolling.",
            "Acts as a reusable pattern for future live modules such as inventory or reporting tasks.",
        ],
        "quick_actions": [
            "Press r to rerun the simulation.",
            "Use normal scrolling keys to inspect older output.",
            "Switch back to the menu at any time with TAB or ESC.",
        ],
        "simulation_profile": {
            "targets": ["127.0.0.1", "127.0.0.2", "127.0.0.3", "127.0.0.4", "127.0.0.5"],
            "ports": [22, 80, 443, 8080, 3389, 8443],
            "open_ports": [22, 80, 443],
            "target_delay": 0.22,
            "port_delay": 0.08,
        },
        "cards": [
            {
                "title": "Interface pattern",
                "body": "The scan log is intentionally rendered as normal content lines. That keeps the overall layout simpler and makes the whole application feel more like a document-oriented workspace.",
            },
            {
                "title": "Scalability",
                "body": "Future modules can reuse this pattern for exports, diagnostics, or status streams without introducing new panels.",
            },
        ],
    },
    "brute": {
        "label": "Brute Force",
        "title": "BRUTE FORCE",
        "subtitle": "Credential attempts displayed as a linear scroll history",
        "summary": "A simulated credential workflow that prioritizes readability over gimmicks.",
        "why_it_exists": [
            "Illustrates how event streams remain readable inside a single-column content surface.",
            "Provides a second long-running example that is visually distinct from scan output.",
            "Exercises the same runtime model used by other live sections so the architecture stays reusable.",
        ],
        "quick_actions": [
            "Press r to restart the credential sequence.",
            "Scroll naturally to inspect the previous attempts.",
            "Return to the menu whenever you want without interrupting the section model.",
        ],
        "simulation_profile": {
            "credentials": [
                ("admin", "admin"),
                ("root", "toor"),
                ("ops", "welcome1"),
                ("guest", "guest"),
                ("kali", "kali"),
            ],
            "attempt_delay": 0.18,
            "result_delay": 0.08,
            "success_pair": ("kali", "kali"),
        },
        "cards": [
            {
                "title": "Readable by design",
                "body": "Short lines and steady pacing make the sequence easy to scan even on smaller terminals.",
            },
            {
                "title": "Reusable behavior",
                "body": "The same controller could later drive job logs, deployment output, or test summaries with very little extra UI code.",
            },
        ],
    },
    "progress": {
        "label": "Progress Demo",
        "title": "PROGRESS DEMO",
        "subtitle": "An animated status card rendered inside the main content flow",
        "summary": "A simple progress activity that proves animations do not require extra chrome.",
        "why_it_exists": [
            "Demonstrates responsive updates without introducing a status dock or execution rail.",
            "Gives the settings page a quick way to validate refresh and density changes.",
            "Shows how active state can remain lightweight and readable inside a scroll-first layout.",
        ],
        "quick_actions": [
            "Press s to start the progress cycle.",
            "Press r to reset the activity.",
            "Scroll normally; the section remains a standard content surface.",
        ],
        "simulation_profile": {
            "duration_seconds": 4.0,
            "refresh_delay": 0.05,
        },
        "cards": [
            {
                "title": "No extra panel needed",
                "body": "The progress view lives comfortably inside the same content stream as every other section, which keeps the overall interface calmer and more consistent.",
            },
            {
                "title": "Good testing tool",
                "body": "Because it updates frequently, the progress section is a convenient way to validate theme, refresh, and spacing changes.",
            },
        ],
    },
    "operations-overview": {
        "label": "Operations Overview",
        "title": "OPERATIONS OVERVIEW",
        "subtitle": "A map of all live views and how they fit into the system",
        "summary": "Overview section that explains the purpose and interaction model of the live operations group.",
        "why_it_exists": [
            "Introduces the live sections without sending users directly into a stream view.",
            "Acts as a stable landing page for the operations group.",
            "Provides architecture context when the application grows with more active modules.",
        ],
        "quick_actions": [
            "Open Network Scan for streaming scan output.",
            "Open Brute Force for a credential attempt simulation.",
            "Open Progress Demo to preview responsive in-place updates.",
        ],
        "simulation_profile": {},
        "cards": [
            {
                "title": "Shared pattern",
                "body": "All operation sections write into the main scrollable surface so the user only has one mental model for reading information.",
            },
            {
                "title": "Extensible foundation",
                "body": "New live tools can plug into the same base class and keep the interface consistent.",
            },
        ],
    },
}
