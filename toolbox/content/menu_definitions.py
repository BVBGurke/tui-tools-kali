"""
Menu tree definitions.
"""

from __future__ import annotations

from toolbox.models.navigation import MenuNode


def get_menu_definition() -> list[MenuNode]:
    """Build and return the default tree used by the application."""
    return build_menu_nodes()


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
                MenuNode("tools-cmd-search", "Command Search", "kali:cmd-search", "Search all known tools and commands by keyword.", icon="??"),
            ],
        ),
        # ── KALI LINUX MAIN MENU ──────────────────────────────────────────────
        MenuNode(
            node_id="kali",
            label="Kali Linux",
            description="Full Kali Linux toolset organized by category.",
            icon="KL",
            expanded=False,
            children=[
                # [1] Information Gathering
                MenuNode(
                    node_id="kali-info",
                    label="[1] Information Gathering",
                    description="Reconnaissance and OSINT tools.",
                    icon="IG",
                    children=[
                        MenuNode("kali-info-dns",   "DNS Analysis",          "kali:info-dns",   "DNSRecon, Dig, Fierce, Cloudfail",              icon="DN"),
                        MenuNode("kali-info-osint",  "OSINT",                 "kali:info-osint",  "theHarvester, Maltego, Spiderfoot, Recon-ng",    icon="OS"),
                        MenuNode("kali-info-ports",  "Port & Route Analysis", "kali:info-ports",  "Nmap, Zenmap, Netdiscover, Dmitry",              icon="PR"),
                        MenuNode("kali-info-smb",    "SMB / SNMP",            "kali:info-smb",    "Enum4linux, Snmpcheck",                          icon="SB"),
                    ],
                ),
                # [2] Vulnerability Analysis
                MenuNode(
                    node_id="kali-vuln",
                    label="[2] Vulnerability Analysis",
                    description="Scanners, fuzzers, and assessment utilities.",
                    icon="VA",
                    children=[
                        MenuNode("kali-vuln-scanners",   "Vulnerability Scanners", "kali:vuln-scanners",   "GVM (OpenVAS), Nikto, Legion",           icon="VS"),
                        MenuNode("kali-vuln-fuzzing",     "Fuzzing Tools",          "kali:vuln-fuzzing",     "Spike, Voiphopper",                      icon="FZ"),
                        MenuNode("kali-vuln-assessment",  "Assessment Tools",       "kali:vuln-assessment",  "Unix-privesc-check, Yersinia",            icon="AT"),
                    ],
                ),
                # [3] Web Application Analysis
                MenuNode(
                    node_id="kali-web",
                    label="[3] Web Application Analysis",
                    description="Web scanners, crawlers, and fuzzers.",
                    icon="WA",
                    children=[
                        MenuNode("kali-web-cms",      "CMS Scanners",       "kali:web-cms",      "WPScan, JoomScan, Droopescan",                   icon="CM"),
                        MenuNode("kali-web-crawlers",  "Web Crawlers",       "kali:web-crawlers",  "Burp Suite, OWASP ZAP, Skipfish, Dirb",          icon="WC"),
                        MenuNode("kali-web-fuzzers",   "Web Fuzzers",        "kali:web-fuzzers",   "Ffuf, Gobuster, Wfuzz",                          icon="WF"),
                        MenuNode("kali-web-vulns",     "Web Vulnerabilities","kali:web-vulns",     "Nikto, Commix",                                  icon="WV"),
                    ],
                ),
                # [4] Database Assessment
                MenuNode(
                    node_id="kali-db",
                    label="[4] Database Assessment",
                    description="SQL injection and database audit tools.",
                    icon="DA",
                    children=[
                        MenuNode("kali-db-sqli", "SQL Injection", "kali:db-sqli", "SQLMap, JSQL Injection, Oscanner, BBQSQL", icon="SQ"),
                    ],
                ),
                # [5] Password Attacks
                MenuNode(
                    node_id="kali-pw",
                    label="[5] Password Attacks",
                    description="Online and offline credential attacks.",
                    icon="PA",
                    children=[
                        MenuNode("kali-pw-online",  "Online Attacks",      "kali:pw-online",  "Hydra, Medusa, Ncrack, Patator",                icon="OA"),
                        MenuNode("kali-pw-offline",  "Offline Attacks",     "kali:pw-offline",  "John the Ripper, Hashcat, Samdump2",            icon="OF"),
                        MenuNode("kali-pw-utils",    "Password Utilities",  "kali:pw-utils",    "CeWL, Crunch, Mimikatz (via Wine)",             icon="PU"),
                    ],
                ),
                # [6] Wireless Attacks
                MenuNode(
                    node_id="kali-wireless",
                    label="[6] Wireless Attacks",
                    description="WiFi, Bluetooth, RFID, and SDR tools.",
                    icon="WR",
                    children=[
                        MenuNode("kali-wifi",      "WiFi Analysis",  "kali:wifi",      "Aircrack-ng, Wifite, Kismet, Reaver",           icon="WI"),
                        MenuNode("kali-bluetooth",  "Bluetooth Tools","kali:bluetooth",  "BlueMaho, Bluelog, Spooftooph",                 icon="BT"),
                        MenuNode("kali-rfid",       "RFID / NFC / SDR","kali:rfid",     "Proxmark3, GQRX, Chirp",                        icon="RF"),
                    ],
                ),
                # [7] Reverse Engineering
                MenuNode(
                    node_id="kali-re",
                    label="[7] Reverse Engineering",
                    description="Disassemblers and runtime debuggers.",
                    icon="RE",
                    children=[
                        MenuNode("kali-re-disasm", "Disassemblers", "kali:re-disasm", "Ghidra, Radare2, IDA Free",  icon="DS"),
                        MenuNode("kali-re-debug",   "Debuggers",     "kali:re-debug",   "Edb-debugger, OllyDbg",     icon="DB"),
                    ],
                ),
                # [8] Exploitation Tools
                MenuNode(
                    node_id="kali-exploit",
                    label="[8] Exploitation Tools",
                    description="Frameworks, exploit search, and social engineering.",
                    icon="ET",
                    children=[
                        MenuNode("kali-exploit-fw",     "Frameworks",        "kali:exploit-fw",     "Metasploit Framework, Armitage",              icon="FW"),
                        MenuNode("kali-exploit-search",  "Exploit Search",    "kali:exploit-search",  "Searchsploit, Roo",                           icon="ES"),
                        MenuNode("kali-exploit-se",      "Social Engineering","kali:exploit-se",      "Social-Engineer Toolkit (SET), BeEF",         icon="SE"),
                    ],
                ),
                # [9] Sniffing & Spoofing
                MenuNode(
                    node_id="kali-sniff",
                    label="[9] Sniffing & Spoofing",
                    description="Network capture, MITM, and spoofing tools.",
                    icon="SS",
                    children=[
                        MenuNode("kali-sniff-net",   "Network Sniffers", "kali:sniff-net",   "Wireshark, Ettercap, Netsniff-ng",              icon="NS"),
                        MenuNode("kali-sniff-mitm",   "Spoofing & MITM",  "kali:sniff-mitm",   "Bettercap, Responder, Mitmproxy",               icon="SM"),
                        MenuNode("kali-sniff-web",    "Mail / Web",       "kali:sniff-web",    "Evilginx2, King-Phisher",                       icon="MW"),
                    ],
                ),
                # [10] Post Exploitation
                MenuNode(
                    node_id="kali-post",
                    label="[10] Post Exploitation",
                    description="Persistence, tunneling, and privilege escalation.",
                    icon="PE",
                    children=[
                        MenuNode("kali-post-backdoor", "OS Backdoors",          "kali:post-backdoor", "Weevely, Cymothoa, Nishang",              icon="BD"),
                        MenuNode("kali-post-tunnel",    "Tunneling",             "kali:post-tunnel",    "Proxychains, Socat, Chisel",             icon="TN"),
                        MenuNode("kali-post-privesc",   "Privilege Escalation",  "kali:post-privesc",   "BeRoot, LinEnum",                        icon="PX"),
                    ],
                ),
                # [11] Forensics
                MenuNode(
                    node_id="kali-forensics",
                    label="[11] Forensics",
                    description="Digital forensic analysis and memory imaging.",
                    icon="DF",
                    children=[
                        MenuNode("kali-forensics-suite", "Forensic Suites",   "kali:forensics-suite", "Autopsy, Sleuth Kit",                    icon="FS"),
                        MenuNode("kali-forensics-carve",  "Imaging & Carving", "kali:forensics-carve",  "Binwalk, Scalpel, Foremost",             icon="IC"),
                        MenuNode("kali-forensics-mem",    "Memory Forensics",  "kali:forensics-mem",    "Volatility",                             icon="MF"),
                    ],
                ),
                # [12] Reporting
                MenuNode(
                    node_id="kali-reporting",
                    label="[12] Reporting Tools",
                    description="Documentation and case management utilities.",
                    icon="RT",
                    children=[
                        MenuNode("kali-reporting-doc", "Documentation", "kali:reporting", "CherryTree, Faraday, Maltego CaseFile", icon="DC"),
                    ],
                ),
                # [13] Social Engineering
                MenuNode(
                    node_id="kali-social",
                    label="[13] Social Engineering",
                    description="Phishing frameworks and payload delivery.",
                    icon="SG",
                    children=[
                        MenuNode("kali-social-phish", "Phishing & Payloads", "kali:social-eng", "SET, King-Phisher, Msfvenom", icon="PH"),
                    ],
                ),
                # [14] Network Commands
                MenuNode(
                    node_id="kali-network-cmds",
                    label="[14] Network Commands",
                    description="System-level network configuration and control.",
                    icon="NC",
                    children=[
                        MenuNode("kali-net-forward",      "IP Forwarding",     "kali:net-forward",      "Enable IPv4 packet forwarding for routing.",      icon="FW"),
                        MenuNode("kali-net-bettercap",     "Bettercap Network", "kali:net-bettercap",     "Launch Bettercap for network monitoring.",        icon="BC"),
                        MenuNode("kali-net-probe",         "Network Probe",     "kali:net-probe",         "Enable Bettercap network probe.",                 icon="NP"),
                        MenuNode("kali-net-arp-spoof",     "ARP Spoofing",     "kali:net-arp-spoof",     "Configure ARP spoofing (MITM setup).",            icon="AS"),
                        MenuNode("kali-net-dns-spoof",     "DNS Spoofing",     "kali:net-dns-spoof",     "Configure DNS spoofing address.",                 icon="DS"),
                        MenuNode("kali-net-spoof-enable",  "Spoofing Enable",  "kali:net-spoof-enable",  "Activate ARP and DNS spoofing.",                  icon="SE"),
                    ],
                ),
                # [14] System Services
                MenuNode(
                    node_id="kali-services",
                    label="[15] System Services",
                    description="System service management and APT package operations.",
                    icon="SV",
                    children=[
                        MenuNode(
                            node_id="kali-apt",
                            label="APT Package Manager",
                            description="Update, install, and search Kali packages.",
                            icon="AP",
                            children=[
                                MenuNode("kali-apt-update",      "apt update",     "kali:apt-update",      "Run sudo apt update to refresh package lists.",      icon="AU"),
                                MenuNode("kali-apt-install",     "apt install",    "kali:apt-install",     "Install a package with sudo apt install.",           icon="AI"),
                                MenuNode("kali-apt-pkg-search",  "apt search",     "kali:apt-pkg-search",  "Search the apt package index for a term.",           icon="AS"),
                            ],
                        ),
                        MenuNode("kali-svc-ssh", "SSH Server",        "kali:svc-ssh", "Start, stop, or check the status of SSH.",     icon="SH"),
                        MenuNode("kali-svc-web", "Web Server",        "kali-svc-web", "Manage Apache and Nginx web servers.",         icon="WB"),
                        MenuNode("kali-svc-db",  "Database Services", "kali:svc-db",  "Manage PostgreSQL and MySQL/MariaDB services.", icon="DB"),
                    ],
                ),
            ],
        ),
        # ── SETTINGS ─────────────────────────────────────────────────────────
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
