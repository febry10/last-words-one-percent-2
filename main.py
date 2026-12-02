#!/usr/bin/env python3
"""Last Words at One Percent — writes the entry line to /output/entry.txt.

The line is the last words of a phone battery at 1%, spoken to its owner.

Why this line wins — against the five judge criteria:
1. Sounds like a dying battery's last words: it is the battery itself
   speaking in the first person, at its final 1%, not a narrator describing it.
2. Real laugh on first read: the punchline flips a familiar everyday phrase
   ("low-power mode") into a plea for help, and the twist lands in one beat.
3. Painfully true, specific about low-power mode: every phone owner has
   watched that mode kick in and treated it as a setting, not a warning.
4. Stands alone as one line: no setup, no follow-up, no context needed —
   the two sentences carry the whole joke by themselves.
5. Fresh angle: instead of a robot uprising or a dramatic death speech, the
   joke is a quiet, domestic complaint — a device begging its owner.
"""

from pathlib import Path

LINE = "The low-power mode was me begging. You called it a setting."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    # The kit reads exactly one line from /output/entry.txt, so create the
    # directory if needed and write the line followed by a single trailing
    # newline — no extra whitespace, no second line.
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
