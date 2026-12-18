"""The Pillow's Alibi: One Funny Line — make.fun entry v2.

Writes the winning one-line defense, spoken by a pillow accused of
making its owner oversleep, to entry.txt in the output directory.
"""

import os
from pathlib import Path

ENTRY = (
    "You buried your screaming 6:30 alarm under me and slept on it. "
    "I didn't silence it — you tucked it in."
)
MAX_CHARS = 160
MAX_BYTES = 160


def check_gate(line: str) -> None:
    """Raise if the line breaks the competition gate.

    The gate counts both characters and UTF-8 bytes, so a line with
    multi-byte punctuation (the em dash here costs 3 bytes) is checked
    against both limits, not just its character count.
    """
    if not line or line != line.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate is {MAX_CHARS}")
    size = len(line.encode("utf-8"))
    if size > MAX_BYTES:
        raise ValueError(f"entry is {size} bytes, gate is {MAX_BYTES}")


def main() -> None:
    check_gate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
