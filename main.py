#!/usr/bin/env python3
"""Cat's Out-of-Office: write the cat's auto-reply line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "Urgent? Meow once at the closed door. Very urgent? "
    "Meow outside it at 4:47 a.m., twice. "
    "Either way, I will pretend not to hear you."
)


def output_dir() -> Path:
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> None:
    # The gate accepts 1-200 UTF-8 characters; keep the line well inside it.
    assert 1 <= len(LINE) <= 200
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    target = target_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
