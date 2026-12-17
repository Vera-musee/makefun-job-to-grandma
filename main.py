#!/usr/bin/env python3
"""job-to-grandma — one-line entry."""
import os
from pathlib import Path
# Invisible shelves translate the cloud; the sneeze is the laugh.
LINE = 'I am a cloud engineer, dear: I rent invisible shelves to companies and panic when a shelf sneezes.'
assert 0 < len(LINE) <= 200 and "\n" not in LINE
assert LINE == LINE.strip()
out = Path(os.environ.get("OUTPUT_DIR") or os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out.mkdir(parents=True, exist_ok=True)
(out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
print(LINE)
