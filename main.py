#!/usr/bin/env python3
"""Write the one-line late excuse to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Sorry I'm late; a goose owned the crosswalk for 4 full minutes, "
    "and legally, it had the right of way."
)


def output_path() -> Path:
    entry_out = os.environ.get("ENTRY_OUT", "").strip()
    if entry_out:
        target = Path(entry_out)
        if target.suffix == ".txt" or target.is_file():
            return target
        return target / "entry.txt"
    default_dir = Path("/output")
    if default_dir.is_dir() and os.access(default_dir, os.W_OK):
        return default_dir / "entry.txt"
    return Path.cwd() / "entry.txt"


def main() -> None:
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
