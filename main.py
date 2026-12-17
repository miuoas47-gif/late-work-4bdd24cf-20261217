#!/usr/bin/env python3
"""Write a one-line excuse for being late to work."""

import os
from pathlib import Path

ENTRY = "Sorry, I put my keys somewhere very safe last night and successfully outsmarted myself this morning."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
