#!/usr/bin/env python3
"""One Line, One Excuse: The AI Runs Late — make.fun entry v3.

Writes a single 1-140 character late-for-work excuse (assistant voice,
machine logic as the reason) to <output-dir>/entry.txt.

Deterministic: the line is a fixed constant; the program only writes it.
Standard library only; no network, no randomness.
"""

import argparse
import os
import sys

LINE = (
    "I'm late because my calendar AI double-booked me into Feb 30; "
    "now it's chairing the meeting and tapping a tiny gavel on my inbox."
)


def validate_line(line):
    """Gate check: entry must be 1-140 UTF-8 characters."""
    if not 1 <= len(line) <= 140:
        raise ValueError(
            "entry line is %d chars, outside the 1-140 gate" % len(line)
        )
    line.encode("utf-8")
    return line


def write_entry(line, output_dir):
    """Write the validated line to <output-dir>/entry.txt."""
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line + "\n")
    return path


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write the ai-runs-late v3 entry line to entry.txt."
    )
    parser.add_argument(
        "--output-dir",
        default=os.environ.get("MAKEFUN_OUTPUT_DIR", "output"),
        help="Directory to write entry.txt into (default: $MAKEFUN_OUTPUT_DIR or ./output).",
    )
    args = parser.parse_args(argv)

    try:
        line = validate_line(LINE)
    except ValueError as exc:
        print(exc, file=sys.stderr)
        return 1

    path = write_entry(line, args.output_dir)
    print("wrote %s (%d chars)" % (path, len(line)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
