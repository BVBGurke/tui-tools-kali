"""
Catalog of built-in Kali Linux utility tools and helper commands.
"""

from __future__ import annotations

from shutil import which

from toolbox.models.tool import ToolDefinition


# ── Internal helpers ──────────────────────────────────────────────────────────

def _check_binaries(tools: list[tuple[str, str]]) -> list[str]:
    """Return install-status lines for a list of (binary, display_name) pairs."""
    lines: list[str] = []
    for binary, name in tools:
        status = "✓ installed" if which(binary) is not None else "✗ not found"
        lines.append(f"  {status:<14}  {name} ({binary})")
    return lines


def _security_tool_audit() -> list[str]:
    """Check whether common penetration-testing tools are installed."""
    tools = [
        "nmap", "tcpdump", "hydra", "sqlmap", "nikto",
        "john", "airmon-ng", "msfconsole", "gobuster",
    ]
    lines = ["Security tool availability:"]
    for binary in tools:
        available = which(binary) is not None
        status = "installed" if available else "missing"
        lines.append(f"- {binary}: {status}")
    return lines


# ── Per-category check functions ──────────────────────────────────────────────

def _check_info_dns() -> list[str]:
    return _check_binaries([
        ("dnsrecon", "DNSRecon"), ("dig", "Dig"), ("fierce", "Fierce"),
        ("cloudfail", "Cloudfail"),
    ])

def _check_info_osint() -> list[str]:
    return _check_binaries([
        ("theHarvester", "theHarvester"), ("maltego", "Maltego"),
        ("spiderfoot", "Spiderfoot"), ("recon-ng", "Recon-ng"),
    ])

def _check_info_ports() -> list[str]:
    return _check_binaries([
        ("nmap", "Nmap"), ("zenmap", "Zenmap"),
        ("netdiscover", "Netdiscover"), ("dmitry", "Dmitry"),
    ])

def _check_info_smb() -> list[str]:
    return _check_binaries([
        ("enum4linux", "Enum4linux"), ("snmpcheck", "Snmpcheck"),
    ])

def _check_vuln_scanners() -> list[str]:
    return _check_binaries([
        ("gvm-cli", "GVM / OpenVAS"), ("nikto", "Nikto"), ("legion", "Legion"),
    ])

def _check_vuln_fuzzing() -> list[str]:
    return _check_binaries([
        ("spike", "Spike"), ("voiphopper", "VoIPHopper"),
    ])

def _check_vuln_assessment() -> list[str]:
    return _check_binaries([
        ("unix-privesc-check", "Unix-privesc-check"), ("yersinia", "Yersinia"),
    ])

def _check_web_cms() -> list[str]:
    return _check_binaries([
        ("wpscan", "WPScan"), ("joomscan", "JoomScan"), ("droopescan", "Droopescan"),
    ])

def _check_web_crawlers() -> list[str]:
    return _check_binaries([
        ("burpsuite", "Burp Suite"), ("zaproxy", "OWASP ZAP"),
        ("skipfish", "Skipfish"), ("dirb", "Dirb"),
    ])

def _check_web_fuzzers() -> list[str]:
    return _check_binaries([
        ("ffuf", "Ffuf"), ("gobuster", "Gobuster"), ("wfuzz", "Wfuzz"),
    ])

def _check_web_vulns() -> list[str]:
    return _check_binaries([
        ("nikto", "Nikto"), ("commix", "Commix"),
    ])

def _check_db_sqli() -> list[str]:
    return _check_binaries([
        ("sqlmap", "SQLMap"), ("jsql", "JSQL Injection"),
        ("oscanner", "Oscanner"), ("bbqsql", "BBQSQL"),
    ])

def _check_pw_online() -> list[str]:
    return _check_binaries([
        ("hydra", "Hydra"), ("medusa", "Medusa"),
        ("ncrack", "Ncrack"), ("patator", "Patator"),
    ])

def _check_pw_offline() -> list[str]:
    return _check_binaries([
        ("john", "John the Ripper"), ("hashcat", "Hashcat"),
        ("samdump2", "Samdump2"),
    ])

def _check_pw_utils() -> list[str]:
    return _check_binaries([
        ("cewl", "CeWL"), ("crunch", "Crunch"),
    ])

def _check_wifi() -> list[str]:
    return _check_binaries([
        ("aircrack-ng", "Aircrack-ng"), ("wifite", "Wifite"),
        ("kismet", "Kismet"), ("reaver", "Reaver"),
    ])

