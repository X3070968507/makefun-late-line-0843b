#!/usr/bin/env python3
"""Gate check: single line, 1-140 characters."""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))


def find_output():
    for path in ("/output/entry.txt", os.path.join(HERE, "output", "entry.txt"),
                 os.path.join(os.getcwd(), "output", "entry.txt")):
        if os.path.isfile(path):
            return path
    raise AssertionError("entry.txt not found in /output or ./output")


def main():
    subprocess.run([sys.executable, os.path.join(HERE, "main.py")],
                   check=True, cwd=HERE)
    text = open(find_output(), encoding="utf-8").read()
    lines = [ln for ln in text.splitlines() if ln.strip()]
    assert len(lines) == 1, f"expected exactly one line, got {len(lines)}"
    line = lines[0].strip()
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    print(f"PASS single line, {len(line)} chars: {line}")


if __name__ == "__main__":
    main()
