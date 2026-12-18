#!/usr/bin/env python3
"""Three-word production outage alert."""
import os
from pathlib import Path

ENTRY = "Everything Is Fine (sent from the server room, which is on fire)"


def validate(entry: str) -> None:
    """Enforce the contest gate: one line, 1-140 chars, three-word alert."""
    assert 1 <= len(entry) <= 140, f"entry must be 1-140 chars, got {len(entry)}"
    assert "\n" not in entry and "\r" not in entry, "entry must be a single line"
    assert entry.strip(), "entry must not be only white space"
    alert, sep, reason = entry.partition("(")
    assert sep and reason.rstrip().endswith(")"), "entry needs a parenthetical reason"
    words = alert.split()
    assert len(words) == 3, f"alert must be exactly three words, got {words}"


def main() -> None:
    validate(ENTRY)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
