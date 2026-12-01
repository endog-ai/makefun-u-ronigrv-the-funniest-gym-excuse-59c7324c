#!/usr/bin/env python3
"""Entry for the make.fun contest "The Funniest Gym Excuse".

The program writes exactly one line — a funny excuse for skipping
the gym today — to entry.txt inside the output directory named by
MAKEFUN_OUTPUT_DIR (or ./output when that variable is unset).

It uses only the standard library, makes no network calls, and always
produces the same bytes, so the gate sees a stable, single-line,
UTF-8 text of 97 characters with no trailing newline.
"""

import os

ENTRY = (
    "My gym bag filed for divorce \u2014 apparently I've been cheating "
    "on it with the couch for six months."
)


def main():
    text = ENTRY
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be one line")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(text) <= 200:
        raise ValueError("entry is %d chars, must be 1-200" % len(text))
    data = text.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as f:
        written = f.read()
    if written != data:
        raise ValueError("entry.txt round-trip mismatch")
    if written.endswith(b"\n"):
        raise ValueError("entry.txt must not end with a newline")
    mode = os.stat(path).st_mode & 0o777
    if mode & 0o004 == 0:
        raise ValueError("entry.txt is not world-readable (mode %03o)" % mode)
    print("wrote %s (%d chars)" % (path, len(text)))


if __name__ == "__main__":
    main()
