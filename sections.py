"""
Section controllers for the modular, scrollable TUI.
"""

from __future__ import annotations

import curses
import json
import threading
import time
from dataclasses import asdict, dataclass, replace
from typing import Callable

from constants import APP_NAME, DENSITY_CHOICES, LAYOUT_CHOICES, THEME_CHOICES
from logger import ThreadSafeLogger
from settings import AppSettings, SettingsManager
from storage import get_category_snapshot, get_storage_root, get_workspace_snapshot


def _gap_lines(settings: AppSettings, count: int = 1) -> list[str]:
    """Return spacing lines based on the configured density."""
    if settings.density == "compact":
        return []
    return [""] * count


class Section:
    """Base contract for every content section."""

    section_id = "section"
    title = "SECTION"
    subtitle = ""

    def on_enter(self) -> None:
        """Called when the section becomes active."""

    def on_leave(self) -> None:
        """Called when the section is left."""

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        """Return the full scrollable body for the section."""
        return []

    def handle_input(self, key: int) -> bool:
        """Return True when the section consumes the key press."""
        return False

    def get_help_text(self) -> str:
        """Footer text while this section is active."""
        return "UP/DOWN: Scroll | TAB: Menu | q: Exit"


class DashboardSection(Section):
    """Landing page with workspace and settings summary."""

    section_id = "dashboard"
    title = "DASHBOARD"
    subtitle = "Overview of the workspace, active preferences, and quick actions"

    def __init__(self, get_settings: Callable[[], AppSettings], settings_manager: SettingsManager):
        self.get_settings = get_settings
        self.settings_manager = settings_manager

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        snapshot = get_workspace_snapshot()
        lines = [
            f"Welcome to {APP_NAME}.",
            "The interface is content-first: no execution panel, no rigid boxes, and every section scrolls naturally.",
        ]
        lines.extend(_gap_lines(settings))
        lines.extend(
            [
                "Quick actions",
                "  - Open Workspace to browse managed folders.",
                "  - Open Operations to run live simulations inside the main scroll area.",
                "  - Open Preferences -> UI Settings to edit the settings file from inside the app.",
            ]
        )
        lines.extend(_gap_lines(settings))
        lines.append(f"Settings file: {self.settings_manager.path}")
        lines.append(
            "Active preferences: "
            f"theme={settings.theme}, layout={settings.layout}, density={settings.density}, "
            f"menu_width={settings.menu_width}, refresh={settings.refresh_interval_ms}ms"
        )
        lines.extend(_gap_lines(settings))
        lines.append("Workspace summary")
        for item in snapshot:
            status = f"{item['file_count']} file(s)" if item["file_count"] else "ready and empty"
            lines.append(f"  - {item['category']}/ -> {status}")
        return lines


class WorkspaceOverviewSection(Section):
    """Overview page for the managed workspace tree."""

    section_id = "workspace:overview"
    title = "WORKSPACE OVERVIEW"
    subtitle = "Managed folders that stay visible even before files are added"

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        snapshot = get_workspace_snapshot()
        lines = [
            f"Root path: {get_storage_root()}",
            "Every category below is created automatically so the tool remains ready before content exists.",
        ]
        lines.extend(_gap_lines(settings))

        for item in snapshot:
            status = f"{item['file_count']} file(s)" if item["file_count"] else "ready (empty)"
            lines.append(f"{item['category']}/ - {status}")
            lines.append(f"  subfolders: {', '.join(item['subfolders'])}")
            lines.extend(_gap_lines(settings))
        return lines


