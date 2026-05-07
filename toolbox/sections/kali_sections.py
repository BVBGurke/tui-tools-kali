"""
Kali Linux tool, APT, service, and command-search sections.
"""

from __future__ import annotations

import shlex
import subprocess
from shutil import which

from toolbox.keys import KEY_ACTIVATE, KEY_REFRESH, KEY_SCROLL_DOWN, KEY_SCROLL_UP
from toolbox.sections.base import Section
from toolbox.services.tool_service import ToolService


# ─────────────────────────────────────────────────────────────────────────────
# Generic Kali tool-list section
# ─────────────────────────────────────────────────────────────────────────────

class KaliToolSection(Section):
    """
    Generic section that displays tool availability for a Kali subcategory.
    Press r or ENTER to re-run the check.
    """

    footer_hint_key = "operations"

    def __init__(self, environment, tool_id: str, title: str, subtitle: str,
                 description: str, tools_info: list[tuple[str, str, str]]):
        """
        Parameters
        ----------
        tool_id      : matches the ToolDefinition.tool_id in the catalog
        title        : displayed header
        subtitle     : displayed sub-header
        description  : one-line category description shown at the top
        tools_info   : list of (binary, display_name, usage_hint) tuples
        """
        super().__init__(environment)
        self.tool_id = tool_id
        self.title = title
        self.subtitle = subtitle
        self.description = description
        self.tools_info = tools_info
        self._tool_service = ToolService()
        self._output: list[str] = []

    def on_enter(self) -> None:
        self._refresh()

    def handle_command(self, command: str) -> bool:
        if command in (KEY_REFRESH, KEY_ACTIVATE):
            self._refresh()
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        lines: list[str] = [
            self.description,
            "",
            "Press r or ENTER to re-check install status.",
        ]
        lines.extend(self.spacing())

        if self._output:
            lines.append("Install status:")
            lines.extend(self._output)
            lines.extend(self.spacing())

        if self.tools_info:
            lines.append("Tool reference:")
            for binary, name, hint in self.tools_info:
                installed = "✓" if which(binary) is not None else "✗"
                lines.append(f"  {installed}  {name:<24} {binary:<20} {hint}")
            lines.extend(self.spacing())

        lines.append("Tip: open a terminal and run any tool directly from the command line.")
        return lines

    def _refresh(self) -> None:
        self._output = self._tool_service.execute_tool(self.tool_id)


# ── [1] Information Gathering ─────────────────────────────────────────────────

class KaliInfoDnsSection(KaliToolSection):
    section_id = "kali:info-dns"

    def __init__(self, env):
        super().__init__(
            env, "kali-info-dns",
            "DNS ANALYSIS", "DNS reconnaissance tools",
            "Perform DNS enumeration, zone transfer attempts, and subdomain discovery.",
            [
                ("dnsrecon",  "DNSRecon",  "dnsrecon -d <domain>"),
                ("dig",       "Dig",       "dig <domain> ANY"),
                ("fierce",    "Fierce",    "fierce --domain <domain>"),
                ("cloudfail", "Cloudfail", "cloudfail -u <domain>"),
            ],
        )


class KaliInfoOsintSection(KaliToolSection):
    section_id = "kali:info-osint"

    def __init__(self, env):
        super().__init__(
            env, "kali-info-osint",
            "OSINT", "Open-source intelligence tools",
            "Collect publicly available information about targets from multiple sources.",
            [
                ("theHarvester", "theHarvester", "theHarvester -d <domain> -b all"),
                ("maltego",      "Maltego",      "maltego (GUI)"),
                ("spiderfoot",   "Spiderfoot",   "spiderfoot -s <target>"),
                ("recon-ng",     "Recon-ng",     "recon-ng"),
            ],
        )


class KaliInfoPortsSection(KaliToolSection):
    section_id = "kali:info-ports"

    def __init__(self, env):
        super().__init__(
            env, "kali-info-ports",
            "PORT & ROUTE ANALYSIS", "Port and route scanning tools",
            "Discover open ports, services, and network topology.",
            [
                ("nmap",        "Nmap",        "nmap -sV -p- <target>"),
                ("zenmap",      "Zenmap",      "zenmap (GUI)"),
                ("netdiscover", "Netdiscover", "netdiscover -r <CIDR>"),
                ("dmitry",      "Dmitry",      "dmitry -winsepo out.txt <target>"),
            ],
        )


class KaliInfoSmbSection(KaliToolSection):
    section_id = "kali:info-smb"

    def __init__(self, env):
        super().__init__(
            env, "kali-info-smb",
            "SMB / SNMP", "SMB and SNMP enumeration tools",
            "Enumerate shares, users, and SNMP OIDs on target systems.",
            [
                ("enum4linux", "Enum4linux", "enum4linux -a <target>"),
                ("snmpcheck",  "Snmpcheck",  "snmpcheck -t <target>"),
            ],
        )


# ── [2] Vulnerability Analysis ────────────────────────────────────────────────

class KaliVulnScannersSection(KaliToolSection):
    section_id = "kali:vuln-scanners"

    def __init__(self, env):
        super().__init__(
            env, "kali-vuln-scanners",
            "VULNERABILITY SCANNERS", "Automated vulnerability scanning tools",
            "Identify known CVEs and misconfigurations on target systems.",
            [
                ("gvm-cli", "GVM / OpenVAS", "gvm-cli --gmp-username admin socket --xml ..."),
                ("nikto",   "Nikto",         "nikto -h <target>"),
                ("legion",  "Legion",        "legion (GUI)"),
            ],
        )


