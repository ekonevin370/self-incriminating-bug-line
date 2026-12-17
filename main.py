#!/usr/bin/env python3
"""Write one self-incriminating bug-report subject line to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "[URGENT] Face unlock rejected the rubber mask I bought specifically "
    "to prove face unlock could be fooled by a rubber mask"
)


def main() -> None:
    # Gate guard: the entry must be a single line of 1-200 characters.
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} characters"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
