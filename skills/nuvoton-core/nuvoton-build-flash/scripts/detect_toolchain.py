#!/usr/bin/env python3
"""Detect which toolchain a NuMicro project uses. Read-only.
Usage: python detect_toolchain.py <project-folder>
"""
import sys
from pathlib import Path

MARKERS = {
    "Keil MDK": ("*.uvprojx", "*.uvproj"),
    "IAR EWARM": ("*.ewp",),
    "NuEclipse/Eclipse": (".cproject",),
    "CMake/GCC": ("CMakeLists.txt",),
    "Make/GCC": ("Makefile",),
}
SKIP = {".git", "node_modules", "__pycache__"}


def main() -> int:
    if len(sys.argv) != 2 or not Path(sys.argv[1]).is_dir():
        print(__doc__)
        return 2
    root = Path(sys.argv[1])
    found = {}
    for name, patterns in MARKERS.items():
        hits = []
        for pat in patterns:
            for p in root.rglob(pat):
                if not SKIP.intersection(p.parts):
                    hits.append(p.relative_to(root))
        if hits:
            found[name] = hits[:5]
    if not found:
        print("No known project files found. Ask the user which toolchain they use.")
        return 1
    for name, hits in found.items():
        print(f"{name}: " + ", ".join(str(h) for h in hits))
    if len(found) > 1:
        print("Multiple toolchains detected. Ask the user which one to use.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
