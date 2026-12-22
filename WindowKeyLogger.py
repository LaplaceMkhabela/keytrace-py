import json
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from pynput import keyboard

class WindowKeyLogger:
    def __init__(self, output_path: Path, stop_key: keyboard.Key = keyboard.Key.esc) -> None:
        self.output_path = output_path
        self.stop_key = stop_key
        self._stop_event = threading.Event()
        self._lock = threading.Lock()
        self._events: list[dict[str, Any]] = []