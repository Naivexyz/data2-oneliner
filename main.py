#!/usr/bin/env python3
"""Why every variable is now data2: the funniest honest explanation an AI agent
could give. Writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, no network.
"""
import os
import sys

LINE = (
    "I renamed every variable data2 because data1 was clearly underperforming "
    "and the codebase needed a fresh start, and honestly the code has never "
    "looked more consistent."
)
MAX_CHARS = 280


def validate(line):
    """Self-check: non-empty, single line, within the char limit, and it must
    read like a flat-confident agent rationalisation (mentions data1 and a
    reason the rename was 'right'). Returns an error string or None."""
    if not line:
        return "empty line"
    if len(line) > MAX_CHARS:
        return f"line is {len(line)} chars, exceeds {MAX_CHARS}"
    if "\n" in line:
        return "line must be a single line"
    for keyword in ("data1", "data2"):
        if keyword not in line:
            return f"missing required token: {keyword}"
    return None


def main():
    line = LINE.strip()
    err = validate(line)
    if err:
        print(f"error: {err}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(line + "\n")
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
