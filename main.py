#!/usr/bin/env python3
"""Bitcoin Price Call: One Number, One Case.

Writes a single 280-character-max BTC/USD forecast for 21:00 WIB
(14:00 UTC) on 5 December 2026 to $MAKEFUN_OUTPUT_DIR/entry.txt,
then reads it back and verifies the competition gate (1-280 chars).

Stdlib only. No network access, no arguments, no secrets.
"""

import os
import sys

ENTRY = (
    "Bitcoin: $54,100 at 21:00 WIB 5 Dec 2026. After the 3 Dec flush "
    "from $59,251 to $52,509 (-11% in 18 hours), BTC has based above "
    "$52,000 for 12 hours; a 23.6% retracement of that $6,700 drop "
    "targets $54,100, with $50,000 holding as floor. Invalid if BTC "
    "closes below $50,000."
)

MIN_CHARS = 1
MAX_CHARS = 280


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("error: MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")

    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    # Read-back verification: the gate checks 1-280 characters.
    with open(path, "r", encoding="utf-8") as fh:
        written = fh.read()

    if written != ENTRY:
        print("error: entry.txt does not match the entry text", file=sys.stderr)
        return 1
    if not written.strip():
        print("error: entry is only whitespace", file=sys.stderr)
        return 1
    if not (MIN_CHARS <= len(written) <= MAX_CHARS):
        print(
            f"error: entry is {len(written)} characters, "
            f"outside the {MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1

    print(f"wrote {path} ({len(written)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
