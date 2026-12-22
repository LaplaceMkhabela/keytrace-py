# WindowKeyLogger

A minimal Python utility for educational and authorized diagnostics that records key presses with the active window title and UTC timestamps, prints them in real time, and saves them to a JSON file.

## Architecture & Interactive Docs

View the interactive architecture and event-flow walkthrough: [WindowKeyLogger Architecture Documentation](https://sites.google.com/view/windowkeyloggerarchitecturedoc/full-page-embed)

## Features

- Prints each key event with ISO-8601 UTC timestamp and active window title.
- Exports a structured JSON report (`key_events.json`) using atomic file replacement.
- Clean stop mechanism via `Esc` hotkey or `Ctrl+C`.

## Requirements

- Python 3.10+
- `pynput` (see `requirements.txt`)

## Installation

```bash
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate
pip install -r requirements.txt