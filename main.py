"""A tiny program that blurts out one excuse and writes it down.

The joke: a developer accidentally wipes the production database and,
in the very same second, tries to explain it away. The SQL statement
in question apparently sounded like a friendly suggestion rather than
a destructive command. This script just takes that one-liner and saves
it to a file so it can be submitted as an entry. Honestly, the database
never stood a chance against that level of confidence.
"""

import os
import sys

ENTRY = "In my defense, 'DROP TABLE users' sounded more like a suggestion."


def resolve_output_path():
    """Work out where the entry file should live."""
    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(base, "entry.txt")


def check_entry(text):
    """Make sure the entry is a single non-empty line within the limit."""
    if not text:
        return "entry is empty"
    if "\n" in text or "\r" in text:
        return "entry must be a single line"
    if len(text) > 140:
        return "entry is longer than 140 characters"
    return None


def main():
    problem = check_entry(ENTRY)
    if problem is not None:
        print(f"error: {problem}", file=sys.stderr)
        return 1

    target = resolve_output_path()
    os.makedirs(os.path.dirname(target) or ".", exist_ok=True)
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(ENTRY)
    return 0


if __name__ == "__main__":
    sys.exit(main())
