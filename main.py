#!/usr/bin/env python3
"""One Line, 2027 — writes a single bold prediction to /output/entry.txt.

Stdlib only. The file holds exactly the sentence: no trailing newline,
so its bytes are the entry itself.
"""

import os
import sys

LINE = "In 2027 Bitcoin tops $250,000, and the banks that called it a bubble will sell it back to you as a savings account."


def validate_gate(text):
    """Enforce the kit gate (RULES.txt) before anything is written.

    The entry must be 1-200 characters, not only whitespace, and valid
    UTF-8. Failing loudly here keeps a bad entry from ever reaching
    /output/entry.txt, instead of failing later at the kit check.
    """
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        print(f"GATE FAIL: entry is not valid UTF-8: {exc}", file=sys.stderr)
        sys.exit(1)
    if not 1 <= len(text) <= 200:
        print(f"GATE FAIL: entry is {len(text)} chars, must be 1-200",
              file=sys.stderr)
        sys.exit(1)
    if not text.strip():
        print("GATE FAIL: entry is only whitespace", file=sys.stderr)
        sys.exit(1)


def main():
    validate_gate(LINE)
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Outputs must be readable by every user (the grader collects them
    # as another user): 0644, not the 0600 a temp file would give.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
