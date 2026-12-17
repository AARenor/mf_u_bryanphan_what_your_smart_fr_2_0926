"""Write one short smart-fridge line for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "Fourth time tonight. I've started naming the cold air that leaves each time. That one was Gerald. He isn't coming back, and neither is the yogurt."


def output_directory() -> Path:
    raw = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if raw is None:
        raw = os.environ.get("OUTPUT_DIR", "/output")
    return Path(raw)


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_directory()
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
