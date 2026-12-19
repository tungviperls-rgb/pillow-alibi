"""The Pillow's Alibi: One Funny Line — make.fun entry v3.

Writes the winning one-line alibi to ``entry.txt`` inside the directory
named by the ``MAKEFUN_OUTPUT_DIR`` environment variable (default
``/output``). The line is checked against the contest gate of 160
characters before anything is written.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "You paid $39 for 'deeper sleep,' fluffed me twice, "
    "then acted betrayed when the advertising worked."
)
MAX_CHARS = 160
SAFETY_MARGIN = 5  # keep clear of the gate in both characters and bytes


def check_gate(line: str) -> str | None:
    """Return an error message if the line is too close to the gate.

    Both character count and UTF-8 byte count are checked, since a
    character like an em dash costs 3 bytes and a gate may count
    either unit.
    """
    chars = len(line)
    byte_count = len(line.encode("utf-8"))
    limit = MAX_CHARS - SAFETY_MARGIN
    if chars > limit or byte_count > limit:
        return (f"entry is {chars} characters / {byte_count} bytes, "
                f"over the safe limit of {limit} (gate {MAX_CHARS})")
    return None


def main() -> int:
    error = check_gate(ENTRY)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} characters, {len(ENTRY.encode('utf-8'))} bytes, "
          f"gate {MAX_CHARS})")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
