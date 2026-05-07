"""
TUI Application entry point with Kali Linux tool integration.
"""

from __future__ import annotations

import json
import curses
import shlex
import subprocess
from pathlib import Path

from src.config.settings import ToolboxSettings
from src.tui.content_providers import content_provider_execute_command, content_provider_help
from src.tui.framework import TUIFramework
from toolbox.content.menu_definitions import get_menu_definition

TERMINAL_COMMANDS_PATH = Path(__file__).parent.parent.parent / "terminal_commands.txt"

KALI_CONFIG_PATH = Path(__file__).parent.parent.parent / "toolbox" / "content" / "kali_tools_config.json"

# =============================================================================
# KALI LINUX TOOL CATALOG (Fallback if JSON not found)
# =============================================================================
KALI_CATEGORIES = {
    "information-gathering": {
        "label": "Information Gathering",
        "description": "Reconnaissance and OSINT tools.",
        "tools": [
            {"id": "dnsrecon", "name": "DNSRecon", "desc": "DNS enumeration and attack tool.", "command": "dnsrecon --help"},
            {"id": "dig", "name": "dig", "desc": "Flexible DNS query tool.", "command": "dig --help"},
            {"id": "fierce", "name": "Fierce", "desc": "Domain footprinting tool.", "command": "fierce --help"},
            {"id": "theharvester", "name": "theHarvester", "desc": "Gather emails, subdomains, hosts.", "command": "theHarvester --help"},
            {"id": "recon-ng", "name": "Recon-ng", "desc": "Modular reconnaissance framework.", "command": "recon-ng --help"},
        ],
    },
    "port-scanning": {
        "label": "Port & Service Scanning",
        "description": "Network mapping and service detection.",
        "tools": [
            {"id": "nmap", "name": "Nmap", "desc": "Network discovery and security scanner.", "command": "nmap --help"},
            {"id": "masscan", "name": "Masscan", "desc": "Fast TCP port scanner.", "command": "masscan --help"},
            {"id": "zenmap", "name": "Zenmap", "desc": "GUI for Nmap.", "command": "zenmap --help"},
            {"id": "netdiscover", "name": "Netdiscover", "desc": "Network discovery tool.", "command": "netdiscover --help"},
        ],
    },
    "vulnerability-analysis": {
        "label": "Vulnerability Analysis",
        "description": "Scanners, fuzzers, and assessment utilities.",
        "tools": [
            {"id": "gvm", "name": "GVM/OpenVAS", "desc": "Greenbone Vulnerability Management.", "command": "gvm-check-config"},
            {"id": "nikto", "name": "Nikto", "desc": "Web server vulnerability scanner.", "command": "nikto --help"},
            {"id": "leaves", "name": "Leaves", "desc": "Web application security scanner.", "command": "leaves --help"},
        ],
    },
    "web-applications": {
        "label": "Web Applications",
        "description": "Web scanners, crawlers, and fuzzers.",
        "tools": [
            {"id": "wpscan", "name": "WPScan", "desc": "WordPress vulnerability scanner.", "command": "wpscan --help"},
            {"id": "zap", "name": "OWASP ZAP", "desc": "Web application security scanner.", "command": "zap.sh --help"},
            {"id": "skipfish", "name": "Skipfish", "desc": "Active web application security scanner.", "command": "skipfish --help"},
            {"id": "ffuf", "name": "FFUF", "desc": "Fast web fuzzer.", "command": "ffuf -h"},
            {"id": "gobuster", "name": "Gobuster", "desc": "Directory and DNS brute-forcing.", "command": "gobuster dir -h"},
        ],
    },
    "password-attacks": {
        "label": "Password Attacks",
        "description": "Online and offline credential attacks.",
        "tools": [
            {"id": "hydra", "name": "Hydra", "desc": "Online password auditing tool.", "command": "hydra --help"},
            {"id": "medusa", "name": "Medusa", "desc": "Fast and versatile login cracker.", "command": "medusa --help"},
            {"id": "hashcat", "name": "Hashcat", "desc": "Fast password recovery by using GPUs.", "command": "hashcat --help"},
            {"id": "john", "name": "John the Ripper", "desc": "Password cracker.", "command": "john --help"},
        ],
    },
    "wireless": {
        "label": "Wireless Attacks",
        "description": "WiFi, Bluetooth, RFID, and SDR tools.",
        "tools": [
            {"id": "aircrack-ng", "name": "Aircrack-ng", "desc": "WiFi security auditing tool.", "command": "airmon-ng start"},
            {"id": "wifite", "name": "Wifite", "desc": "Automated wireless attack tool.", "command": "wifite2 --help"},
            {"id": "kismet", "name": "Kismet", "desc": "Network detector and detector tool.", "command": "kismet --help"},
        ],
    },
    "exploitation": {
        "label": "Exploitation Tools",
        "description": "Frameworks, exploit search, and social engineering.",
        "tools": [
            {"id": "metasploit", "name": "Metasploit", "desc": "Penetration testing framework.", "command": "msfconsole"},
            {"id": "searchsploit", "name": "Searchsploit", "desc": "Search Metasploit exploits.", "command": "searchsploit"},
            {"id": "beef", "name": "BeEF", "desc": "Browser Exploitation Framework.", "command": "beef -h"},
            {"id": "sqlmap", "name": "SQLMap", "desc": "SQL injection tool.", "command": "sqlmap --help"},
        ],
    },
    "forensics": {
        "label": "Forensics",
        "description": "Digital forensic analysis and memory imaging.",
        "tools": [
            {"id": "autopsy", "name": "Autopsy", "desc": "Digital forensics platform.", "command": "autopsy --help"},
            {"id": "volatility", "name": "Volatility", "desc": "Memory forensics framework.", "command": "volatility --help"},
            {"id": "binwalk", "name": "Binwalk", "desc": "Firmware analysis and extraction.", "command": "binwalk --help"},
        ],
    },
    "social-engineering": {
        "label": "Social Engineering",
        "description": "Phishing frameworks and payload delivery.",
        "tools": [
            {"id": "set", "name": "Social-Engineer Toolkit", "desc": "Social engineering attack platform.", "command": "setup setoolkit"},
            {"id": "evilginx", "name": "Evilginx2", "desc": "Man-in-the-middle phishing framework.", "command": "evilginx2 --help"},
        ],
    },
    "system-services": {
        "label": "System Services",
        "description": "System service management and APT package operations.",
        "tools": [
            {"id": "apt-update", "name": "apt update", "desc": "Refresh package lists.", "command": "sudo apt update"},
            {"id": "apt-upgrade", "name": "apt upgrade", "desc": "Upgrade all packages.", "command": "sudo apt upgrade -y"},
            {"id": "systemctl-status", "name": "systemctl status", "desc": "Check service status.", "command": "systemctl status ssh"},
            {"id": "ip-forward", "name": "Enable IP Forwarding", "desc": "Enable IPv4 forwarding.", "command": "sudo sysctl -w net.ipv4.ip_forward=1"},
        ],
    },
}