class WorkspaceCategorySection(Section):
    """Detailed view for one workspace category."""

    def __init__(self, category: str):
        self.category = category
        self.section_id = f"workspace:{category}"
        self.title = f"WORKSPACE / {category.upper()}"
        self.subtitle = "Folder details, subfolder counts, and sample files"

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        snapshot = get_category_snapshot(self.category)
        lines = [
            f"Category path: {snapshot['path']}",
            f"Total files: {snapshot['file_count']}",
        ]
        lines.extend(_gap_lines(settings))
        lines.append("Subfolders")
        for subfolder in snapshot["subfolders"]:
            status = f"{subfolder['file_count']} file(s)" if subfolder["file_count"] else "empty"
            lines.append(f"  - {subfolder['name']}/ -> {status}")
            if subfolder["files"]:
                for file_name in subfolder["files"]:
                    lines.append(f"      {file_name}")
            else:
                lines.append("      drop files here when you are ready")
        lines.extend(_gap_lines(settings))
        lines.append("Recent files")
        if snapshot["files"]:
            for file_name in snapshot["files"]:
                lines.append(f"  - {file_name}")
        else:
            lines.append("  No files yet. The structure is ready and waiting.")
        return lines


class LiveLogSection(Section):
    """Shared behavior for sections with background log generation."""

    def __init__(self):
        self.logger = ThreadSafeLogger()
        self._thread = None
        self._stop_event = threading.Event()

    def on_enter(self) -> None:
        self.restart()

    def on_leave(self) -> None:
        self._stop_worker()

    def restart(self) -> None:
        """Clear the log and rerun the simulation."""
        self._stop_worker()
        self.logger.clear()
        self._stop_event = threading.Event()
        self._thread = threading.Thread(target=self._worker, daemon=True)
        self._thread.start()

    def _stop_worker(self) -> None:
        self._stop_event.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=0.05)
        self._thread = None

    def _wait(self, seconds: float) -> bool:
        return self._stop_event.wait(seconds)

    def _worker(self) -> None:
        raise NotImplementedError

    def handle_input(self, key: int) -> bool:
        if key in (ord("r"), ord("R")):
            self.restart()
            return True
        return False

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        lines = [
            "This section streams simulated output directly into the main content area.",
            "Press 'r' to restart the simulation.",
        ]
        lines.extend(_gap_lines(settings))
        log_lines = self.logger.get_lines()
        if log_lines:
            lines.extend(log_lines)
        else:
            lines.append("Waiting for output...")
        return lines

    def get_help_text(self) -> str:
        return "UP/DOWN: Scroll | r: Restart | TAB: Menu | q: Exit"


class ScanSection(LiveLogSection):
    """Live log simulation for the scan view."""

    section_id = "operations:scan"
    title = "NETWORK SCAN"
    subtitle = "Scrollable simulation stream with no dedicated execution panel"

    def __init__(self):
        super().__init__()
        self._targets = [f"127.0.0.{index}" for index in range(1, 8)]
        self._ports = [22, 80, 443, 8080, 3389]

    def _worker(self) -> None:
        self.logger.append("[*] Booting scan profile...")
        for target in self._targets:
            if self._stop_event.is_set():
                self.logger.append("[*] Scan stopped.")
                return
            self.logger.append(f"[+] Target {target}")
            if self._wait(0.25):
                self.logger.append("[*] Scan stopped.")
                return
            for port in self._ports:
                if self._stop_event.is_set():
                    self.logger.append("[*] Scan stopped.")
                    return
                state = "open" if port in (22, 80, 443) else "filtered"
                self.logger.append(f"    port {port}: {state}")
                if self._wait(0.08):
                    self.logger.append("[*] Scan stopped.")
                    return
        self.logger.append("[*] Scan complete.")


class BruteSection(LiveLogSection):
    """Live log simulation for the brute-force view."""

    section_id = "operations:brute"
    title = "BRUTE FORCE"
    subtitle = "Credential attempts stream into the same scrollable content area"

    def __init__(self):
        super().__init__()
        self._credentials = [
            ("admin", "admin"),
            ("root", "toor"),
            ("user", "password"),
            ("guest", "guest"),
            ("kali", "kali"),
        ]

    def _worker(self) -> None:
        self.logger.append("[!] Starting SSH simulation...")
        for username, password in self._credentials:
            if self._stop_event.is_set():
                self.logger.append("[*] Attack stopped.")
                return
            self.logger.append(f"[!] Trying {username}:{password}")
            if self._wait(0.18):
                self.logger.append("[*] Attack stopped.")
                return
            if username == "kali" and password == "kali":
                self.logger.append("    [OK] Success!")
                self.logger.append("[*] Attack complete.")
                return
            self.logger.append("    denied")
            if self._wait(0.08):
                self.logger.append("[*] Attack stopped.")
                return
        self.logger.append("[*] Attack complete.")


