#!/usr/bin/env python3
"""Summarize a Keil, IAR or GCC build log. Read-only.
Usage: python parse_build_log.py <logfile> [max_errors]
"""
import re
import sys
from pathlib import Path

ERR = re.compile(r"(\berror\b|Error\[|\bfatal error\b|undefined reference|Error:)", re.I)
WARN = re.compile(r"(\bwarning\b|Warning\[)", re.I)

HINTS = [
    (re.compile(r"cannot open source file|No such file or directory|fatal error:.*\.h", re.I),
     "Missing header: check include paths and that the BSP path in the project is correct."),
    (re.compile(r"undefined reference|Undefined symbol|Error\[Li005\]", re.I),
     "Unresolved symbol: a source/library file is not in the project, or the BSP driver .c file is missing."),
    (re.compile(r"device .*not (found|installed)|Nuvoton.*DFP|pack", re.I),
     "Device pack problem: install the Nuvoton device pack for this series in the IDE's pack installer."),
    (re.compile(r"region .*overflowed|will not fit in region|exceeds", re.I),
     "Memory overflow: image does not fit; check linker/scatter file for this exact part and optimization level."),
    (re.compile(r"multiple definition|duplicate symbol", re.I),
     "Duplicate definition: the same source is added twice or two startup/system files are included."),
]


def main() -> int:
    if len(sys.argv) < 2 or not Path(sys.argv[1]).is_file():
        print(__doc__)
        return 2
    limit = int(sys.argv[2]) if len(sys.argv) > 2 else 10
    lines = Path(sys.argv[1]).read_text(errors="ignore").splitlines()
    errors = [l.strip() for l in lines if ERR.search(l) and not re.search(r"0 error", l, re.I)]
    warns = [l for l in lines if WARN.search(l) and not re.search(r"0 warning", l, re.I)]
    print(f"errors: {len(errors)}  warnings: {len(warns)}")
    for l in errors[:limit]:
        print("  " + l[:200])
    seen = set()
    for l in errors:
        for pat, hint in HINTS:
            if pat.search(l) and hint not in seen:
                seen.add(hint)
                print("hint: " + hint)
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
