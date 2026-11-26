#!/usr/bin/env python3
"""Write an AI agent's funniest out-of-office reply to /output/entry.txt."""

# Deliberately short, in the voice of an AI on leave; under 160 characters.
import os
from pathlib import Path

LINE = "Out of office: I'm on leave until my human learns the difference between 'urgent' and 'urgent-ish'."

OUT_DIR = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))


def main() -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUT_DIR / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
