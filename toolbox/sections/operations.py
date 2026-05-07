"""
Operations and live activity sections.
"""

from __future__ import annotations

import time

from toolbox.content import OPERATION_LIBRARY
from toolbox.keys import KEY_REFRESH, KEY_START
from toolbox.sections.base import Section
from toolbox.services.simulation_service import LogBuffer, SimulationRunner


class OperationsOverviewSection(Section):
    """Landing section for the operations group."""

    section_id = "operations:overview"
    title = OPERATION_LIBRARY["operations-overview"]["title"]
    subtitle = OPERATION_LIBRARY["operations-overview"]["subtitle"]

    def build_lines(self, content_width: int) -> list[str]:
        meta = OPERATION_LIBRARY["operations-overview"]
        lines = [meta["summary"]]
        lines.extend(self.spacing())
        lines.extend(self.section_block("Why this group exists", self.bullets(meta["why_it_exists"])))
        lines.extend(self.spacing())
        lines.extend(self.section_block("Quick actions", self.bullets(meta["quick_actions"])))
        lines.extend(self.spacing())
        for card in meta["cards"]:
            lines.extend(self.card(card["title"], card["body"]))
            lines.extend(self.spacing())
        return lines


class LogSection(Section):
    """Shared base for line-oriented live sections."""

    footer_hint_key = "operations"

    def __init__(self, environment, operation_id: str):
        super().__init__(environment)
        self.operation_id = operation_id
        self.meta = OPERATION_LIBRARY[operation_id]
        self.section_id = f"operations:{operation_id}"
        self.title = self.meta["title"]
        self.subtitle = self.meta["subtitle"]
        self.log_buffer = LogBuffer()
        self.runner = SimulationRunner(self._run_simulation, self.log_buffer)

    def on_enter(self) -> None:
        self.runner.start()

    def on_leave(self) -> None:
        self.runner.stop()

    def handle_command(self, command: str) -> bool:
        if command == KEY_REFRESH:
            self.runner.start()
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        lines = [self.meta["summary"]]
        lines.extend(self.spacing())
        lines.extend(self.section_block("Why this section exists", self.bullets(self.meta["why_it_exists"])))
        lines.extend(self.spacing())
        lines.extend(self.section_block("Quick actions", self.bullets(self.meta["quick_actions"])))
        lines.extend(self.spacing())
        for card in self.meta["cards"]:
            lines.extend(self.card(card["title"], card["body"]))
            lines.extend(self.spacing())
        lines.extend(self.section_block("Live output", self.log_buffer.lines() or ["Waiting for output..."]))
        return lines

    def _run_simulation(self, log_buffer: LogBuffer, stop_event) -> None:
        raise NotImplementedError


class NetworkScanSection(LogSection):
    """Live scan simulation."""

    def __init__(self, environment):
        super().__init__(environment, "scan")

    def _run_simulation(self, log_buffer: LogBuffer, stop_event) -> None:
        profile = self.meta["simulation_profile"]
        log_buffer.append("[*] Building scan plan...")
        for target in profile["targets"]:
            if stop_event.is_set():
                log_buffer.append("[*] Scan stopped.")
                return
            log_buffer.append(f"[+] Target {target}")
            if stop_event.wait(profile["target_delay"]):
                log_buffer.append("[*] Scan stopped.")
                return
            for port in profile["ports"]:
                if stop_event.is_set():
                    log_buffer.append("[*] Scan stopped.")
                    return
                state = "open" if port in profile["open_ports"] else "filtered"
                log_buffer.append(f"    port {port}: {state}")
                if stop_event.wait(profile["port_delay"]):
                    log_buffer.append("[*] Scan stopped.")
                    return
        log_buffer.append("[*] Scan complete.")


class BruteForceSection(LogSection):
    """Live brute-force simulation."""

    def __init__(self, environment):
        super().__init__(environment, "brute")

    def _run_simulation(self, log_buffer: LogBuffer, stop_event) -> None:
        profile = self.meta["simulation_profile"]
        success_pair = tuple(profile["success_pair"])
        log_buffer.append("[!] Starting credential sweep...")
        for username, password in profile["credentials"]:
            if stop_event.is_set():
                log_buffer.append("[*] Attack stopped.")
                return
            log_buffer.append(f"[!] Trying {username}:{password}")
            if stop_event.wait(profile["attempt_delay"]):
                log_buffer.append("[*] Attack stopped.")
                return
            if (username, password) == success_pair:
                log_buffer.append("    [OK] Success!")
                log_buffer.append("[*] Attack complete.")
                return
            log_buffer.append("    denied")
            if stop_event.wait(profile["result_delay"]):
                log_buffer.append("[*] Attack stopped.")
                return
        log_buffer.append("[*] Attack complete.")


class ProgressSection(Section):
    """Animated progress view rendered inside the content surface."""

    section_id = "operations:progress"
    title = OPERATION_LIBRARY["progress"]["title"]
    subtitle = OPERATION_LIBRARY["progress"]["subtitle"]
    footer_hint_key = "operations"

    def __init__(self, environment):
        super().__init__(environment)
        self.progress = 0
        self.running = False
        self._stop = False
        self._last_started = 0.0

    def on_leave(self) -> None:
        self.running = False
        self._stop = True

    def handle_command(self, command: str) -> bool:
        if command == KEY_START:
            self.progress = 0
            self.running = True
            self._stop = False
            self._last_started = time.time()
            return True
        if command == KEY_REFRESH:
            self.progress = 0
            self.running = False
            self._stop = True
            return True
        return False

    def build_lines(self, content_width: int) -> list[str]:
        meta = OPERATION_LIBRARY["progress"]
        self._tick()
        bar_width = max(12, min(52, content_width - 10))
        filled = int((self.progress / 100) * bar_width)
        bar = "#" * filled + "." * (bar_width - filled)
        status = "running" if self.running else "idle"

        lines = [meta["summary"]]
        lines.extend(self.spacing())
        lines.extend(self.section_block("Why this section exists", self.bullets(meta["why_it_exists"])))
        lines.extend(self.spacing())
        lines.extend(self.card("Current status", f"State: {status}"))
        lines.append(f"[{bar}]")
        lines.append(f"{self.progress}%")
        lines.extend(self.spacing())
        lines.extend(self.section_block("Quick actions", self.bullets(meta["quick_actions"])))
        return lines

    def _tick(self) -> None:
        if not self.running or self._stop:
            return
        duration = OPERATION_LIBRARY["progress"]["simulation_profile"]["duration_seconds"]
        elapsed = time.time() - self._last_started
        self.progress = min(100, int((elapsed / duration) * 100))
        if self.progress >= 100:
            self.running = False