class ProgressSection(Section):
    """Simple progress section with a background animation."""

    section_id = "operations:progress"
    title = "PROGRESS DEMO"
    subtitle = "Single-column animation inside the scrollable content view"

    def __init__(self):
        self.progress = 0
        self.running = False
        self._thread = None
        self._stop_event = threading.Event()

    def on_leave(self) -> None:
        self._stop_event.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=0.05)
        self._thread = None
        self.running = False

    def handle_input(self, key: int) -> bool:
        if key in (ord("s"), ord("S")) and not self.running:
            self.progress = 0
            self.running = True
            self._stop_event = threading.Event()
            self._thread = threading.Thread(target=self._worker, daemon=True)
            self._thread.start()
            return True
        if key in (ord("r"), ord("R")):
            self.progress = 0
            self.running = False
            self._stop_event.set()
            return True
        return False

    def _worker(self) -> None:
        started = time.time()
        duration = 4.0
        while not self._stop_event.is_set():
            elapsed = time.time() - started
            self.progress = min(100, int((elapsed / duration) * 100))
            if self.progress >= 100:
                self.running = False
                self._thread = None
                return
            if self._stop_event.wait(0.05):
                break
        self.running = False
        self._thread = None

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        bar_width = max(10, min(48, content_width - 8))
        filled = int((self.progress / 100) * bar_width)
        bar = "#" * filled + "." * (bar_width - filled)
        status = "running" if self.running else "idle"
        return [
            "Press 's' to run the animation or 'r' to reset it.",
            f"Status: {status}",
            "",
            f"[{bar}]",
            f"{self.progress}%",
        ]

    def get_help_text(self) -> str:
        return "s: Start | r: Reset | UP/DOWN: Scroll | TAB: Menu | q: Exit"


@dataclass
class SettingField:
    """Definition for one editable setting row."""

    key: str
    label: str
    kind: str
    description: str
    choices: list[str] | None = None
    min_value: int | None = None
    max_value: int | None = None
    step: int = 1


