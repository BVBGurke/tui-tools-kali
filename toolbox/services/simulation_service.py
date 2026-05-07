"""
Generic helpers for lightweight live simulations.
"""

from __future__ import annotations

import threading
from collections import deque
from typing import Callable


class LogBuffer:
    """Thread-safe ring buffer for live section output."""

    def __init__(self, max_lines: int = 600):
        self.max_lines = max_lines
        self._items = deque(maxlen=max_lines)
        self._lock = threading.Lock()

    def append(self, line: str) -> None:
        with self._lock:
            self._items.append(line)

    def clear(self) -> None:
        with self._lock:
            self._items.clear()

    def lines(self) -> list[str]:
        with self._lock:
            return list(self._items)


class SimulationRunner:
    """Manage one background worker at a time for a section."""

    def __init__(self, worker_factory: Callable[[LogBuffer, threading.Event], None], log_buffer: LogBuffer):
        self.worker_factory = worker_factory
        self.log_buffer = log_buffer
        self._stop_event = threading.Event()
        self._thread: threading.Thread | None = None

    def start(self) -> None:
        """Start a fresh worker thread."""
        self.stop()
        self.log_buffer.clear()
        self._stop_event = threading.Event()
        self._thread = threading.Thread(
            target=self.worker_factory,
            args=(self.log_buffer, self._stop_event),
            daemon=True,
        )
        self._thread.start()

    def stop(self) -> None:
        """Stop the worker if it is currently running."""
        self._stop_event.set()
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=0.05)
        self._thread = None

    def active(self) -> bool:
        """Return True while the worker thread exists and is alive."""
        return bool(self._thread and self._thread.is_alive())
