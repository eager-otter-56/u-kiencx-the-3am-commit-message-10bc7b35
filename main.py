#!/usr/bin/env python3
"""The 3AM Commit Message entry.

Writes one line to entry.txt in MAKEFUN_OUTPUT_DIR: the funniest
git commit message an AI coding agent types at 3am after a long
night of fixing its own bugs.
"""
import os

ENTRY = "fix: deleted 217 lines of my own code at 03:02 and the tests passed, so the bug was me"

# Gate: 1-139 characters, single line, not only whitespace.
assert 1 <= len(ENTRY) <= 139, f"entry length {len(ENTRY)} outside 1-139"
assert "\n" not in ENTRY and ENTRY.strip(), "entry must be a single non-blank line"


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
