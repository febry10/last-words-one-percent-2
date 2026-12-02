#!/usr/bin/env python3
"""Last Words at One Percent — writes the entry line to /output/entry.txt.

The line is the last words of a phone battery at 1%, spoken to its owner.
"""

from pathlib import Path

LINE = "The low-power mode was me begging. You called it a setting."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
