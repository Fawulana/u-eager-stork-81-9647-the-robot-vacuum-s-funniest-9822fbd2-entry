#!/usr/bin/env python3
"""The Robot Vacuum's Funniest Excuse — make.fun entry.

Writes one line of text to /output/entry.txt: a robot vacuum's
deadpan excuse for why it missed a spot. Deterministic, offline,
stdlib only.
"""

import os

LINE = "I skipped the corner: my sensors classified the Lego pile as a sovereign nation, and I am not authorized to invade."

# The line is written exactly as-is, with no trailing newline, so the
# file holds exactly the excuse and nothing else (115 characters).


def main() -> None:
    out_dir = os.environ.get("ENTRY_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