class SettingsSection(Section):
    """Editable settings page that persists changes to the JSON file."""

    section_id = "settings:ui"
    title = "UI SETTINGS"
    subtitle = "Edit the JSON config directly from inside the application"

    def __init__(
        self,
        settings_manager: SettingsManager,
        get_settings: Callable[[], AppSettings],
        apply_settings: Callable[[AppSettings], None],
        get_start_section_choices: Callable[[], list[str]],
    ):
        self.settings_manager = settings_manager
        self.get_settings = get_settings
        self.apply_settings = apply_settings
        self.get_start_section_choices = get_start_section_choices
        self.selected_index = 0

    def handle_input(self, key: int) -> bool:
        fields = self._fields()
        if key == curses.KEY_UP:
            self.selected_index = (self.selected_index - 1) % len(fields)
            return True
        if key == curses.KEY_DOWN:
            self.selected_index = (self.selected_index + 1) % len(fields)
            return True
        if key == curses.KEY_LEFT:
            self._change_selected(-1)
            return True
        if key == curses.KEY_RIGHT:
            self._change_selected(1)
            return True
        if key in (10, 13, curses.KEY_ENTER):
            self._change_selected(1)
            return True
        if key in (ord("r"), ord("R")):
            settings = self.settings_manager.reset()
            self.apply_settings(settings)
            self.selected_index = 0
            return True
        return False

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        fields = self._fields()
        lines = [
            f"Settings file: {self.settings_manager.path}",
            "Changes are saved immediately from this screen.",
            "",
            "Editable fields",
        ]

        for index, field in enumerate(fields):
            prefix = ">" if index == self.selected_index else " "
            value = getattr(settings, field.key)
            lines.append(f"{prefix} {field.label:<16} {str(value):<14} {field.description}")

        lines.extend(_gap_lines(settings, count=2))
        lines.append("JSON preview")
        lines.extend(json.dumps(asdict(settings), indent=2).splitlines())
        return lines

    def get_help_text(self) -> str:
        return "UP/DOWN: Select | LEFT/RIGHT: Change | PgUp/PgDn: Scroll | r: Reset | TAB: Menu | q: Exit"

    def _fields(self) -> list[SettingField]:
        return [
            SettingField("theme", "Theme", "choice", "Color palette", list(THEME_CHOICES)),
            SettingField("layout", "Layout", "choice", "Navigation balance", list(LAYOUT_CHOICES)),
            SettingField("density", "Density", "choice", "Content spacing", list(DENSITY_CHOICES)),
            SettingField("menu_width", "Menu Width", "int", "Navigation width", min_value=22, max_value=38, step=2),
            SettingField("show_hints", "Footer Hints", "bool", "Show shortcut hints"),
            SettingField(
                "start_section",
                "Start Section",
                "choice",
                "Section opened on launch",
                self.get_start_section_choices(),
            ),
            SettingField(
                "refresh_interval_ms",
                "Refresh (ms)",
                "int",
                "Input/render pace",
                min_value=16,
                max_value=150,
                step=5,
            ),
        ]

    def _change_selected(self, direction: int) -> None:
        settings = self.get_settings()
        field = self._fields()[self.selected_index]
        current_value = getattr(settings, field.key)

        if field.kind == "choice":
            choices = field.choices or []
            if not choices:
                return
            if current_value not in choices:
                next_value = choices[0]
            else:
                next_index = (choices.index(current_value) + direction) % len(choices)
                next_value = choices[next_index]
        elif field.kind == "bool":
            next_value = not bool(current_value)
        elif field.kind == "int":
            next_value = int(current_value) + (field.step * direction)
            if field.min_value is not None:
                next_value = max(field.min_value, next_value)
            if field.max_value is not None:
                next_value = min(field.max_value, next_value)
        else:
            return

        updated = replace(settings, **{field.key: next_value})
        self.settings_manager.save(updated)
        self.apply_settings(updated)


class AboutSection(Section):
    """Static section describing the rebuilt application."""

    section_id = "about"
    title = "ABOUT THIS BUILD"
    subtitle = "Architecture and UX goals for the rebuilt interface"

    def build_lines(self, content_width: int, settings: AppSettings) -> list[str]:
        return [
            "This rebuild focuses on usability first:",
            "  - the old right-side execution panel is gone",
            "  - the main content area scrolls naturally",
            "  - navigation is grouped into expandable menus",
            "  - settings persist in a real JSON file and can be edited in-app",
            "",
            "The code is split into settings, menu, sections, storage, and UI layers so new features can be added without rewriting the shell.",
        ]


def build_sections(
    settings_manager: SettingsManager,
    get_settings: Callable[[], AppSettings],
    apply_settings: Callable[[AppSettings], None],
    get_start_section_choices: Callable[[], list[str]],
) -> dict[str, Section]:
    """Create the section registry for the app."""
    sections: dict[str, Section] = {
        "dashboard": DashboardSection(get_settings, settings_manager),
        "workspace:overview": WorkspaceOverviewSection(),
        "workspace:exploits": WorkspaceCategorySection("exploits"),
        "workspace:payloads": WorkspaceCategorySection("payloads"),
        "workspace:wordlists": WorkspaceCategorySection("wordlists"),
        "workspace:scans": WorkspaceCategorySection("scans"),
        "workspace:loot": WorkspaceCategorySection("loot"),
        "workspace:notes": WorkspaceCategorySection("notes"),
        "workspace:scripts": WorkspaceCategorySection("scripts"),
        "operations:scan": ScanSection(),
        "operations:brute": BruteSection(),
        "operations:progress": ProgressSection(),
        "settings:ui": SettingsSection(
            settings_manager=settings_manager,
            get_settings=get_settings,
            apply_settings=apply_settings,
            get_start_section_choices=get_start_section_choices,
        ),
        "about": AboutSection(),
    }
    return sections
