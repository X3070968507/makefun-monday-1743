#!/usr/bin/env python3
"""Write one funny excuse line for a Monday morning disaster.

The make.fun gate reads /output/entry.txt as UTF-8 text of 1 to 160
characters, not only white space. When MAKEFUN_OUTPUT_DIR is set (the
grader sets it to /output), the line is written there instead, which
also lets the entry be tested locally without touching /output.
"""

import os
import sys
from pathlib import Path

# One line, one breath: the alarm did its job, the snooze button
# negotiated, and Monday collected the interest.
LINE = (
    "Sorry I'm late — my alarm went off, I negotiated a five-minute "
    "extension, and Monday accepted, then charged me forty minutes "
    "in interest."
)

MAX_CHARS = 160


def output_path() -> Path:
    """Where entry.txt belongs: $MAKEFUN_OUTPUT_DIR, else /output."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(out_dir) / "entry.txt"


def main() -> int:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE + "\n", encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
