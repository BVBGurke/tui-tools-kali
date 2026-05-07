"""
Menu tree definitions.
"""

from __future__ import annotations

from toolbox.models.navigation import MenuNode


def build_menu_nodes() -> list[MenuNode]:
    """Build the default tree used by the application."""
    return [
        MenuNode(
            node_id="dashboard",
            label="Dashboard",
            section_id="dashboard",
            description="High-level overview of the workspace and current configuration.",
            icon="DB",
        ),
        MenuNode(
            node_id="workspace",
            label="Workspace",
            description="Managed content folders and collection views.",
            icon="WS",
            expanded=True,
            children=[
                MenuNode("workspace-overview", "Overview", "workspace:overview", "Summary of the managed workspace tree.", icon="OV"),
                MenuNode("workspace-exploits", "Exploits", "workspace:exploits", "Research, proofs of concept, and exploit drafts.", icon="EX"),
                MenuNode("workspace-payloads", "Payloads", "workspace:payloads", "Reusable payload patterns and staged variants.", icon="PY"),
                MenuNode("workspace-scans", "Scans", "workspace:scans", "Discovery output, history, and exports.", icon="SC"),
                MenuNode("workspace-wordlists", "Wordlists", "workspace:wordlists", "Username and password collections.", icon="WL"),
                MenuNode("workspace-loot", "Loot", "workspace:loot", "Collected artifacts, hashes, files, and reports.", icon="LT"),
                MenuNode("workspace-notes", "Notes", "workspace:notes", "Context, findings, ideas, and retrospectives.", icon="NT"),
                MenuNode("workspace-scripts", "Scripts", "workspace:scripts", "Helpers, automation, and recon snippets.", icon="SH"),
            ],
        ),
        MenuNode(
            node_id="operations",
            label="Operations",
            description="Live, scrollable simulations and status views.",
            icon="OP",
            expanded=True,
            children=[
                MenuNode("operations-overview", "Overview", "operations:overview", "Purpose and structure of the live operations area.", icon="OV"),
                MenuNode("operations-scan", "Network Scan", "operations:scan", "Streamed scan activity inside the content surface.", icon="NS"),
                MenuNode("operations-brute", "Brute Force", "operations:brute", "Credential attempt simulation in a document view.", icon="BF"),
                MenuNode("operations-progress", "Progress Demo", "operations:progress", "Animated status section without a side panel.", icon="PG"),
            ],
        ),
        MenuNode(
            node_id="tools",
            label="Tools",
            description="Kali Linux utilities and safe system helpers.",
            icon="TL",
            expanded=True,
            children=[
                MenuNode("tools-overview", "Overview", "tools:overview", "Descriptions of the available Kali utility tools.", icon="OV"),
                MenuNode("tools-system", "System Info", "tools:system", "Host resource and environment details.", icon="SI"),
                MenuNode("tools-network", "Network Info", "tools:network", "Interface, route, and socket inspection.", icon="NI"),
                MenuNode("tools-security", "Security Audit", "tools:security", "Check availability of common Kali tools.", icon="SA"),
            ],
        ),
        MenuNode(
            node_id="settings",
            label="Settings",
            description="Preferences and in-app configuration controls.",
            icon="ST",
            expanded=True,
            children=[
                MenuNode("settings-overview", "Overview", "settings:overview", "Settings system overview and file location.", icon="OV"),
                MenuNode("settings-editor", "Editor", "settings:editor", "Interactive settings editor that writes to settings.json.", icon="ED"),
                MenuNode("settings-file", "Raw JSON", "settings:file", "Readable preview of the persisted configuration file.", icon="JS"),
            ],
        ),
        MenuNode(
            node_id="help",
            label="Help",
            description="Interaction model, design notes, and about information.",
            icon="HP",
            expanded=True,
            children=[
                MenuNode("help-guide", "Guide", "help:guide", "Keyboard model and navigation patterns.", icon="GD"),
                MenuNode("help-design", "Design Notes", "help:design", "Why the interface works the way it does.", icon="DN"),
                MenuNode("help-about", "About", "help:about", "Version, architecture, and application summary.", icon="AB"),
            ],
        ),
    ]
