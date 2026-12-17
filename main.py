#!/usr/bin/env python3
"""The Pillow's Alibi: one funny line spoken by a pillow in its own defense."""

import os
from pathlib import Path

LINE = (
    "At midnight you begged me not to let you go. "
    "At 7:42 you hugged me tighter. "
    "Now it's kidnapping? Pick a story, Your Honor."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(entry_path, 0o644)
    print(LINE)


if __name__ == "__main__":
    main()