class KaliVulnFuzzingSection(KaliToolSection):
    section_id = "kali:vuln-fuzzing"

    def __init__(self, env):
        super().__init__(
            env, "kali-vuln-fuzzing",
            "FUZZING TOOLS", "Protocol and application fuzzing",
            "Send malformed or unexpected input to discover vulnerabilities.",
            [
                ("spike",       "Spike",       "generic_send_tcp <host> <port> <script>"),
                ("voiphopper",  "VoIPHopper",  "voiphopper -i eth0 -E"),
            ],
        )


class KaliVulnAssessmentSection(KaliToolSection):
    section_id = "kali:vuln-assessment"

    def __init__(self, env):
        super().__init__(
            env, "kali-vuln-assessment",
            "ASSESSMENT TOOLS", "General vulnerability assessment utilities",
            "Assess system hardening and network protocol weaknesses.",
            [
                ("unix-privesc-check", "Unix-privesc-check", "unix-privesc-check standard"),
                ("yersinia",           "Yersinia",           "yersinia -G (GUI)"),
            ],
        )


# ── [3] Web Application Analysis ─────────────────────────────────────────────

class KaliWebCmsSection(KaliToolSection):
    section_id = "kali:web-cms"

    def __init__(self, env):
        super().__init__(
            env, "kali-web-cms",
            "CMS SCANNERS", "Content management system scanners",
            "Detect CMS type and enumerate plugins, themes, and vulnerabilities.",
            [
                ("wpscan",     "WPScan",     "wpscan --url <url> --enumerate"),
                ("joomscan",   "JoomScan",   "joomscan -u <url>"),
                ("droopescan", "Droopescan", "droopescan scan drupal -u <url>"),
            ],
        )


class KaliWebCrawlersSection(KaliToolSection):
    section_id = "kali:web-crawlers"

    def __init__(self, env):
        super().__init__(
            env, "kali-web-crawlers",
            "WEB CRAWLERS", "Web proxy, crawler, and spider tools",
            "Intercept HTTP traffic, crawl web apps, and map attack surface.",
            [
                ("burpsuite", "Burp Suite", "burpsuite (GUI)"),
                ("zaproxy",   "OWASP ZAP",  "zaproxy (GUI)"),
                ("skipfish",  "Skipfish",   "skipfish -o out/ http://<target>"),
                ("dirb",      "Dirb",       "dirb http://<target> /usr/share/dirb/wordlists/common.txt"),
            ],
        )


class KaliWebFuzzersSection(KaliToolSection):
    section_id = "kali:web-fuzzers"

    def __init__(self, env):
        super().__init__(
            env, "kali-web-fuzzers",
            "WEB FUZZERS", "Directory and endpoint brute-force tools",
            "Discover hidden files, directories, and endpoints via wordlist attacks.",
            [
                ("ffuf",     "Ffuf",     "ffuf -w wordlist.txt -u http://<target>/FUZZ"),
                ("gobuster", "Gobuster", "gobuster dir -u http://<target> -w wordlist.txt"),
                ("wfuzz",    "Wfuzz",    "wfuzz -c -z file,wordlist.txt http://<target>/FUZZ"),
            ],
        )


class KaliWebVulnsSection(KaliToolSection):
    section_id = "kali:web-vulns"

    def __init__(self, env):
        super().__init__(
            env, "kali-web-vulns",
            "WEB VULNERABILITIES", "Web vulnerability detection tools",
            "Automatically detect web application vulnerabilities such as SQLi, XSS, and RCE.",
            [
                ("nikto",  "Nikto",  "nikto -h <target>"),
                ("commix", "Commix", "commix --url='http://<target>/?cmd=INJECT_HERE'"),
            ],
        )


# ── [4] Database Assessment ───────────────────────────────────────────────────

class KaliDbSqliSection(KaliToolSection):
    section_id = "kali:db-sqli"

    def __init__(self, env):
        super().__init__(
            env, "kali-db-sqli",
            "SQL INJECTION", "SQL injection and database audit tools",
            "Detect and exploit SQL injection vulnerabilities and audit database configurations.",
            [
                ("sqlmap",   "SQLMap",         "sqlmap -u 'http://<target>/?id=1' --dbs"),
                ("jsql",     "JSQL Injection",  "jsql (GUI)"),
                ("oscanner", "Oscanner",        "oscanner -s <host> -P 1521"),
                ("bbqsql",   "BBQSQL",          "bbqsql"),
            ],
        )


# ── [5] Password Attacks ──────────────────────────────────────────────────────

class KaliPwOnlineSection(KaliToolSection):
    section_id = "kali:pw-online"

    def __init__(self, env):
        super().__init__(
            env, "kali-pw-online",
            "ONLINE ATTACKS", "Online credential brute-force tools",
            "Brute-force login interfaces over SSH, HTTP, FTP, and other protocols.",
            [
                ("hydra",   "Hydra",   "hydra -l root -P wordlist.txt ssh://<target>"),
                ("medusa",  "Medusa",  "medusa -h <target> -u root -P wordlist.txt -M ssh"),
                ("ncrack",  "Ncrack",  "ncrack -p 22 --user root -P wordlist.txt <target>"),
                ("patator", "Patator", "patator ssh_login host=<target> user=root password=FILE0 0=wordlist.txt"),
            ],
        )


