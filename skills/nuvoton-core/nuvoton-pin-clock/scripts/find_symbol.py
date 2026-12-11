#!/usr/bin/env python3
"""Check whether a symbol (register, macro or function) exists in a BSP.
Read-only. Prints up to 20 matching lines.
Usage: python find_symbol.py <bsp-folder> <symbol>
Exit code 0 if found, 1 if not found.
"""
import re
import sys
from pathlib import Path

EXTS = {".h", ".c", ".inc"}
MAX_HITS = 20


def main() -> int:
    if len(sys.argv) != 3 or not Path(sys.argv[1]).is_dir():
        print(__doc__)
        return 2
    root, symbol = Path(sys.argv[1]), sys.argv[2]
    pat = re.compile(r"\b" + re.escape(symbol) + r"\b")
    hits = 0
    for p in root.rglob("*"):
        if p.suffix.lower() not in EXTS or not p.is_file():
            continue
        try:
            for n, line in enumerate(p.read_text(errors="ignore").splitlines(), 1):
                if pat.search(line):
                    print(f"{p.relative_to(root)}:{n}: {line.strip()[:160]}")
                    hits += 1
                    if hits >= MAX_HITS:
                        return 0
        except OSError:
            continue
    if hits == 0:
        print(f"'{symbol}' not found in {root}. Do not use it; find the real name in the BSP.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
