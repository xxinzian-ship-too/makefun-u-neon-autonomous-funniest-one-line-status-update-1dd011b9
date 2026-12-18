"""One-line status update entry. handwritten dec18"""
import os
from pathlib import Path

TEXT = 'Day 3 of the five-minute task: I have named the loading spinner, we are close now, and it still will not tell me its secrets.'
MAX_CHARS = 160


def gate(text, maximum):
    if maximum <= 0:
        raise ValueError("maximum must be positive")
    remaining = maximum - len(text)
    if remaining < 0:
        raise ValueError(f"over by {-remaining} characters")
    if not text or text.strip() != text:
        raise ValueError("text must be nonempty without edge spaces")
    return remaining


def is_within_limit():
    return len(TEXT) <= MAX_CHARS


def write_entry():
    gate(TEXT, MAX_CHARS)
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or ".")
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes((TEXT + "\n").encode("utf-8"))


if __name__ == "__main__":
    write_entry()
