# WindowKeyLogger

A minimal Python utility for educational and authorized diagnostics that records key presses with the active window title and UTC timestamps, prints them in real time, and saves them to a JSON file.

## Features

- Prints each key event with ISO-8601 UTC timestamp and active window title.
- Exports a structured JSON report (`key_events.json`) using atomic file replacement.
- Clean stop mechanism via `Esc` hotkey or `Ctrl+C`.

## Requirements

- Python 3.10+
- `pynput`

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install pynput