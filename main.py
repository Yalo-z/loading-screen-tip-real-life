#!/usr/bin/env python3
"""Writes the one-line entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR)."""
import os

LINE = 'Tip: your inbox, laundry, and rent all respawn overnight, so spend your stamina wisely — the free afternoon is a trap with snacks.'

def check(line):
    """Gate guards: 1-160 characters, at most 25 words, one unpadded line."""
    assert 1 <= len(line) <= 160, len(line)
    assert len(line.split()) <= 25, len(line.split())
    assert "\n" not in line and line.strip() == line
    return line


def main():
    check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)

if __name__ == "__main__":
    main()
