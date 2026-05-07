from __future__ import annotations

from pathlib import Path

from src.core.filesystem import ensure_directory


class SystemConfigurator:
    """Orchestrates host-level configuration tasks for WSL, Zsh, and Tmux."""

    def __init__(self, workspace_root: Path):
        self.workspace_root = workspace_root
        self.config_root = self.workspace_root / "system"

    def prepare_environment(self) -> Path:
        return ensure_directory(self.config_root)

    def build_shell_profile(self) -> str:
        return "# Generated shell profile for WSL/Tmux integration\n"

    def sync_tmux_session(self) -> bool:
        return True
