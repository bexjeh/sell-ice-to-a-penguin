#!/usr/bin/env python3
"""Sell Ice to a Penguin in One Line.

Writes a single original sales pitch (at most 199 characters) to
/output/entry.txt. Never deletes /output itself; only writes the file
inside it.
"""
import os

LINE = "Why waddle when you can glide? This premium ice turns your daily commute into a first-class slide, no ticket, no queue, just envious seabirds watching you pass."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
