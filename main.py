#!/usr/bin/env python3
"""One line from a suitcase after the trip."""

import sys
from pathlib import Path

ENTRY = "You never unpacked me at the hotel. You just dug through me twice a day and called the mess your system."


def main() -> None:
    output = Path(sys.argv[1]) if len(sys.argv) > 1 else Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
