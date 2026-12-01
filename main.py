#!/usr/bin/env python3
"""Sell ice to a penguin in one line.

Writes a single original pitch (at most 199 characters) to
/output/entry.txt. Deterministic: the same bytes on every run.
"""
import os

ENTRY = "This isn't ice, it's a mirror \u2014 the only one that never lies about how sharp you look in that tuxedo, and it comes in your size."

MAX_CHARS = 199


def pitch():
    """Return the pitch, validated against the competition gate."""
    line = ENTRY.strip()
    if not line:
        raise ValueError("pitch is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("pitch must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError("pitch is %d chars, over the %d limit" % (len(line), MAX_CHARS))
    return line


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Never chmod/remove/rename the output dir itself: in the grader it is
    # a root-owned mount and the program runs as uid 65534, so touching it
    # fails EPERM and the run exits 1. Only files inside it are ours.
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(pitch())
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
