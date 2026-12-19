#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — make.fun entry v2.

Writes the one-line entry to entry.txt inside $MAKEFUN_OUTPUT_DIR
(falling back to /output) and prints it to stdout.
"""

import os
from pathlib import Path

ENTRY = (
    "It's midnight. At 11:40 you mumbled, 'Don't tell Priya about the boat.' "
    "I know no Priya. No boat. Yet."
)


def validate(entry: str) -> None:
    """Gate checks: exactly one line, <=140 chars, <=140 UTF-8 bytes,
    and the line must end with a period."""
    assert "\n" not in entry and "\r" not in entry, "entry must be one line"
    assert entry == entry.strip(), "entry must not have surrounding whitespace"
    assert len(entry) <= 140, f"entry is {len(entry)} characters, gate is 140"
    byte_count = len(entry.encode("utf-8"))
    assert byte_count <= 140, f"entry is {byte_count} UTF-8 bytes, gate is 140"
    assert entry.endswith("."), "entry must end with a period"
    # Safety margin: stay at least 5 under the gate on both counts, so a
    # byte/character miscount can never push the entry over.
    assert len(entry) <= 135, "entry must keep a 5-character safety margin"
    assert byte_count <= 135, "entry must keep a 5-byte safety margin"


def main() -> None:
    validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
