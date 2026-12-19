#!/usr/bin/env python3
"""The Pillow's Alibi: One Funny Line — make.fun entry v5.

Writes the winning one-line entry to entry.txt inside the directory named
by the MAKEFUN_OUTPUT_DIR environment variable (default /output), after
checking it against the 160-character gate with a safety margin of 5 in
both characters and UTF-8 bytes.
"""

import os
import sys

ENTRY = (
    "I'm 90% feathers. You're 100% the voice that said "
    "'5 more minutes' at 7:00, 7:09, and 7:18."
)
GATE = 160
MARGIN = 5


def main() -> int:
    chars = len(ENTRY)
    byte_count = len(ENTRY.encode("utf-8"))
    if "\n" in ENTRY:
        print("Entry must be a single line.", file=sys.stderr)
        return 1
    if chars > GATE - MARGIN or byte_count > GATE - MARGIN:
        print(
            f"Entry too long: {chars} chars / {byte_count} bytes "
            f"(limit {GATE - MARGIN} with margin).",
            file=sys.stderr,
        )
        return 1

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    print(ENTRY)
    print(f"chars={chars} bytes={byte_count} gate={GATE} margin={MARGIN}")
    print(f"wrote {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