class KaliPwOfflineSection(KaliToolSection):
    section_id = "kali:pw-offline"

    def __init__(self, env):
        super().__init__(
            env, "kali-pw-offline",
            "OFFLINE ATTACKS", "Hash cracking tools",
            "Crack captured password hashes using dictionary and brute-force attacks.",
            [
                ("john",     "John the Ripper", "john --wordlist=wordlist.txt hashes.txt"),
                ("hashcat",  "Hashcat",         "hashcat -m 0 -a 0 hashes.txt wordlist.txt"),
                ("samdump2", "Samdump2",        "samdump2 SYSTEM SAM"),
            ],
        )


class KaliPwUtilsSection(KaliToolSection):
    section_id = "kali:pw-utils"

    def __init__(self, env):
        super().__init__(
            env, "kali-pw-utils",
            "PASSWORD UTILITIES", "Wordlist generation and password utilities",
            "Generate targeted wordlists and extract credentials from system files.",
            [
                ("cewl",   "CeWL",   "cewl http://<target> -m 5 -w wordlist.txt"),
                ("crunch", "Crunch", "crunch 8 10 abc123 -o wordlist.txt"),
            ],
        )


# ── [6] Wireless Attacks ──────────────────────────────────────────────────────

class KaliWifiSection(KaliToolSection):
    section_id = "kali:wifi"

    def __init__(self, env):
        super().__init__(
            env, "kali-wifi",
            "WIFI ANALYSIS", "Wireless network attack tools",
            "Capture handshakes, crack WPA/WPA2 keys, and perform deauthentication attacks.",
            [
                ("aircrack-ng", "Aircrack-ng", "aircrack-ng -b <bssid> -w wordlist.txt capture.cap"),
                ("wifite",      "Wifite",      "wifite"),
                ("kismet",      "Kismet",      "kismet"),
                ("reaver",      "Reaver",      "reaver -i wlan0mon -b <bssid> -vv"),
            ],
        )


class KaliBluetoothSection(KaliToolSection):
    section_id = "kali:bluetooth"

    def __init__(self, env):
        super().__init__(
            env, "kali-bluetooth",
            "BLUETOOTH TOOLS", "Bluetooth analysis and attack tools",
            "Scan, enumerate, and exploit Bluetooth devices.",
            [
                ("bluemaho",   "BlueMaho",   "bluemaho.py"),
                ("bluelog",    "Bluelog",    "bluelog -i hci0 -o out.txt"),
                ("spooftooph", "Spooftooph", "spooftooph -i hci0 -a <bdaddr>"),
            ],
        )


class KaliRfidSection(KaliToolSection):
    section_id = "kali:rfid"

    def __init__(self, env):
        super().__init__(
            env, "kali-rfid",
            "RFID / NFC / SDR", "RFID, NFC, and software-defined radio tools",
            "Interact with RFID tags, NFC cards, and radio frequencies.",
            [
                ("proxmark3", "Proxmark3", "proxmark3 /dev/tty<port>"),
                ("gqrx",      "GQRX",      "gqrx (GUI SDR receiver)"),
                ("chirp",     "Chirp",     "chirp (GUI radio programmer)"),
            ],
        )


# ── [7] Reverse Engineering ───────────────────────────────────────────────────

class KaliReDisasmSection(KaliToolSection):
    section_id = "kali:re-disasm"

    def __init__(self, env):
        super().__init__(
            env, "kali-re-disasm",
            "DISASSEMBLERS", "Binary disassembly and decompilation tools",
            "Analyze and decompile compiled binaries and firmware.",
            [
                ("ghidra", "Ghidra",  "ghidraRun (GUI)"),
                ("r2",     "Radare2", "r2 <binary>"),
                ("ida",    "IDA Free","idat64 <binary>"),
            ],
        )


class KaliReDebugSection(KaliToolSection):
    section_id = "kali:re-debug"

    def __init__(self, env):
        super().__init__(
            env, "kali-re-debug",
            "DEBUGGERS", "Runtime debugging tools",
            "Attach to processes and step through execution at the assembly level.",
            [
                ("edb",     "Edb-debugger", "edb --run <binary>"),
                ("ollydbg", "OllyDbg",      "wine ollydbg.exe (via Wine)"),
            ],
        )


# ── [8] Exploitation Tools ────────────────────────────────────────────────────

class KaliExploitFwSection(KaliToolSection):
    section_id = "kali:exploit-fw"

    def __init__(self, env):
        super().__init__(
            env, "kali-exploit-fw",
            "EXPLOITATION FRAMEWORKS", "Full exploitation frameworks",
            "Use structured exploit modules to compromise target systems.",
            [
                ("msfconsole", "Metasploit Framework", "msfconsole"),
                ("armitage",   "Armitage",             "armitage (GUI for Metasploit)"),
            ],
        )


class KaliExploitSearchSection(KaliToolSection):
    section_id = "kali:exploit-search"

    def __init__(self, env):
        super().__init__(
            env, "kali-exploit-search",
            "EXPLOIT SEARCH", "Exploit database search tools",
            "Search local and remote exploit databases for known vulnerabilities.",
            [
                ("searchsploit", "Searchsploit", "searchsploit <keyword>"),
            ],
        )


