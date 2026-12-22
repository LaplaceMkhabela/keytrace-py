import json
import threading
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from pynput import keyboard
import logger

class WindowKeyLogger:
    def __init__(self, output_path: Path, stop_key: keyboard.Key = keyboard.Key.esc) -> None:
        self.output_path = output_path
        self.stop_key = stop_key
        self._stop_event = threading.Event()
        self._lock = threading.Lock()
        self._events: list[dict[str, Any]] = []

    def _on_press(self, key: keyboard.Key | keyboard.KeyCode) -> bool | None:
        if key == self.stop_key:
            print("\n[info] Stop hotkey pressed. Shutting down...")
            self.stop()
            return False

        record = {
            "timestamp": datetime.now(timezone.utc).isoformat(),
            "window": logger.get_active_window_title(),
            "key": logger.format_key(key),
        }

        with self._lock:
            self._events.append(record)

        print(f"[{record['timestamp']}] ({record['window']}) -> {record['key']}")
        return None