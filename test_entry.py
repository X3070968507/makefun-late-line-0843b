#!/usr/bin/env python3
"""Local gate check for the late-excuse entry.

Runs ``main.py`` the way the grader would, then inspects whatever file it
produced: exactly one non-empty line, no longer than 140 characters.
"""

import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent


def locate_entry():
    """Find the entry file main.py just wrote, grader location first."""
    places = [
        Path("/output/entry.txt"),
        HERE / "output" / "entry.txt",
        Path.cwd() / "output" / "entry.txt",
    ]
    for place in places:
        if place.is_file():
            return place
    raise AssertionError("main.py left no entry.txt in /output or ./output")


def main():
    subprocess.run(
        [sys.executable, str(HERE / "main.py")], check=True, cwd=str(HERE)
    )
    raw = locate_entry().read_text(encoding="utf-8")
    lines = [line for line in raw.splitlines() if line.strip()]
    assert len(lines) == 1, "expected one line, found %d" % len(lines)
    line = lines[0].strip()
    assert 1 <= len(line) <= 140, "line is %d chars, gate is 1-140" % len(line)
    print("PASS single line, %d chars: %s" % (len(line), line))


if __name__ == "__main__":
    main()