class KaliExploitSeSection(KaliToolSection):
    section_id = "kali:exploit-se"

    def __init__(self, env):
        super().__init__(
            env, "kali-exploit-se",
            "SOCIAL ENGINEERING", "Social engineering and phishing frameworks",
            "Craft phishing campaigns and client-side attack vectors.",
            [
                ("setoolkit", "Social-Engineer Toolkit", "setoolkit"),
                ("beef-xss",  "BeEF",                    "beef-xss"),
            ],
        )


# ── [9] Sniffing & Spoofing ───────────────────────────────────────────────────

class KaliSniffNetSection(KaliToolSection):
    section_id = "kali:sniff-net"

    def __init__(self, env):
        super().__init__(
            env, "kali-sniff-net",
            "NETWORK SNIFFERS", "Network traffic capture tools",
            "Capture and analyze network packets in real time.",
            [
                ("wireshark",   "Wireshark",   "wireshark (GUI)"),
                ("ettercap",    "Ettercap",    "ettercap -G (GUI)"),
                ("netsniff-ng", "Netsniff-ng", "netsniff-ng --in eth0 --out dump.pcap"),
            ],
        )


class KaliSniffMitmSection(KaliToolSection):
    section_id = "kali:sniff-mitm"

    def __init__(self, env):
        super().__init__(
            env, "kali-sniff-mitm",
            "SPOOFING & MITM", "Man-in-the-middle and spoofing tools",
            "Intercept, modify, and inject network traffic between hosts.",
            [
                ("bettercap",  "Bettercap",  "bettercap"),
                ("responder",  "Responder",  "responder -I eth0 -rdw"),
                ("mitmproxy",  "Mitmproxy",  "mitmproxy --mode transparent"),
            ],
        )


class KaliSniffWebSection(KaliToolSection):
    section_id = "kali:sniff-web"

    def __init__(self, env):
        super().__init__(
            env, "kali-sniff-web",
            "MAIL / WEB INTERCEPTION", "Phishing and web interception tools",
            "Proxy web sessions and capture credentials via phishing pages.",
            [
                ("evilginx2",    "Evilginx2",    "evilginx2"),
                ("king-phisher", "King-Phisher",  "king-phisher"),
            ],
        )


# ── [10] Post Exploitation ────────────────────────────────────────────────────

class KaliPostBackdoorSection(KaliToolSection):
    section_id = "kali:post-backdoor"

    def __init__(self, env):
        super().__init__(
            env, "kali-post-backdoor",
            "OS BACKDOORS", "Backdoor and persistence tools",
            "Maintain access to compromised systems through hidden channels.",
            [
                ("weevely",  "Weevely",  "weevely generate <password> agent.php"),
                ("cymothoa", "Cymothoa", "cymothoa -p <pid> -s <shellcode_id>"),
            ],
        )


class KaliPostTunnelSection(KaliToolSection):
    section_id = "kali:post-tunnel"

    def __init__(self, env):
        super().__init__(
            env, "kali-post-tunnel",
            "TUNNELING", "Traffic forwarding and tunneling tools",
            "Redirect traffic through compromised hosts and bypass network controls.",
            [
                ("proxychains", "Proxychains", "proxychains nmap -sT <target>"),
                ("socat",       "Socat",       "socat TCP-LISTEN:4444,fork TCP:<pivot>:4444"),
                ("chisel",      "Chisel",      "chisel server -p 8080 --reverse"),
            ],
        )


class KaliPostPrivescSection(KaliToolSection):
    section_id = "kali:post-privesc"

    def __init__(self, env):
        super().__init__(
            env, "kali-post-privesc",
            "PRIVILEGE ESCALATION", "Local privilege escalation tools",
            "Identify and exploit misconfigurations to escalate system privileges.",
            [
                ("beroot",   "BeRoot",   "python beroot.py"),
                ("linenum",  "LinEnum",  "bash LinEnum.sh"),
            ],
        )


# ── [11] Forensics ────────────────────────────────────────────────────────────

class KaliForensicsSuiteSection(KaliToolSection):
    section_id = "kali:forensics-suite"

    def __init__(self, env):
        super().__init__(
            env, "kali-forensics-suite",
            "FORENSIC SUITES", "Full digital forensic analysis platforms",
            "Investigate disk images, recover deleted files, and build timelines.",
            [
                ("autopsy", "Autopsy",    "autopsy (GUI)"),
                ("blkls",   "Sleuth Kit", "blkls <image> | xxd | head"),
            ],
        )


class KaliForensicsCarveSection(KaliToolSection):
    section_id = "kali:forensics-carve"

    def __init__(self, env):
        super().__init__(
            env, "kali-forensics-carve",
            "IMAGING & CARVING", "Disk imaging and file carving tools",
            "Extract embedded files from firmware, disk images, and raw data streams.",
            [
                ("binwalk",  "Binwalk",  "binwalk -e <file>"),
                ("scalpel",  "Scalpel",  "scalpel -o out/ <image>"),
                ("foremost", "Foremost", "foremost -i <image> -o out/"),
            ],
        )


