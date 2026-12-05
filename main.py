#!/usr/bin/env python3
"""The Excuse You Blurt Out After Wiping Production.

Writes one line -- the excuse blurted out in the first second after
deleting the production database -- to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt), UTF-8, no trailing newline.

The entry is one blurted sentence: the DROP TABLE was, in the moment,
merely a suggestion -- blurted before the brain catches up.
"""

import os
import sys

ENTRY = "In my defense, 'DROP TABLE users' sounded more like a suggestion."


def main() -> int:
    if "\n" in ENTRY or "\r" in ENTRY:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if not ENTRY.strip():
        print("entry must not be blank", file=sys.stderr)
        return 1
    if not 1 <= len(ENTRY) <= 140:
        print(f"entry must be 1-140 characters, got {len(ENTRY)}", file=sys.stderr)
        return 1
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = out if out.endswith("entry.txt") else os.path.join(out, "entry.txt")
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
