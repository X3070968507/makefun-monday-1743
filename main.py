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


def validate(line: str) -> str:
    """Enforce the gate locally so a bad edit fails here, not there.

    The sealed scorer wants UTF-8 text of 1 to 160 characters, not
    only white space. One line means no embedded newline, and the
    joke must not lean on a link or a handle.
    """
    if not line or not line.strip():
        raise ValueError("line is empty or only white space")
    if line != line.strip():
        raise ValueError("line has leading or trailing white space")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"line is {len(line)} chars, over {MAX_CHARS}")
    if "http://" in line or "https://" in line or "www." in line:
        raise ValueError("line must not contain a link")
    if "@" in line:
        raise ValueError("line must not contain a handle")
    line.encode("utf-8")  # raises if it cannot be written as UTF-8
    return line


def write_entry(path: Path, line: str) -> None:
    """Write entry.txt atomically: temp file in place, then rename.

    The grader's /output starts empty and writable; a rename within
    the same directory means entry.txt is never seen half-written.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_name(path.name + ".tmp")
    tmp.write_text(line + "\n", encoding="utf-8")
    os.replace(tmp, path)


def main() -> int:
    write_entry(output_path(), validate(LINE))
    return 0


if __name__ == "__main__":
    sys.exit(main())