def load_kali_tools_from_config() -> dict[str, dict]:
    """
    Load Kali tools from JSON configuration file.
    Returns the config dict, or empty dict if file not found.
    """
    try:
        if KALI_CONFIG_PATH.exists():
            return json.loads(KALI_CONFIG_PATH.read_text(encoding="utf-8"))
    except Exception:
        pass
    return {}


def get_kali_tools() -> list[tuple[str, str, str, str]]:
    """
    Build a flat list of Kali tools from the categorized catalog.
    Falls back to KALI_CATEGORIES if JSON config is unavailable.
    Returns list of (category_label, tool_id, tool_name, tool_desc).
    """
    # Try loading from JSON config
    config = load_kali_tools_from_config()
    if config and "categories" in config:
        # Build from JSON config
        tools: list[tuple[str, str, str, str]] = []
        for cat_name, cat_data in config["categories"].items():
            category_label = cat_data.get("label", cat_name.replace("-", " ").title())
            for tool in cat_data.get("tools", []):
                tools.append((category_label, tool["id"], tool["name"], tool["desc"]))
        return tools if tools else get_kali_tools_from_catalog()
    
    # Fall back to hardcoded catalog
    return get_kali_tools_from_catalog()


def get_kali_tools_from_catalog() -> list[tuple[str, str, str, str]]:
    """
    Build tool list from KALI_CATEGORIES dictionary (fallback).
    """
    tools: list[tuple[str, str, str, str]] = []
    for category, data in KALI_CATEGORIES.items():
        category_label = data["label"]
        for tool in data["tools"]:
            tools.append((category_label, tool["id"], tool["name"], tool["desc"]))
    return tools


# =============================================================================
# APP CLASS
# =============================================================================


