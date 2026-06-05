"""
Shared constants for the rebuilt TUI application.
"""

from pathlib import Path

APP_NAME = "Hacking Toolbox"
APP_TAGLINE = "Modular workspace with scrollable sections and editable settings"

BASE_DIR = Path(__file__).resolve().parent
SETTINGS_FILE_NAME = "settings.json"
TOOL_DATA_DIR_NAME = "tool-data"

MIN_HEIGHT = 24
MIN_WIDTH = 90
MIN_MENU_WIDTH = 22
MAX_MENU_WIDTH = 38

DEFAULT_REFRESH_INTERVAL_MS = 30
LOG_BUFFER_MAX_LINES = 500
CONTENT_PADDING_X = 2
CONTENT_PADDING_Y = 1

THEME_CHOICES = ("matrix", "amber", "ice")
LAYOUT_CHOICES = ("balanced", "wide")
DENSITY_CHOICES = ("comfortable", "compact")

DEFAULT_SETTINGS = {
    "theme": "matrix",
    "layout": "balanced",
    "density": "comfortable",
    "menu_width": 28,
    "show_hints": True,
    "start_section": "dashboard",
    "refresh_interval_ms": DEFAULT_REFRESH_INTERVAL_MS,
}

TOOLS = {
    "Information Gathering": [
        {"name": "DNSRecon", "desc": "DNS enumeration and zone transfer script.", "cmd": "dnsrecon"},
        {"name": "Dig", "desc": "DNS lookup utility for querying nameservers.", "cmd": "dig"},
        {"name": "Fierce", "desc": "DNS scanner for locating non-contiguous IP space.", "cmd": "fierce"},
        {"name": "Cloudfail", "desc": "Unmask hidden server IP behind Cloudflare.", "cmd": "cloudfail"},
        {"name": "theHarvester", "desc": "OSINT tool for email and domain reconnaissance.", "cmd": "theHarvester"},
        {"name": "Maltego", "desc": "Interactive data mining and link analysis tool.", "cmd": "maltego"},
        {"name": "Spiderfoot", "desc": "Automated OSINT collection and reconnaissance platform.", "cmd": "spiderfoot"},
        {"name": "Recon-ng", "desc": "Full-featured Web Reconnaissance framework.", "cmd": "recon-ng"},
        {"name": "Nmap", "desc": "Network exploration and security auditing tool.", "cmd": "nmap"},
        {"name": "Zenmap", "desc": "Graphical user interface for Nmap scanner.", "cmd": "zenmap"},
        {"name": "Netdiscover", "desc": "Active/passive ARP reconnaissance tool.", "cmd": "netdiscover"},
        {"name": "Dmitry", "desc": "Deepmagic Information Gathering Tool for host intelligence.", "cmd": "dmitry"},
        {"name": "Enum4linux", "desc": "Windows/Samba enumeration tool.", "cmd": "enum4linux"},
        {"name": "Snmpcheck", "desc": "SNMP enumeration utility for gathering device information.", "cmd": "snmpcheck"}
    ],
    "Vulnerability Analysis": [
        {"name": "GVM", "desc": "Greenbone Vulnerability Management suite.", "cmd": "gvm-start"},
        {"name": "Nikto", "desc": "Web server vulnerability scanner.", "cmd": "nikto"},
        {"name": "Legion", "desc": "Network penetration testing and vulnerability framework.", "cmd": "legion"},
        {"name": "Spike", "desc": "Fuzzing framework for discovering application vulnerabilities.", "cmd": "generic_spike"},
        {"name": "Voiphopper", "desc": "Tool to automatically hop voice VLANs.", "cmd": "voiphopper"},
        {"name": "Unix-privesc-check", "desc": "Shell script for finding local privilege escalation.", "cmd": "unix-privesc-check"},
        {"name": "Yersinia", "desc": "Network protocol vulnerability exploitation tool.", "cmd": "yersinia -G"}
    ],
    "Web Application Analysis": [
        {"name": "WPScan", "desc": "Black box WordPress vulnerability scanner.", "cmd": "wpscan"},
        {"name": "JoomScan", "desc": "Joomla vulnerability scanner.", "cmd": "joomscan"},
        {"name": "Droopescan", "desc": "Plugin-based scanner for CMS like Drupal.", "cmd": "droopescan"},
        {"name": "Burp", "desc": "Web application security testing platform.", "cmd": "burpsuite"},
        {"name": "ZAP", "desc": "Zed Attack Proxy for web app vulnerability scanning.", "cmd": "zaproxy"},
        {"name": "Skipfish", "desc": "Active web application security reconnaissance tool.", "cmd": "skipfish"},
        {"name": "Dirb", "desc": "Web content scanner for finding hidden directories.", "cmd": "dirb"},
        {"name": "Ffuf", "desc": "Fast web fuzzer written in Go.", "cmd": "ffuf"},
        {"name": "Gobuster", "desc": "Directory/file and DNS busting tool.", "cmd": "gobuster"},
        {"name": "Wfuzz", "desc": "Web application fuzzer.", "cmd": "wfuzz"},
        {"name": "Nikto", "desc": "Web server vulnerability scanner.", "cmd": "nikto"},
        {"name": "Commix", "desc": "Automated OS command injection and exploitation tool.", "cmd": "commix"}
    ],
    "Database Assessment": [
        {"name": "SQLMap", "desc": "Automatic SQL injection and database takeover tool.", "cmd": "sqlmap"},
        {"name": "JSQL", "desc": "Lightweight SQL injection testing tool.", "cmd": "jsql"},
        {"name": "Oscanner", "desc": "Oracle assessment framework.", "cmd": "oscanner"},
        {"name": "BBQSQL", "desc": "Blind SQL injection framework.", "cmd": "bbqsql"}
    ],
    "Password Attacks": [
        {"name": "Hydra", "desc": "Fast network logon cracker.", "cmd": "hydra"},
        {"name": "Medusa", "desc": "Speedy parallel login brute-forcer.", "cmd": "medusa"},
        {"name": "Ncrack", "desc": "High-speed network authentication cracking tool.", "cmd": "ncrack"},
        {"name": "Patator", "desc": "Multi-purpose brute-forcer with modular design.", "cmd": "patator"},
        {"name": "John", "desc": "John the Ripper password cracker.", "cmd": "john"},
        {"name": "Hashcat", "desc": "Advanced password recovery utility.", "cmd": "hashcat"},
        {"name": "Samdump2", "desc": "Dumps Windows SAM password hashes.", "cmd": "samdump2"},
        {"name": "CeWL", "desc": "Custom word list generator from web pages.", "cmd": "cewl"},
        {"name": "Crunch", "desc": "Wordlist generator with specific character sets.", "cmd": "crunch"},
        {"name": "Mimikatz", "desc": "Extracts plaintext passwords and hashes from memory.", "cmd": "mimikatz"}
    ],
    "Wireless": [
        {"name": "Aircrack-ng", "desc": "Complete suite for assessing WiFi network security.", "cmd": "aircrack-ng"},
        {"name": "Wifite", "desc": "Automated wireless attack tool.", "cmd": "wifite"},
        {"name": "Kismet", "desc": "Wireless network and device detector.", "cmd": "kismet"},
        {"name": "Reaver", "desc": "Brute force attack against WiFi Protected Setup.", "cmd": "reaver"},
        {"name": "BlueMaho", "desc": "Bluetooth security assessment suite.", "cmd": "bluemaho"},
        {"name": "Bluelog", "desc": "Bluetooth scanner and logger.", "cmd": "bluelog"},
        {"name": "Spooftooph", "desc": "Tool for spoofing Bluetooth device information.", "cmd": "spooftooph"},
        {"name": "Proxmark3", "desc": "RFID analysis and exploitation tool.", "cmd": "proxmark3"},
        {"name": "GQRX", "desc": "Software defined radio receiver.", "cmd": "gqrx"},
        {"name": "Chirp", "desc": "Tool for programming amateur radios.", "cmd": "chirp"}
    ],
    "Reverse Engineering": [
        {"name": "Ghidra", "desc": "Software reverse engineering framework by NSA.", "cmd": "ghidra"},
        {"name": "Radare2", "desc": "Portable reverse engineering and analyzing framework.", "cmd": "radare2"},
        {"name": "IDA Free", "desc": "Interactive disassembler and debugger.", "cmd": "ida64"},
        {"name": "Edb-debugger", "desc": "Cross platform AArch32/x86/x86-64 debugger.", "cmd": "edb"},
        {"name": "OllyDbg", "desc": "32-bit assembler level analyzing debugger.", "cmd": "ollydbg"}
    ],
    "Exploitation": [
        {"name": "Metasploit", "desc": "Advanced open-source platform for developing exploits.", "cmd": "msfconsole"},
        {"name": "Armitage", "desc": "Graphical cyber attack management tool for Metasploit.", "cmd": "armitage"},
        {"name": "Searchsploit", "desc": "Command line search tool for Exploit-DB.", "cmd": "searchsploit"},
        {"name": "Roo", "desc": "Exploitation framework and payload generator.", "cmd": "roo"},
        {"name": "SET", "desc": "Social-Engineer Toolkit for advanced human-driven attacks.", "cmd": "setoolkit"},
        {"name": "BeEF", "desc": "The Browser Exploitation Framework project.", "cmd": "beef-xss"}
    ],
    "Sniffing & Spoofing": [
        {"name": "Wireshark", "desc": "Network protocol analyzer and packet sniffer.", "cmd": "wireshark"},
        {"name": "Ettercap", "desc": "Comprehensive suite for man-in-the-middle attacks.", "cmd": "ettercap -G"},
        {"name": "Netsniff-ng", "desc": "High performance Linux network sniffer.", "cmd": "netsniff-ng"},
        {"name": "Bettercap", "desc": "Comprehensive MITM and network attack framework.", "cmd": "bettercap"},
        {"name": "Responder", "desc": "LLMNR, NBT-NS and MDNS poisoner.", "cmd": "responder"},
        {"name": "Mitmproxy", "desc": "Interactive TLS-capable intercepting HTTP proxy.", "cmd": "mitmproxy"},
        {"name": "Evilginx2", "desc": "Man-in-the-middle proxy framework for phishing.", "cmd": "evilginx2"},
        {"name": "King-Phisher", "desc": "Phishing campaign toolkit.", "cmd": "king-phisher"}
    ],
    "Post Exploitation": [
        {"name": "Weevely", "desc": "Weaponized web shell for post exploitation.", "cmd": "weevely"},
        {"name": "Cymothoa", "desc": "Stealth backdooring tool.", "cmd": "cymothoa"},
        {"name": "Nishang", "desc": "PowerShell for penetration testing and offensive security.", "cmd": "nishang"},
        {"name": "Proxychains", "desc": "Forces TCP connections through proxy servers.", "cmd": "proxychains"},
        {"name": "Socat", "desc": "Multipurpose relay for bidirectional data transfer.", "cmd": "socat"},
        {"name": "Chisel", "desc": "Fast TCP/UDP tunnel over HTTP.", "cmd": "chisel"},
        {"name": "BeRoot", "desc": "Privilege escalation project.", "cmd": "beroot"},
        {"name": "LinEnum", "desc": "Scripted local Linux enumeration and privilege escalation.", "cmd": "linenum"}
    ],
    "Forensics": [
        {"name": "Autopsy", "desc": "Digital forensics platform and graphical interface.", "cmd": "autopsy"},
        {"name": "Sleuth Kit", "desc": "Volume and file system analysis tools.", "cmd": "tsk_recover"},
        {"name": "Binwalk", "desc": "Firmware analysis and extraction tool.", "cmd": "binwalk"},
        {"name": "Scalpel", "desc": "Fast file carving database extraction tool.", "cmd": "scalpel"},
        {"name": "Foremost", "desc": "Console program to recover files based on headers.", "cmd": "foremost"},
        {"name": "Volatility", "desc": "Advanced memory forensics framework.", "cmd": "volatility"}
    ],
    "Reporting": [
        {"name": "CherryTree", "desc": "Hierarchical note taking application.", "cmd": "cherrytree"},
        {"name": "Faraday", "desc": "Collaborative penetration test and vulnerability management platform.", "cmd": "faraday-client"},
        {"name": "Maltego CaseFile", "desc": "Visual intelligence application for offline data.", "cmd": "maltego-casefile"}
    ],
    "Social Engineering": [
        {"name": "SET", "desc": "Social-Engineer Toolkit for advanced human-driven attacks.", "cmd": "setoolkit"},
        {"name": "King-Phisher", "desc": "Phishing campaign toolkit.", "cmd": "king-phisher"},
        {"name": "Msfvenom", "desc": "Metasploit payload generator and encoder.", "cmd": "msfvenom"}
    ],
    "System Services": [
        {"name": "SSH", "desc": "Secure Shell daemon service control.", "cmd": "systemctl status ssh"},
        {"name": "Apache", "desc": "HTTP server daemon service control.", "cmd": "systemctl status apache2"},
        {"name": "Nginx", "desc": "High performance web server service control.", "cmd": "systemctl status nginx"},
        {"name": "PostgreSQL", "desc": "Object-relational database service control.", "cmd": "systemctl status postgresql"},
        {"name": "MySQL", "desc": "Relational database management service control.", "cmd": "systemctl status mysql"}
    ]
}
