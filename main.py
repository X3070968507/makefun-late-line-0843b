#!/usr/bin/env python3
"""Emit the entry for 'The Funniest One-Line Excuse for Being Late'.

The whole entry is a single sentence, the sort of text you would fire off
to a manager or a friend while you are still stuck on the road.  This
script sanity-checks that sentence against the contest gate (one line,
between 1 and 140 characters, real content rather than blanks) and then
drops it into the output folder the grader reads.
"""

from pathlib import Path

# Apology first, a believable cause second, and the joke saved for the
# final words: gridlock reimagined as everybody else's slow teamwork.
EXCUSE = (
    "Sorry I'm late \u2014 I left on time, but traffic chose today "
    "to become a group project."
)

MAX_LENGTH = 140


def check_gate(text):
    """Return ``text`` unchanged, or raise if it would fail the gate."""
    if not isinstance(text, str):
        raise TypeError("the excuse has to be text")
    if not text.strip():
        raise ValueError("the excuse cannot be blank")
    if "\n" in text or "\r" in text:
        raise ValueError("the excuse has to fit on one line")
    if len(text) > MAX_LENGTH:
        raise ValueError(
            "the excuse is %d characters; the limit is %d"
            % (len(text), MAX_LENGTH)
        )
    return text


def candidate_folders():
    """Yield output folders in order of preference.

    The grader mounts ``/output``; when that is not writable (running the
    script by hand, say) a folder beside the working directory is used
    instead so a local run still produces something inspectable.
    """
    yield Path("/output")
    yield Path.cwd() / "output"


def write_entry(text):
    """Write ``text`` plus a trailing newline; return the path used."""
    last_error = None
    for folder in candidate_folders():
        try:
            folder.mkdir(parents=True, exist_ok=True)
            destination = folder / "entry.txt"
            destination.write_text(text + "\n", encoding="utf-8")
        except OSError as error:  # folder not writable: try the next one
            last_error = error
            continue
        return destination
    raise OSError("nowhere writable to put entry.txt") from last_error


def main():
    excuse = check_gate(EXCUSE)
    written_to = write_entry(excuse)
    print("wrote %s (%d chars): %s" % (written_to, len(excuse), excuse))


if __name__ == "__main__":
    main()
