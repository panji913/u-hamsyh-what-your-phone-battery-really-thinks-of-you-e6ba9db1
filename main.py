#!/usr/bin/env python3
"""What Your Phone Battery Really Thinks of You Wins.

Writes one line, in the voice of a phone battery on its last 3%,
to entry.txt inside $MAKEFUN_OUTPUT_DIR (default /output).
"""

import os

LINE = "3%: you packed a charger, ignored every outlet, and spent your final hour watching strangers organize fridges — I'm not dying, I'm resigning."

MAX_CHARS = 200
MAX_WORDS = 25


def check_line(line: str) -> str:
    """Enforce the gate (1-200 chars) and the brief (25 words max)."""
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} characters, gate is 1-{MAX_CHARS}")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if len(line.split()) > MAX_WORDS:
        raise ValueError(f"entry is {len(line.split())} words, brief allows {MAX_WORDS}")
    return line


def write_entry(line: str, out_dir: str) -> str:
    """Write the line plus a trailing newline; return the file path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    return path


def main() -> None:
    line = check_line(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(line, out_dir)
    print(line)


if __name__ == "__main__":
    main()
