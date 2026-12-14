#!/usr/bin/env python3
"""Write the one-line entry for the Life With AI Assistants bounty."""

import os
from pathlib import Path

LINE = (
    "My AI assistant apologized so sincerely for getting it wrong "
    "that I ended up comforting it, then doing the task myself."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