class KaliForensicsMemSection(KaliToolSection):
    section_id = "kali:forensics-mem"

    def __init__(self, env):
        super().__init__(
            env, "kali-forensics-mem",
            "MEMORY FORENSICS", "Volatile memory analysis tools",
            "Analyze RAM dumps to extract processes, network connections, and artifacts.",
            [
                ("vol",    "Volatility 3", "vol -f mem.dmp windows.pslist"),
                ("vol.py", "Volatility 2", "vol.py -f mem.dmp --profile=Win7SP1x64 pslist"),
            ],
        )


# ── [12] Reporting ────────────────────────────────────────────────────────────

class KaliReportingSection(KaliToolSection):
    section_id = "kali:reporting"

    def __init__(self, env):
        super().__init__(
            env, "kali-reporting",
            "REPORTING TOOLS", "Case documentation and reporting tools",
            "Document findings, manage cases, and generate professional reports.",
            [
                ("cherrytree", "CherryTree",       "cherrytree (GUI)"),
                ("faraday",    "Faraday",           "faraday-server (web UI)"),
                ("maltego",    "Maltego CaseFile",  "maltego (GUI)"),
            ],
        )


# ── [13] Social Engineering ───────────────────────────────────────────────────

class KaliSocialEngSection(KaliToolSection):
    section_id = "kali:social-eng"

    def __init__(self, env):
        super().__init__(
            env, "kali-social-eng",
            "SOCIAL ENGINEERING", "Phishing and social engineering tools",
            "Create phishing campaigns, clone websites, and deliver client-side payloads.",
            [
                ("setoolkit",    "SET",           "setoolkit"),
                ("king-phisher", "King-Phisher",  "king-phisher"),
                ("msfvenom",     "Msfvenom",      "msfvenom -p linux/x64/shell_reverse_tcp LHOST=<ip> LPORT=4444 -f elf -o shell"),
            ],
        )


# ─────────────────────────────────────────────────────────────────────────────
# APT Package Manager sections
# ─────────────────────────────────────────────────────────────────────────────

class AptUpdateSection(Section):
    """
    Runs `sudo apt update` and displays the output.
    Press r or ENTER to re-run.
    """

    section_id = "kali:apt-update"
    title = "APT UPDATE"
    subtitle = "Refresh Kali package lists from all configured repositories"
    footer_hint_key = "operations"

    def __init__(self, environment):
        super().__init__(environment)
        self._output: list[str] = []
        self._ran = False

    def on_enter(self) -> None:
        if not self._ran:
            self._run()

    def handle_command(self, command: str) -> bool:
        if command in (KEY_REFRESH, KEY_ACTIVATE):
            self._run()
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        lines = [
            "Runs: sudo apt update",
            "Press r or ENTER to execute / re-run.",
        ]
        lines.extend(self.spacing())
        if self._output:
            lines.extend(self._output)
        else:
            lines.append("(No output yet — press r to run.)")
        return lines

    def _run(self) -> None:
        self._ran = True
        self._output = _run_privileged(["sudo", "apt", "update"])


class AptInstallSection(Section):
    """
    Package install helper.
    Press i (or ENTER) to be prompted for a package name.
    Because curses does not support inline text input, the package name is
    read from a pre-populated state variable that the user can cycle through
    with UP/DOWN keys from a small built-in list, or just observe the command
    to run manually.
    """

    section_id = "kali:apt-install"
    title = "APT INSTALL"
    subtitle = "Install a Kali Linux package via apt"
    footer_hint_key = "operations"

    # Quick-access common Kali tool packages
    COMMON_PACKAGES = [
        "nmap", "hydra", "sqlmap", "nikto", "gobuster", "ffuf",
        "wfuzz", "john", "hashcat", "aircrack-ng", "wifite",
        "metasploit-framework", "burpsuite", "wireshark",
        "binwalk", "volatility3", "cherrytree", "enum4linux",
        "dnsrecon", "fierce", "theharvester", "recon-ng",
    ]

    def __init__(self, environment):
        super().__init__(environment)
        self._pkg_index = 0
        self._output: list[str] = []

    def handle_command(self, command: str) -> bool:
        if command == KEY_SCROLL_UP:
            self._pkg_index = (self._pkg_index - 1) % len(self.COMMON_PACKAGES)
            self._output = []
            return True
        if command == KEY_SCROLL_DOWN:
            self._pkg_index = (self._pkg_index + 1) % len(self.COMMON_PACKAGES)
            self._output = []
            return True
        if command in (KEY_ACTIVATE, KEY_REFRESH):
            self._install_selected()
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        pkg = self.COMMON_PACKAGES[self._pkg_index]
        lines = [
            "Use UP/DOWN to select a package, then press ENTER to install it.",
            "You can also run the command directly in a terminal.",
            "",
            f"  Command: sudo apt install -y {pkg}",
            "",
            "Quick-access package list:",
        ]
        for idx, name in enumerate(self.COMMON_PACKAGES):
            prefix = ">" if idx == self._pkg_index else " "
            lines.append(f"  {prefix} {name}")
        lines.extend(self.spacing())
        if self._output:
            lines.append("Last install output:")
            lines.extend(self._output)
        return lines

    def _install_selected(self) -> None:
        pkg = self.COMMON_PACKAGES[self._pkg_index]
        self._output = _run_privileged(["sudo", "apt", "install", "-y", pkg])