class App:
    """Hauptanwendung für das TUI-Framework."""

    def __init__(self, app_name: str = "TUI Tools", tagline: str = ""):
        self.app_name = app_name
        self.tagline = tagline or f"{app_name} v1.0"
        self.settings = ToolboxSettings()
        self.menu_definition = get_menu_definition()
        self.kali_tools = get_kali_tools()

    def run(self, stdscr) -> None:
        """Startet die TUI-Anwendung."""
        menu_items = self.menu_definition()
        content_provider = self._get_content_provider()

        framework = TUIFramework(
            title=self.app_name,
            tagline=self.tagline,
            menu_items=menu_items,
            content_provider=content_provider,
            settings=self.settings,
            on_reload=self._reload,
        )
        framework.run(stdscr)

    def _get_content_provider(self):
        """Erstellt einen Content-Provider, der zwischen execute_command und help umschaltet."""
        commands = self._load_commands()
        active_item_id = self.menu_definition.active_item_id
        return lambda id, width, height: (
            content_provider_execute_command(id, width, height)
            if id == active_item_id
            else content_provider_help(id, width, height)
        )

    def _load_commands(self) -> dict[str, str]:
        """Lädt Kommandos aus terminal_commands.txt."""
        commands = {}
        try:
            content = TERMINAL_COMMANDS_PATH.read_text(encoding="utf-8")
            for line in content.splitlines():
                line = line.strip()
                if not line or line.startswith("#"):
                    continue
                parts = line.split(None, 1)
                if len(parts) >= 2:
                    key, value = parts
                    commands[key.strip()] = value.strip()
        except Exception:
            pass
        return commands

    def _reload(self) -> None:
        """Neulädt die Menüdefinition."""
        self.menu_definition = get_menu_definition()

    def execute_kali_command(self, tool_id: str, category: str, width: int, height: int) -> None:
        """
        Executes a Kali Linux command/tool in the terminal.
        
        Args:
            tool_id: The tool identifier (e.g., 'nmap', 'hydra')
            category: The category label
            width: Terminal width
            height: Terminal height
            
        Raises:
            FileNotFoundError: If the tool is not installed.
            subprocess.CalledProcessError: If the command fails.
        """
        # Find tool details from catalog or config
        tool_info = None
        
        # Try config first
        config = load_kali_tools_from_config()
        for cat, cat_data in config.get("categories", {}).items():
            for tool in cat_data.get("tools", []):
                if tool["id"] == tool_id:
                    tool_info = tool
                    break
            if tool_info:
                break
        
        # Fall back to KALI_CATEGORIES
        if not tool_info:
            for cat, data in KALI_CATEGORIES.items():
                for tool in data["tools"]:
                    if tool["id"] == tool_id:
                        tool_info = tool
                        break
                if tool_info:
                    break
        
        if not tool_info:
            curses.flash()
            curses.addstr(height - 1, 1, f"❌ Tool '{tool_id}' not found in catalog!")
            return
        
        tool_name = tool_info["name"]
        tool_desc = tool_info["desc"]
        command = tool_info.get("command", f"{tool_name} --help")
        
        # Display tool info first
        header = f"\n{'=' * width}\n"
        header += f" {category}\n"
        header += f" {tool_name}\n"
        header += f" {tool_desc}\n"
        header += f"{'=' * width}\n\n"
        
        curses.addstr(height - 1, 1, header.center(width))
        curses.addstr(height, 1, "Press ENTER to execute or ESC to cancel...")
        curses.refresh()
        
        # Wait for user confirmation
        try:
            stdscr.getch()
        except curses.error:
            pass
        
        curses.clear()
        
        # Execute command with timeout
        try:
            result = subprocess.run(
                shlex.split(command),
                capture_output=True,
                text=True,
                timeout=300,  # 5 minute timeout
            )
            
            output = result.stdout + result.stderr
            
            # Clear and show output
            curses.clear()
            curses.move(0, 0)
            
            # Display output in chunks
            line_num = 0
            for line in output.splitlines():
                y = line_num % height
                x = 0
                # Handle line wrapping (simplified)
                if len(line) > width:
                    for i in range(0, len(line), width):
                        wrapped = line[i : i + width]
                        curses.addstr(y, 0, wrapped[:width-1] or " ")
                        if i + width < len(line):
                            y = (y + 1) % height
                else:
                    curses.addstr(y, 0, line[:width-1] or " ")
                line_num += 1
            
            # Add padding if output doesn't fill screen
            remaining = height - line_num
            if remaining > 0:
                for _ in range(remaining):
                    curses.addstr(_ % height, 0, " ")
            
            curses.refresh()
            curses.addstr(height, 1, "Output complete. Press any key to continue...")
            
        except subprocess.TimeoutExpired:
            curses.addstr(height - 1, 1, "⚠️  Command timed out!")
        except FileNotFoundError:
            curses.addstr(height - 1, 1, f"❌ Tool '{tool_name}' is not installed on this system.")
        except subprocess.CalledProcessError as e:
            curses.addstr(height - 1, 1, f"❌ Command failed with return code {e.returncode}")
        except Exception as e:
            curses.addstr(height - 1, 1, f"❌ Error: {str(e)}")
        
        curses.refresh()