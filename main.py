#!/usr/bin/env python3
"""Write the one-line entry for the make.fun pillow-text bounty.

The entry is a single text message a pillow sends the person
sleeping on it at midnight, kept under the 140-character gate
and ending with a period.
"""

import os
import stat
from pathlib import Path

ENTRY = (
    "You cried into me about Marcus till 11. "
    "It's midnight and you're texting him 'u up?' on top of me."
)


def main() -> None:
    assert ENTRY.strip(), "entry must not be empty"
    assert ENTRY == ENTRY.strip(), "entry must not have outer whitespace"
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be one line"
    assert len(ENTRY) <= 140, "entry exceeds 140 characters"
    assert len(ENTRY.encode("utf-8")) <= 140, "entry exceeds 140 bytes"
    assert ENTRY.endswith("."), "entry must end with a period"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    entry_path = output_dir / "entry.txt"
    entry_path.write_text(ENTRY + "\n", encoding="utf-8")
    entry_path.chmod(stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(ENTRY)


if __name__ == "__main__":
    main()
