#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse — writes the one-line entry to entry.txt."""
import hashlib
import os

ENTRY = "You unplugged me last night to charge your phone. I did my best on vibes alone."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read-back check: the file must hold exactly the entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == ENTRY, "entry mismatch"
    assert 1 <= len(ENTRY) <= 100, "entry must be 1-100 chars"
    print(hashlib.sha256(ENTRY.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
