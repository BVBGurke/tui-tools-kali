"""
Thread-safe logging buffer for the Hacking Toolbox TUI.
Provides a shared log buffer that multiple threads can write to safely.
"""

import threading
from collections import deque
from constants import LOG_BUFFER_MAX_LINES


class ThreadSafeLogger:
    """
    Thread-safe logger that maintains a circular buffer of log lines.
    
    Attributes:
        _buffer: Deque of log lines (thread-safe through lock)
        _lock: Threading lock for synchronization
    """
    
    def __init__(self):
        """Initialize the logger with an empty buffer."""
        self._buffer = deque(maxlen=LOG_BUFFER_MAX_LINES)
        self._lock = threading.Lock()
    
    def append(self, line):
        """
        Append a line to the log buffer safely.
        
        Args:
            line (str): The line to append.
        """
        with self._lock:
            self._buffer.append(line)
    
    def get_lines(self):
        """
        Get a copy of all current log lines.
        
        Returns:
            list: A copy of all lines in the buffer (oldest first).
        """
        with self._lock:
            return list(self._buffer)
    
    def clear(self):
        """Clear all log lines."""
        with self._lock:
            self._buffer.clear()
    
    def get_last_n(self, n):
        """
        Get the last n lines from the buffer.
        
        Args:
            n (int): Number of lines to retrieve.
        
        Returns:
            list: The last n lines (or fewer if buffer has fewer than n lines).
        """
        with self._lock:
            return list(self._buffer)[-n:] if self._buffer else []