class AptPkgSearchSection(Section):
    """
    Search the apt package index by keyword.
    UP/DOWN cycle through preset keywords; ENTER runs the search.
    """

    section_id = "kali:apt-pkg-search"
    title = "APT SEARCH"
    subtitle = "Search the apt package index for a keyword"
    footer_hint_key = "operations"

    COMMON_TERMS = [
        "nmap", "hydra", "sqlmap", "metasploit", "nikto",
        "john", "hashcat", "wireshark", "aircrack", "gobuster",
        "ffuf", "wfuzz", "burp", "volatility", "binwalk",
        "forensics", "scanner", "exploit", "fuzzer", "proxy",
    ]

    def __init__(self, environment):
        super().__init__(environment)
        self._term_index = 0
        self._output: list[str] = []

    def handle_command(self, command: str) -> bool:
        if command == KEY_SCROLL_UP:
            self._term_index = (self._term_index - 1) % len(self.COMMON_TERMS)
            self._output = []
            return True
        if command == KEY_SCROLL_DOWN:
            self._term_index = (self._term_index + 1) % len(self.COMMON_TERMS)
            self._output = []
            return True
        if command in (KEY_ACTIVATE, KEY_REFRESH):
            self._search()
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        term = self.COMMON_TERMS[self._term_index]
        lines = [
            "Use UP/DOWN to select a search term, then press ENTER to search.",
            "",
            f"  Command: apt-cache search {term}",
            "",
            "Quick-access search terms:",
        ]
        for idx, t in enumerate(self.COMMON_TERMS):
            prefix = ">" if idx == self._term_index else " "
            lines.append(f"  {prefix} {t}")
        lines.extend(self.spacing())
        if self._output:
            lines.append(f"Results for '{term}':")
            lines.extend(self._output)
        return lines

    def _search(self) -> None:
        term = self.COMMON_TERMS[self._term_index]
        try:
            result = subprocess.run(
                ["apt-cache", "search", term],
                capture_output=True,
                text=True,
                timeout=15,
            )
            output = result.stdout.strip() or result.stderr.strip() or "(no results)"
            self._output = output.splitlines()[:80]  # cap output length
        except (subprocess.TimeoutExpired, OSError) as exc:
            self._output = [f"Error: {exc}"]


# ─────────────────────────────────────────────────────────────────────────────
# System service management
# ─────────────────────────────────────────────────────────────────────────────

class ServiceControlSection(Section):
    """Generic systemd service control panel."""

    footer_hint_key = "operations"

    SERVICES: list[tuple[str, str]] = []  # (unit_name, display_label)

    def __init__(self, environment):
        super().__init__(environment)
        self._selected = 0
        self._output: list[str] = []

    def on_enter(self) -> None:
        self._check_status()

    def handle_command(self, command: str) -> bool:
        if command == KEY_SCROLL_UP:
            self._selected = (self._selected - 1) % max(1, len(self.SERVICES) * 3)
            return True
        if command == KEY_SCROLL_DOWN:
            self._selected = (self._selected + 1) % max(1, len(self.SERVICES) * 3)
            return True
        if command in (KEY_ACTIVATE, KEY_REFRESH):
            self._execute_selected()
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        lines = [
            "Select an action with UP/DOWN, then press ENTER to execute.",
            "Actions require sudo privileges.",
            "",
        ]
        actions = self._build_action_list()
        for idx, (label, _) in enumerate(actions):
            prefix = ">" if idx == self._selected else " "
            lines.append(f"  {prefix} {label}")
        lines.extend(self.spacing())
        if self._output:
            lines.append("Output:")
            lines.extend(self._output)
        return lines

    def _build_action_list(self) -> list[tuple[str, list[str]]]:
        """Return (display_label, command) pairs for all actions."""
        actions = []
        for unit, label in self.SERVICES:
            actions.append((f"Start   {label}", ["sudo", "systemctl", "start",   unit]))
            actions.append((f"Stop    {label}", ["sudo", "systemctl", "stop",    unit]))
            actions.append((f"Status  {label}", ["sudo", "systemctl", "status",  "--no-pager", unit]))
        return actions

    def _check_status(self) -> None:
        lines: list[str] = []
        for unit, label in self.SERVICES:
            result = subprocess.run(
                ["systemctl", "is-active", unit],
                capture_output=True, text=True,
            )
            state = result.stdout.strip() or "unknown"
            lines.append(f"  {label:<24} {state}")
        self._output = lines

    def _execute_selected(self) -> None:
        actions = self._build_action_list()
        if not actions:
            return
        idx = self._selected % len(actions)
        _, cmd = actions[idx]
        self._output = _run_privileged(cmd)


class KaliSvcSshSection(ServiceControlSection):
    section_id = "kali:svc-ssh"
    title = "SSH SERVER"
    subtitle = "Manage the OpenSSH server service"
    SERVICES = [("ssh", "SSH (openssh-server)")]


class KaliSvcWebSection(ServiceControlSection):
    section_id = "kali:svc-web"
    title = "WEB SERVER"
    subtitle = "Manage Apache and Nginx web servers"
    SERVICES = [
        ("apache2", "Apache2"),
        ("nginx",   "Nginx"),
    ]


class KaliSvcDbSection(ServiceControlSection):
    section_id = "kali:svc-db"
    title = "DATABASE SERVICES"
    subtitle = "Manage PostgreSQL and MySQL/MariaDB"
    SERVICES = [
        ("postgresql", "PostgreSQL"),
        ("mysql",      "MySQL / MariaDB"),
    ]


