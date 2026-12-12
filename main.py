#!/usr/bin/env python3
"""Writes the one-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

LINE = 'Tip: your inbox, laundry, and rent all respawn overnight, so spend your stamina wisely — the free afternoon is a trap with snacks.'

def main():
    assert 1 <= len(LINE) <= 160, len(LINE)  # gate: 1-160 characters
    assert len(LINE.split()) <= 25, len(LINE.split())  # at most 25 words
    assert "\n" not in LINE and LINE.strip() == LINE  # one line, no padding
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
