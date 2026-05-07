"""
Catalog of built-in Kali Linux utility tools and helper commands.
"""

from __future__ import annotations

from shutil import which

from toolbox.models.tool import ToolDefinition


def _security_tool_audit() -> list[str]:
    """Check whether common penetration-testing tools are installed."""
    tools = [
        "nmap",
        "tcpdump",
        "hydra",
        "sqlmap",
        "nikto",
        "john",
        "airmon-ng",
        "msfconsole",
        "gobuster",
    ]
    lines = ["Security tool availability:"]
    for binary in tools:
        available = which(binary) is not None
        status = "installed" if available else "missing"
        lines.append(f"- {binary}: {status}")
    return lines


TOOL_CATALOG: list[ToolDefinition] = [
    ToolDefinition(
        tool_id="system-info",
        label="System Info",
        description="Collect basic host information for the current Kali environment.",
        category="System",
        command_groups=[
            ("Kernel", ["uname", "-a"]),
            ("Distribution", ["cat", "/etc/os-release"]),
            ("CPU", ["lscpu"]),
            ("Memory", ["free", "-h"]),
            ("Disk", ["df", "-h", "/"]),
        ],
    ),
    ToolDefinition(
        tool_id="network-info",
        label="Network Info",
        description="Inspect available network interfaces and routing state.",
        category="Network",
        command_groups=[
            ("Interfaces", ["ip", "addr"]),
            ("Routes", ["ip", "route"]),
            ("Listening sockets", ["ss", "-tulwn"]),
        ],
    ),
    ToolDefinition(
        tool_id="security-audit",
        label="Security Audit",
        description="Validate that essential Kali penetration-testing tools are available.",
        category="Security",
        check_function=_security_tool_audit,
    ),
]
