#!/usr/bin/env python3
"""The Funniest One-Line Excuse for Being Late.

Writes one short excuse line (1-140 characters, single line) to
/output/entry.txt, falling back to ./output/entry.txt.
"""
import os

LINE = "Sorry I'm late — I left on time, but traffic chose today to become a group project."


def validate(line):
    assert isinstance(line, str) and line.strip(), "line must be non-empty"
    assert "\n" not in line and "\r" not in line, "line must be a single line"
    assert 1 <= len(line) <= 140, f"line must be 1-140 chars, got {len(line)}"
    return line


def main():
    line = validate(LINE)
    for out_dir in ("/output", os.path.join(os.getcwd(), "output")):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(line + "\n")
            print(f"wrote {path} ({len(line)} chars): {line}")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


if __name__ == "__main__":
    main()
