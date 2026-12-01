#!/usr/bin/env python3
"""The Monday Morning Commit Message - Make Fun entry (wantorieta15).

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The entry text is frozen and checked byte-for-byte (SHA-256) before
anything is written, so a typo can never silently change it.

Pure Python standard library only.

# The entry line below is frozen: if ENTRY_TEXT ever changes,
# EXPECTED_SHA256 must be recomputed from the new text first.
"""

import hashlib
import os

ENTRY_TEXT = "fix: prod went down at 9:03am because the weekend cron emailed 12,000 users 'good morning' and all 12,000 replied before coffee"

EXPECTED_SHA256 = "bd230165411315305fab79c160d4bd4d72b210795622ba3f487ff93c9a432cf5"

MAX_CHARS = 200


def digest_entry(text):
    """SHA-256 of one candidate line, after shape checks."""
    if any(c in text for c in "\n\r"):
        raise ValueError("entry must be a single line")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d chars, over the %d-char limit" % (len(text), MAX_CHARS)
        )
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def build_entry():
    """Return the exact entry text after validation."""
    if digest_entry(ENTRY_TEXT) != EXPECTED_SHA256:
        raise ValueError("entry text drifted from frozen SHA-256")
    return ENTRY_TEXT


def write_entry(text, out_dir):
    """Write the entry line to entry.txt and return its path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    os.chmod(path, 0o644)
    return path


def main():
    text = build_entry()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = write_entry(text, out_dir)
    print("wrote %s (%d chars)" % (path, len(text)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
