#!/usr/bin/env python3
"""Writes the one calm status line for the 3 A.M. outage page."""
import os

LINE = (
    "Production fell over at 3:01; we caught it at 3:02, your data never "
    "left the building, and the fix is boring. Update 3:15."
)


def main():
    assert 1 <= len(LINE) <= 140, "line outside the 1-140 gate"
    assert "  " not in LINE and "\n" not in LINE
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