def _check_bluetooth() -> list[str]:
    return _check_binaries([
        ("bluemaho", "BlueMaho"), ("bluelog", "Bluelog"),
        ("spooftooph", "Spooftooph"),
    ])

def _check_rfid() -> list[str]:
    return _check_binaries([
        ("proxmark3", "Proxmark3"), ("gqrx", "GQRX"), ("chirp", "Chirp"),
    ])

def _check_re_disasm() -> list[str]:
    return _check_binaries([
        ("ghidra", "Ghidra"), ("r2", "Radare2"), ("ida", "IDA Free"),
    ])

def _check_re_debug() -> list[str]:
    return _check_binaries([
        ("edb", "Edb-debugger"), ("ollydbg", "OllyDbg"),
    ])

def _check_exploit_fw() -> list[str]:
    return _check_binaries([
        ("msfconsole", "Metasploit Framework"), ("armitage", "Armitage"),
    ])

def _check_exploit_search() -> list[str]:
    return _check_binaries([
        ("searchsploit", "Searchsploit"),
    ])

def _check_exploit_se() -> list[str]:
    return _check_binaries([
        ("setoolkit", "Social-Engineer Toolkit"), ("beef-xss", "BeEF"),
    ])

def _check_sniff_net() -> list[str]:
    return _check_binaries([
        ("wireshark", "Wireshark"), ("ettercap", "Ettercap"),
        ("netsniff-ng", "Netsniff-ng"),
    ])

def _check_sniff_mitm() -> list[str]:
    return _check_binaries([
        ("bettercap", "Bettercap"), ("responder", "Responder"),
        ("mitmproxy", "Mitmproxy"),
    ])

def _check_sniff_web() -> list[str]:
    return _check_binaries([
        ("evilginx2", "Evilginx2"), ("king-phisher", "King-Phisher"),
    ])

def _check_post_backdoor() -> list[str]:
    return _check_binaries([
        ("weevely", "Weevely"), ("cymothoa", "Cymothoa"),
    ])

def _check_post_tunnel() -> list[str]:
    return _check_binaries([
        ("proxychains", "Proxychains"), ("socat", "Socat"), ("chisel", "Chisel"),
    ])

def _check_post_privesc() -> list[str]:
    return _check_binaries([
        ("beroot", "BeRoot"), ("linenum", "LinEnum"),
    ])

def _check_forensics_suite() -> list[str]:
    return _check_binaries([
        ("autopsy", "Autopsy"), ("blkls", "Sleuth Kit"),
    ])

def _check_forensics_carve() -> list[str]:
    return _check_binaries([
        ("binwalk", "Binwalk"), ("scalpel", "Scalpel"), ("foremost", "Foremost"),
    ])

def _check_forensics_mem() -> list[str]:
    return _check_binaries([
        ("vol", "Volatility 3"), ("vol.py", "Volatility 2"),
    ])

def _check_reporting() -> list[str]:
    return _check_binaries([
        ("cherrytree", "CherryTree"), ("faraday", "Faraday"),
        ("maltego", "Maltego CaseFile"),
    ])

def _check_social_eng() -> list[str]:
    return _check_binaries([
        ("setoolkit", "Social-Engineer Toolkit (SET)"),
        ("king-phisher", "King-Phisher"),
        ("msfvenom", "Msfvenom"),
    ])


# ── Full tool catalog ─────────────────────────────────────────────────────────

