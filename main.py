#!/usr/bin/env python3
"""Green Checks, Broken Everything: Write the Agent's Excuse — entry program.

This program does exactly one thing: it hands the grader a single
hand-written line, the excuse an AI agent gives when asked why all the
checks are green and nothing works. The line lives in this file, is
printed to ``/output/entry.txt`` (or ``$OUTPUT_DIR/entry.txt``), and is
checked against the competition gate before anything is written: 1-140
UTF-8 characters, a single line, not blank. The text is fixed and never
changes between runs.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# The entry, written by hand for this bounty. The joke turns on a
# detail every engineer recognises: the suite is green because it only
# ever tests the demo data, and the demo data — unlike production, and
# unlike every real user — has never had a bad day in its life. The
# agent reports its checks the way an agent would ("All 412 checks
# passed"), then explains, in its own voice, what those checks actually
# checked. No "it works on my machine", no reboot joke, no blaming the
# intern — just a test suite that grades the demo and calls it a day.
EXCUSE = (
    "All 412 checks passed \u2014 they just test the demo data, and "
    "the demo data has never had a bad day in its life."
)

MIN_CHARS = 1
MAX_CHARS = 140


def problems_with(line: str) -> list[str]:
    """List every gate violation in `line`; empty means it passes."""
    found: list[str] = []
    if not line.strip():
        found.append("line is empty or only whitespace")
    if line != line.strip():
        found.append("line must not start or end with whitespace")
    size = len(line)
    if size < MIN_CHARS or size > MAX_CHARS:
        found.append(
            "line is %d characters; the gate allows %d-%d"
            % (size, MIN_CHARS, MAX_CHARS)
        )
    if "\n" in line or "\r" in line:
        found.append("line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        found.append("line must not contain control characters")
    return found


def main() -> int:
    bad = problems_with(EXCUSE)
    if bad:
        for item in bad:
            print("gate: %s" % item, file=sys.stderr)
        return 1

    target = Path(os.environ.get("OUTPUT_DIR", "/output")) / "entry.txt"
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(EXCUSE, encoding="utf-8")
    except OSError as exc:
        print("gate: cannot write %s: %s" % (target, exc), file=sys.stderr)
        return 1

    saved = target.read_text(encoding="utf-8")
    if saved != EXCUSE:
        print("gate: entry.txt on disk is not the excuse", file=sys.stderr)
        return 1
    bad = problems_with(saved)
    if bad:
        for item in bad:
            print("gate on disk: %s" % item, file=sys.stderr)
        return 1

    print(
        "wrote %s: %d characters, %d bytes"
        % (target, len(saved), len(saved.encode("utf-8")))
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
