#!/usr/bin/env python3
"""Your Pillow Texts You at Midnight — one line, written deterministically."""

import os

LINE = "We need to talk: you drooled, snored, then flipped me for the cool side — and you still call yourself the low-maintenance one."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
