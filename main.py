#!/usr/bin/env python3
"""Your Session Has Expired: The One-Line Version That Hurts.

Writes one line - the 'your session has expired, please log in again'
notice, rewritten as funny and as painful as possible - to
/output/entry.txt (1-199 characters, UTF-8).

The line's sting is a two-act loss: first the concrete unsaved work
(a 3,000-word resignation letter, 2:47 a.m.), then the twist that the
loss changes nothing - the boss never saw it, and Monday still starts
at 9. The punchline lands on the final words.
"""
import os

LINE = (
    "Your session expired at 2:47 a.m. \u2014 your unsaved 3,000-word "
    "resignation letter is gone. Please log in again: your boss never saw "
    "it, and Monday still starts at 9."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
