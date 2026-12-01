#!/usr/bin/env python3
"""Write a one-line gym excuse to /output/entry.txt.

Entry for make.fun's "The Funniest Gym Excuse" bounty.
"""

import os

LINE = "I skipped the gym because my muscles sent a calendar invite titled rest day, and I respect boundaries."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
