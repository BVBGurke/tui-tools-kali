#!/usr/bin/env python3
"""
Root launcher for the modular Hacking Toolbox application.

This file remains at the repository root and serves as the single execution
point for the entire application.
"""

from __future__ import annotations

import argparse
import json
import sys
from dataclasses import asdict, dataclass
from pathlib import Path

from src.config.paths import (
    APP_NAME,
    APP_TAGLINE,
    APP_VERSION,
    PROJECT_ROOT,
    SETTINGS_PATH,
    WORKSPACE_ROOT,
)
from src.config.settings import SettingsService
from src.config.workspace import WorkspaceService
from src.tui.bootstrap import launch


@dataclass
class LaunchReport:
    app_name: str
    version: str
    project_root: Path
    settings_path: Path
    workspace_root: Path
    settings: dict
    workspace_summary_lines: list[str]

    def to_lines(self) -> list[str]:
        lines = [
            f"{self.app_name} {self.version}",
            APP_TAGLINE,
            "",
            "Paths",
            f"- project root:   {self.project_root}",
            f"- settings file:  {self.settings_path}",
            f"- workspace root: {self.workspace_root}",
            "",
            "Settings snapshot",
        ]
        lines.extend(json.dumps(self.settings, indent=2).splitlines())
        lines.append("")
        lines.append("Workspace summary")
        lines.extend(self.workspace_summary_lines)
        return lines


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python main.py",
        description=(
            "Launch the modular Hacking Toolbox TUI or print environment "
            "details useful for debugging and validation."
        ),
    )
    parser.add_argument("--version", action="store_true", help="Print application version information and exit.")
    parser.add_argument("--paths", action="store_true", help="Print important application paths and exit.")
    parser.add_argument("--settings", action="store_true", help="Print the current settings JSON and exit.")
    parser.add_argument("--workspace", action="store_true", help="Print a summary of the managed workspace layout and exit.")
    parser.add_argument("--report", action="store_true", help="Print a combined launch report and exit.")
    return parser


def build_report() -> LaunchReport:
    settings_service = SettingsService()
    workspace_service = WorkspaceService()
    workspace_service.ensure_layout()
    settings = settings_service.load()

    return LaunchReport(
        app_name=APP_NAME,
        version=APP_VERSION,
        project_root=PROJECT_ROOT,
        settings_path=SETTINGS_PATH,
        workspace_root=WORKSPACE_ROOT,
        settings=settings.to_dict(),
        workspace_summary_lines=workspace_service.get_root_summary_lines(),
    )


def print_version() -> int:
    print(f"{APP_NAME} {APP_VERSION}")
    print(APP_TAGLINE)
    return 0


def print_paths() -> int:
    print(f"project root:   {PROJECT_ROOT}")
    print(f"settings file:  {SETTINGS_PATH}")
    print(f"workspace root: {WORKSPACE_ROOT}")
    return 0


def print_settings() -> int:
    settings = SettingsService().load()
    print(json.dumps(settings.to_dict(), indent=2, sort_keys=True))
    return 0


def print_workspace() -> int:
    service = WorkspaceService()
    service.ensure_layout()
    for line in service.get_root_summary_lines():
        print(line)
    return 0


def print_report() -> int:
    report = build_report()
    for line in report.to_lines():
        print(line)
    return 0


def dispatch_flags(args: argparse.Namespace) -> int | None:
    if args.version:
        return print_version()
    if args.paths:
        return print_paths()
    if args.settings:
        return print_settings()
    if args.workspace:
        return print_workspace()
    if args.report:
        return print_report()
    return None


def ensure_runtime_files() -> None:
    WorkspaceService().ensure_layout()
    SettingsService().load()


def cli(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    handled = dispatch_flags(args)
    if handled is not None:
        return handled
    ensure_runtime_files()
    return launch()


def serialize_report_to_dict() -> dict:
    report = build_report()
    payload = asdict(report)
    payload["project_root"] = str(report.project_root)
    payload["settings_path"] = str(report.settings_path)
    payload["workspace_root"] = str(report.workspace_root)
    return payload


def describe_environment() -> list[str]:
    payload = serialize_report_to_dict()
    return [
        f"name: {payload['app_name']}",
        f"version: {payload['version']}",
        f"project root: {payload['project_root']}",
        f"settings path: {payload['settings_path']}",
        f"workspace root: {payload['workspace_root']}",
        f"workspace lines: {len(payload['workspace_summary_lines'])}",
    ]


def debug_dump() -> str:
    return "\n".join(describe_environment())


if __name__ == "__main__":
    raise SystemExit(cli(sys.argv[1:]))