TOOL_CATALOG: list[ToolDefinition] = [
    # ── Built-in system helpers ───────────────────────────────────────────────
    ToolDefinition(
        tool_id="execute-command",
        label="Execute Command",
        description="Run arbitrary shell commands in the terminal environment. Type your command and press Enter. Press Ctrl+D or Ctrl+C to stop and see results.",
        category="System",
        command_groups=[
            ("Interactive Shell", []),
        ],
        interactive=True,
    ),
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

    # ── [1] Information Gathering ─────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-info-dns",
        label="DNS Analysis",
        description="Check availability of DNS reconnaissance tools.",
        category="Information Gathering",
        check_function=_check_info_dns,
    ),
    ToolDefinition(
        tool_id="kali-info-osint",
        label="OSINT Tools",
        description="Check availability of OSINT framework tools.",
        category="Information Gathering",
        check_function=_check_info_osint,
    ),
    ToolDefinition(
        tool_id="kali-info-ports",
        label="Port & Route Analysis",
        description="Check availability of port and route scanning tools.",
        category="Information Gathering",
        check_function=_check_info_ports,
    ),
    ToolDefinition(
        tool_id="kali-info-smb",
        label="SMB / SNMP",
        description="Check availability of SMB and SNMP enumeration tools.",
        category="Information Gathering",
        check_function=_check_info_smb,
    ),

    # ── [2] Vulnerability Analysis ────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-vuln-scanners",
        label="Vulnerability Scanners",
        description="Check availability of vulnerability scanning tools.",
        category="Vulnerability Analysis",
        check_function=_check_vuln_scanners,
    ),
    ToolDefinition(
        tool_id="kali-vuln-fuzzing",
        label="Fuzzing Tools",
        description="Check availability of protocol and application fuzzing tools.",
        category="Vulnerability Analysis",
        check_function=_check_vuln_fuzzing,
    ),
    ToolDefinition(
        tool_id="kali-vuln-assessment",
        label="Assessment Tools",
        description="Check availability of general vulnerability assessment utilities.",
        category="Vulnerability Analysis",
        check_function=_check_vuln_assessment,
    ),

    # ── [3] Web Application Analysis ─────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-web-cms",
        label="CMS Scanners",
        description="Check availability of content management system scanners.",
        category="Web Application Analysis",
        check_function=_check_web_cms,
    ),
    ToolDefinition(
        tool_id="kali-web-crawlers",
        label="Web Crawlers",
        description="Check availability of web crawling and proxy tools.",
        category="Web Application Analysis",
        check_function=_check_web_crawlers,
    ),
    ToolDefinition(
        tool_id="kali-web-fuzzers",
        label="Web Fuzzers",
        description="Check availability of directory and endpoint brute-force tools.",
        category="Web Application Analysis",
        check_function=_check_web_fuzzers,
    ),
    ToolDefinition(
        tool_id="kali-web-vulns",
        label="Web Vulnerabilities",
        description="Check availability of web vulnerability detection tools.",
        category="Web Application Analysis",
        check_function=_check_web_vulns,
    ),

    # ── [4] Database Assessment ───────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-db-sqli",
        label="SQL Injection",
        description="Check availability of SQL injection and database audit tools.",
        category="Database Assessment",
        check_function=_check_db_sqli,
    ),

    # ── [5] Password Attacks ──────────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-pw-online",
        label="Online Attacks",
        description="Check availability of online credential brute-force tools.",
        category="Password Attacks",
        check_function=_check_pw_online,
    ),
    ToolDefinition(
        tool_id="kali-pw-offline",
        label="Offline Attacks",
        description="Check availability of offline hash cracking tools.",
        category="Password Attacks",
        check_function=_check_pw_offline,
    ),
    ToolDefinition(
        tool_id="kali-pw-utils",
        label="Password Utilities",
        description="Check availability of wordlist generation and password utility tools.",
        category="Password Attacks",
        check_function=_check_pw_utils,
    ),

    # ── [6] Wireless Attacks ──────────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-wifi",
        label="WiFi Analysis",
        description="Check availability of wireless network attack tools.",
        category="Wireless Attacks",
        check_function=_check_wifi,
    ),
    ToolDefinition(
        tool_id="kali-bluetooth",
        label="Bluetooth Tools",
        description="Check availability of Bluetooth analysis and attack tools.",
        category="Wireless Attacks",
        check_function=_check_bluetooth,
    ),
    ToolDefinition(
        tool_id="kali-rfid",
        label="RFID / NFC / SDR",
        description="Check availability of RFID, NFC, and software-defined radio tools.",
        category="Wireless Attacks",
        check_function=_check_rfid,
    ),

    # ── [7] Reverse Engineering ───────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-re-disasm",
        label="Disassemblers",
        description="Check availability of binary disassembly and decompilation tools.",
        category="Reverse Engineering",
        check_function=_check_re_disasm,
    ),
    ToolDefinition(
        tool_id="kali-re-debug",
        label="Debuggers",
        description="Check availability of runtime debugging tools.",
        category="Reverse Engineering",
        check_function=_check_re_debug,
    ),

    # ── [8] Exploitation Tools ────────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-exploit-fw",
        label="Exploitation Frameworks",
        description="Check availability of exploitation framework tools.",
        category="Exploitation Tools",
        check_function=_check_exploit_fw,
    ),
    ToolDefinition(
        tool_id="kali-exploit-search",
        label="Exploit Search",
        description="Check availability of exploit database search tools.",
        category="Exploitation Tools",
        check_function=_check_exploit_search,
    ),
    ToolDefinition(
        tool_id="kali-exploit-se",
        label="Social Engineering",
        description="Check availability of social engineering and phishing frameworks.",
        category="Exploitation Tools",
        check_function=_check_exploit_se,
    ),

    # ── [9] Sniffing & Spoofing ───────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-sniff-net",
        label="Network Sniffers",
        description="Check availability of network traffic capture tools.",
        category="Sniffing & Spoofing",
        check_function=_check_sniff_net,
    ),
    ToolDefinition(
        tool_id="kali-sniff-mitm",
        label="Spoofing & MITM",
        description="Check availability of man-in-the-middle and spoofing tools.",
        category="Sniffing & Spoofing",
        check_function=_check_sniff_mitm,
    ),
    ToolDefinition(
        tool_id="kali-sniff-web",
        label="Mail / Web Interception",
        description="Check availability of phishing and web interception tools.",
        category="Sniffing & Spoofing",
        check_function=_check_sniff_web,
    ),

    # ── [14] Network Commands ───────────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-net-iptable",
        label="IP Forwarding",
        description="Enable IPv4 packet forwarding for routing.",
        category="Network Commands",
        command_groups=[
            ("Enable IP Forwarding", ["sudo", "sysctl", "-w", "net.ipv4.ip_forward=1"]),
        ],
    ),
    ToolDefinition(
        tool_id="kali-net-bettercap",
        label="Bettercap Network",
        description="Launch Bettercap for network monitoring and attack simulation.",
        category="Network Commands",
        command_groups=[
            ("Launch Bettercap", ["sudo", "bettercap", "-iface", "eth0"]),
        ],
    ),
    ToolDefinition(
        tool_id="kali-net-probe",
        label="Network Probe",
        description="Enable Bettercap network probe.",
        category="Network Commands",
        command_groups=[
            ("Enable Probe", ["net.probe", "on"]),
            ("Show Network", ["net.show"]),
        ],
    ),
    ToolDefinition(
        tool_id="kali-net-arp-spoof",
        label="ARP Spoofing Setup",
        description="Configure Bettercap for ARP spoofing (Man-in-the-Middle attack).",
        category="Network Commands",
        command_groups=[
            ("Set ARP Targets", ["set", "arp.spoof.targets", "192.168.1.15"]),
            ("Enable Full Duplex", ["set", "arp.spoof.fullduplex", "true"]),
            ("Set DNS Spoof Domains", ["set", "dns.spoof.domains", "google.com, example.com"]),
            ("Set DNS Spoof IP", ["set", "dns.spoof.address", "192.168.1.10"]),
        ],
    ),
    ToolDefinition(
        tool_id="kali-net-spoof-enable",
        label="Spoofing Enable",
        description="Activate ARP and DNS spoofing in Bettercap.",
        category="Network Commands",
        command_groups=[
            ("Enable ARP Spoof", ["arp.spoof", "on"]),
            ("Enable DNS Spoof", ["dns.spoof", "on"]),
        ],
    ),

    # ── [10] Post Exploitation ────────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-post-backdoor",
        label="OS Backdoors",
        description="Check availability of backdoor and persistence tools.",
        category="Post Exploitation",
        check_function=_check_post_backdoor,
    ),
    ToolDefinition(
        tool_id="kali-post-tunnel",
        label="Tunneling",
        description="Check availability of tunneling and traffic forwarding tools.",
        category="Post Exploitation",
        check_function=_check_post_tunnel,
    ),
    ToolDefinition(
        tool_id="kali-post-privesc",
        label="Privilege Escalation",
        description="Check availability of local privilege escalation tools.",
        category="Post Exploitation",
        check_function=_check_post_privesc,
    ),

    # ── [11] Forensics ────────────────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-forensics-suite",
        label="Forensic Suites",
        description="Check availability of full digital forensic analysis platforms.",
        category="Forensics",
        check_function=_check_forensics_suite,
    ),
    ToolDefinition(
        tool_id="kali-forensics-carve",
        label="Imaging & Carving",
        description="Check availability of disk imaging and file carving tools.",
        category="Forensics",
        check_function=_check_forensics_carve,
    ),
    ToolDefinition(
        tool_id="kali-forensics-mem",
        label="Memory Forensics",
        description="Check availability of volatile memory analysis tools.",
        category="Forensics",
        check_function=_check_forensics_mem,
    ),

    # ── [12] Reporting ────────────────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-reporting",
        label="Reporting Tools",
        description="Check availability of case documentation and reporting tools.",
        category="Reporting",
        check_function=_check_reporting,
    ),

    # ── [13] Social Engineering ───────────────────────────────────────────────
    ToolDefinition(
        tool_id="kali-social-eng",
        label="Social Engineering Tools",
        description="Check availability of phishing and social engineering tools.",
        category="Social Engineering",
        check_function=_check_social_eng,
    ),
]
