#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — entry program.

The text you fire off to your boss after waking up two hours late:
under 25 words and at most 180 characters.

Instead of the usual traffic or dead phone, the alarm clock gets a
whole domestic drama — it filed for divorce, took the snooze button,
and custody is still being negotiated. It is absurd enough to make
the boss laugh, it admits the real fault (oversleeping) without
saying so flatly, and it ends with the only part that matters:
already on my way.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Sorry — my alarm filed for divorce, took the snooze button, and "
    "my phone is still negotiating custody. I'm on my way."
)

MAX_CHARS = 180
MAX_WORDS = 24  # the task says under 25 words


def validate(text: str) -> None:
    """Raise ValueError unless the entry satisfies every gate rule."""
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry is {len(text)} characters; limit is {MAX_CHARS}")
    words = text.split()
    if len(words) > MAX_WORDS:
        raise ValueError(f"entry is {len(words)} words; limit is under 25")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry is not clean UTF-8 text")


def output_path() -> Path:
    """Where the harness expects the entry, overridable for local tests."""
    override = os.environ.get("OUTPUT_PATH")
    if override:
        return Path(override)
    return Path("/output/entry.txt")


def main() -> int:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    # No trailing newline: the gate sees exactly len(ENTRY) characters.
    path.write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} characters, {len(ENTRY.split())} words to {path}")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
