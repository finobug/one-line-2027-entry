#!/usr/bin/env python3
"""One Line, 2027 — writes a single bold prediction to /output/entry.txt.

Stdlib only. The file holds exactly the sentence: no trailing newline,
so its bytes are the entry itself.
"""

import os

LINE = "In 2027 Bitcoin tops $250,000, and the banks that called it a bubble will sell it back to you as a savings account."


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    # Outputs must be readable by every user (the grader collects them
    # as another user): 0644, not the 0600 a temp file would give.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
