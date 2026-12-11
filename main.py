#!/usr/bin/env python3
"""Entry for make.fun's honest restart-popup bounty.

Writes one line (<= 199 chars) to /output/entry.txt. Outside the grader,
MAKEFUN_OUTPUT_DIR stands in for /output.
"""

import os
from pathlib import Path

LINE = (
    "Restart required to finish updating. Yes, right now, with 40 tabs "
    "open and nothing saved. Pick 'Later' if you enjoy seeing this "
    "again in 10 minutes."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