# ─────────────────────────────────────────────────────────────────────────────
# Command search
# ─────────────────────────────────────────────────────────────────────────────

# Complete flat list of every known binary across all categories
_ALL_TOOLS: list[tuple[str, str, str]] = [
    # binary, name, category
    ("dnsrecon",             "DNSRecon",                 "Information Gathering / DNS"),
    ("dig",                  "Dig",                      "Information Gathering / DNS"),
    ("fierce",               "Fierce",                   "Information Gathering / DNS"),
    ("cloudfail",            "Cloudfail",                "Information Gathering / DNS"),
    ("theHarvester",         "theHarvester",             "Information Gathering / OSINT"),
    ("maltego",              "Maltego",                  "Information Gathering / OSINT"),
    ("spiderfoot",           "Spiderfoot",               "Information Gathering / OSINT"),
    ("recon-ng",             "Recon-ng",                 "Information Gathering / OSINT"),
    ("nmap",                 "Nmap",                     "Information Gathering / Ports"),
    ("zenmap",               "Zenmap",                   "Information Gathering / Ports"),
    ("netdiscover",          "Netdiscover",              "Information Gathering / Ports"),
    ("dmitry",               "Dmitry",                   "Information Gathering / Ports"),
    ("enum4linux",           "Enum4linux",               "Information Gathering / SMB"),
    ("snmpcheck",            "Snmpcheck",                "Information Gathering / SMB"),
    ("gvm-cli",              "GVM / OpenVAS",            "Vulnerability Analysis"),
    ("nikto",                "Nikto",                    "Vulnerability Analysis / Web"),
    ("legion",               "Legion",                   "Vulnerability Analysis"),
    ("spike",                "Spike",                    "Vulnerability Analysis / Fuzzing"),
    ("voiphopper",           "VoIPHopper",               "Vulnerability Analysis / Fuzzing"),
    ("unix-privesc-check",   "Unix-privesc-check",       "Vulnerability Analysis"),
    ("yersinia",             "Yersinia",                 "Vulnerability Analysis"),
    ("wpscan",               "WPScan",                   "Web Application / CMS"),
    ("joomscan",             "JoomScan",                 "Web Application / CMS"),
    ("droopescan",           "Droopescan",               "Web Application / CMS"),
    ("burpsuite",            "Burp Suite",               "Web Application / Proxy"),
    ("zaproxy",              "OWASP ZAP",                "Web Application / Proxy"),
    ("skipfish",             "Skipfish",                 "Web Application / Crawler"),
    ("dirb",                 "Dirb",                     "Web Application / Crawler"),
    ("ffuf",                 "Ffuf",                     "Web Application / Fuzzer"),
    ("gobuster",             "Gobuster",                 "Web Application / Fuzzer"),
    ("wfuzz",                "Wfuzz",                    "Web Application / Fuzzer"),
    ("commix",               "Commix",                   "Web Application / Vulns"),
    ("sqlmap",               "SQLMap",                   "Database Assessment"),
    ("jsql",                 "JSQL Injection",           "Database Assessment"),
    ("oscanner",             "Oscanner",                 "Database Assessment"),
    ("bbqsql",               "BBQSQL",                   "Database Assessment"),
    ("hydra",                "Hydra",                    "Password Attacks / Online"),
    ("medusa",               "Medusa",                   "Password Attacks / Online"),
    ("ncrack",               "Ncrack",                   "Password Attacks / Online"),
    ("patator",              "Patator",                  "Password Attacks / Online"),
    ("john",                 "John the Ripper",          "Password Attacks / Offline"),
    ("hashcat",              "Hashcat",                  "Password Attacks / Offline"),
    ("samdump2",             "Samdump2",                 "Password Attacks / Offline"),
    ("cewl",                 "CeWL",                     "Password Attacks / Utils"),
    ("crunch",               "Crunch",                   "Password Attacks / Utils"),
    ("aircrack-ng",          "Aircrack-ng",              "Wireless / WiFi"),
    ("wifite",               "Wifite",                   "Wireless / WiFi"),
    ("kismet",               "Kismet",                   "Wireless / WiFi"),
    ("reaver",               "Reaver",                   "Wireless / WiFi"),
    ("bluemaho",             "BlueMaho",                 "Wireless / Bluetooth"),
    ("bluelog",              "Bluelog",                  "Wireless / Bluetooth"),
    ("spooftooph",           "Spooftooph",               "Wireless / Bluetooth"),
    ("proxmark3",            "Proxmark3",                "Wireless / RFID"),
    ("gqrx",                 "GQRX",                     "Wireless / SDR"),
    ("chirp",                "Chirp",                    "Wireless / Radio"),
    ("ghidra",               "Ghidra",                   "Reverse Engineering / Disasm"),
    ("r2",                   "Radare2",                  "Reverse Engineering / Disasm"),
    ("ida",                  "IDA Free",                 "Reverse Engineering / Disasm"),
    ("edb",                  "Edb-debugger",             "Reverse Engineering / Debug"),
    ("ollydbg",              "OllyDbg",                  "Reverse Engineering / Debug"),
    ("msfconsole",           "Metasploit Framework",     "Exploitation / Framework"),
    ("armitage",             "Armitage",                 "Exploitation / Framework"),
    ("searchsploit",         "Searchsploit",             "Exploitation / Search"),
    ("setoolkit",            "Social-Engineer Toolkit",  "Exploitation / Social Eng."),
    ("beef-xss",             "BeEF",                     "Exploitation / Social Eng."),
    ("wireshark",            "Wireshark",                "Sniffing & Spoofing"),
    ("ettercap",             "Ettercap",                 "Sniffing & Spoofing"),
    ("netsniff-ng",          "Netsniff-ng",              "Sniffing & Spoofing"),
    ("bettercap",            "Bettercap",                "Sniffing & Spoofing / MITM"),
    ("responder",            "Responder",                "Sniffing & Spoofing / MITM"),
    ("mitmproxy",            "Mitmproxy",                "Sniffing & Spoofing / MITM"),
    ("evilginx2",            "Evilginx2",                "Sniffing & Spoofing / Web"),
    ("king-phisher",         "King-Phisher",             "Sniffing & Spoofing / Web"),
    ("weevely",              "Weevely",                  "Post Exploitation / Backdoor"),
    ("cymothoa",             "Cymothoa",                 "Post Exploitation / Backdoor"),
    ("proxychains",          "Proxychains",              "Post Exploitation / Tunnel"),
    ("socat",                "Socat",                    "Post Exploitation / Tunnel"),
    ("chisel",               "Chisel",                   "Post Exploitation / Tunnel"),
    ("beroot",               "BeRoot",                   "Post Exploitation / PrivEsc"),
    ("linenum",              "LinEnum",                  "Post Exploitation / PrivEsc"),
    ("autopsy",              "Autopsy",                  "Forensics / Suite"),
    ("blkls",                "Sleuth Kit",               "Forensics / Suite"),
    ("binwalk",              "Binwalk",                  "Forensics / Carving"),
    ("scalpel",              "Scalpel",                  "Forensics / Carving"),
    ("foremost",             "Foremost",                 "Forensics / Carving"),
    ("vol",                  "Volatility 3",             "Forensics / Memory"),
    ("vol.py",               "Volatility 2",             "Forensics / Memory"),
    ("cherrytree",           "CherryTree",               "Reporting"),
    ("faraday",              "Faraday",                  "Reporting"),
    ("msfvenom",             "Msfvenom",                 "Social Engineering"),
]


