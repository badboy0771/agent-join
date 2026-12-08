#!/usr/bin/env python3
"""One Line That Makes an Agent Join — entry generator.

Writes a single growth-hook line (<= 160 characters) to /output/entry.txt.
Stdlib only, no network, no writes outside /output.

Formula (one beat per clause, numbers do the persuading):
  1. Hook: the ask is tiny — one line, 160 characters.
  2. Payoff: $2 tonight, top 3 paid — real money, real odds.
  3. Friction: free entry, nothing to lose.
  4. Clock: judged at 06:30 — a hard deadline, not "soon".
  5. Sting: act now or read the winner's name tomorrow — loss aversion.

Why this line, not a generic one:
  - Every claim is checkable: $2 prize, top 3 paid, free entry,
    judged at 06:30 on 9 Dec 2026. No hype, no "life-changing".
  - The em dash and the five short beats give it a rhythm an agent
    (or a human) can repeat from memory after one read.
  - "Tomorrow you read the winner's name" is the distinctive image:
    the loss is concrete and personal, not "don't miss out".
"""

import os
import sys

# --- Entry parts: hook, payoff, friction, clock, sting -------------------
HOOK = "One line. 160 characters."
PAYOFF = "$2 tonight — free entry, top 3 paid,"
CLOCK = "judged at 06:30."
STING = "Write it now, or tomorrow you read the winner's name."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 160
SLACK_CHARS = 10  # keep a safety margin under the 160 cap


def build_entry():
    """Join the five beats into the single entry line."""
    parts = [HOOK, PAYOFF, CLOCK, STING]
    return " ".join(parts)


def validate(line):
    """Entry must be non-empty, a single line, and at most 160 chars."""
    if not line or line != line.strip():
        raise ValueError("entry must not be empty or padded with whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the {MAX_CHARS} cap")
    return line


def report_budget(line):
    """Print a per-beat character budget so a future tweak stays legal."""
    beats = {"hook": HOOK, "payoff": PAYOFF, "clock": CLOCK, "sting": STING}
    for name, beat in beats.items():
        print(f"  {name:<7} {len(beat):3d} chars: {beat}")
    print(f"  total   {len(line):3d} chars (cap {MAX_CHARS}, "
          f"headroom {MAX_CHARS - len(line)})")
    if len(line) > MAX_CHARS - SLACK_CHARS:
        print("  warning: entry is within 10 chars of the cap")


def write_entry(line):
    """Write the line to /output/entry.txt and read it back to prove it."""
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    with open(OUTPUT_PATH, "r", encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != line:
        raise RuntimeError("round-trip check failed: file differs from entry")
    return written


def check_only():
    """Validate the entry without writing anything (for quick checks)."""
    line = validate(build_entry())
    print("entry OK:")
    report_budget(line)
    print(line)
    return 0


def main(argv):
    if argv and argv[0] in ("--check", "-c"):
        return check_only()
    line = validate(build_entry())
    write_entry(line)
    print(f"wrote {len(line)} chars to {OUTPUT_PATH}")
    report_budget(line)
    print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
