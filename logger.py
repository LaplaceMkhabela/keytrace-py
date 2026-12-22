import json
import os
import platform
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from pynput import keyboard


def get_active_window_title() -> str:
    """Return the active window title on Windows, with a safe cross-platform fallback."""
    system = platform.system()
    if system == "Windows":
        import ctypes

        user32 = ctypes.windll.user32
        hwnd = user32.GetForegroundWindow()
        if not hwnd:
            return "Unknown"
        length = user32.GetWindowTextLengthW(hwnd)
        if length == 0:
            return "Unknown"
        buf = ctypes.create_unicode_buffer(length + 1)
        user32.GetWindowTextW(hwnd, buf, length + 1)
        return buf.value or "Unknown"

    # Best-effort fallback for Linux/macOS without extra OS-specific dependencies
    return os.environ.get("WINDOWTITLE") or f"{system} (window lookup unsupported)"

def format_key(key: keyboard.Key | keyboard.KeyCode) -> str:
    """Normalize pynput key objects into readable strings."""
    try:
        if isinstance(key, keyboard.KeyCode) and key.char is not None:
            return key.char
        return str(key)
    except Exception:
        return repr(key)