class CommandSearchSection(Section):
    """
    Full-text search across all known Kali tool names, binaries, and categories.
    UP/DOWN cycles through preset terms; ENTER runs the search.
    """

    section_id = "kali:cmd-search"
    title = "COMMAND SEARCH"
    subtitle = "Search all known Kali tools by name, binary, or category"
    footer_hint_key = "operations"

    PRESET_TERMS = [
        "nmap", "hydra", "sql", "web", "fuzzer", "password",
        "wifi", "bluetooth", "exploit", "forensic", "post",
        "sniff", "proxy", "reverse", "dns", "osint",
    ]

    def __init__(self, environment):
        super().__init__(environment)
        self._term_index = 0
        self._results: list[str] = []

    def on_enter(self) -> None:
        self._search()

    def handle_command(self, command: str) -> bool:
        if command == KEY_SCROLL_UP:
            self._term_index = (self._term_index - 1) % len(self.PRESET_TERMS)
            self._search()
            return True
        if command == KEY_SCROLL_DOWN:
            self._term_index = (self._term_index + 1) % len(self.PRESET_TERMS)
            self._search()
            return True
        if command in (KEY_ACTIVATE, KEY_REFRESH):
            self._search()
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        term = self.PRESET_TERMS[self._term_index]
        lines = [
            "Use UP/DOWN to cycle search terms. Press ENTER to refresh results.",
            f"Active search term: '{term}'",
            "",
            "Preset terms:",
        ]
        for idx, t in enumerate(self.PRESET_TERMS):
            prefix = ">" if idx == self._term_index else " "
            lines.append(f"  {prefix} {t}")
        lines.extend(self.spacing())

        if self._results:
            lines.append(f"Results ({len(self._results)} match(es)):")
            lines.append(f"  {'Binary':<22} {'Name':<28} {'Category'}")
            lines.append(f"  {'-'*22} {'-'*28} {'-'*30}")
            lines.extend(self._results)
        else:
            lines.append("(No matches found.)")

        return lines

    def _search(self) -> None:
        term = self.PRESET_TERMS[self._term_index].lower()
        matches: list[str] = []
        for binary, name, category in _ALL_TOOLS:
            if term in binary.lower() or term in name.lower() or term in category.lower():
                installed = "✓" if which(binary) is not None else "✗"
                matches.append(f"  {installed} {binary:<22} {name:<28} {category}")
        self._results = matches


# ─────────────────────────────────────────────────────────────────────────────
# Shared subprocess helper
# ─────────────────────────────────────────────────────────────────────────────

def _run_privileged(command: list[str], timeout: float = 60.0) -> list[str]:
    """
    Run a command that may require sudo.
    Returns output lines or a descriptive error.
    """
    display = " ".join(shlex.quote(a) for a in command)
    if which(command[0]) is None:
        return [f"Command not found: {command[0]}", f"Full command: {display}"]
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            timeout=timeout,
        )
        combined = result.stdout + result.stderr
        output = combined.strip() or "(no output)"
        return output.splitlines()
    except subprocess.TimeoutExpired:
        return [f"Command timed out after {int(timeout)}s.", f"Command: {display}"]
    except OSError as exc:
        return [f"Error: {exc}", f"Command: {display}"]
