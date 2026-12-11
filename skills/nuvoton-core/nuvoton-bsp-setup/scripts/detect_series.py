#!/usr/bin/env python3
"""Detect likely NuMicro series from files in a project folder.

Read-only: scans text files for series identifiers and prints counts.
Usage: python detect_series.py <folder>
"""
import re
import sys
from pathlib import Path

# Heuristic patterns; extend as series are added. Matches are hints, not proof.
PATTERNS = {
    "M55M1": re.compile(r"M55M1", re.I),
    "M467": re.compile(r"M46[0-9]", re.I),
}
EXTS = {".c", ".h", ".uvprojx", ".uvoptx", ".ewp", ".cmake", ".txt", ".json", ".ld", ".s", ".md"}
MAX_BYTES = 1_000_000


def main() -> int:
    if len(sys.argv) != 2:
        print(__doc__)
        return 2
    root = Path(sys.argv[1])
    if not root.is_dir():
        print(f"not a folder: {root}")
        return 2
    counts = {k: 0 for k in PATTERNS}
    for p in root.rglob("*"):
        if not p.is_file() or p.suffix.lower() not in EXTS:
            continue
        try:
            if p.stat().st_size > MAX_BYTES:
                continue
            text = p.read_text(errors="ignore")
        except OSError:
            continue
        for name, pat in PATTERNS.items():
            counts[name] += len(pat.findall(text))
    found = {k: v for k, v in counts.items() if v}
    if not found:
        print("No known NuMicro series found. Ask the user for the part number or board.")
        return 1
    for name, n in sorted(found.items(), key=lambda kv: -kv[1]):
        print(f"{name}: {n} matches")
    if len(found) > 1:
        print("Ambiguous: multiple series matched. Confirm with the user.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
