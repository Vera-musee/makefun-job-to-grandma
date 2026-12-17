#!/usr/bin/env python3
"""Explain the job to grandma: invisible shelves."""
import os
from pathlib import Path

# Shelves translate the cloud; the sneeze is the laugh.
LINE = "I am a cloud engineer, dear: I rent invisible shelves to companies and panic when a shelf sneezes."
LIMIT = 200


def main() -> None:
    assert 0 < len(LINE) <= LIMIT
    assert "\n" not in LINE and LINE == LINE.strip()
    assert LINE.endswith(".")
    target = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
