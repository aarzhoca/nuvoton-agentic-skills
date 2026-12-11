#!/usr/bin/env python3
"""Validate skills: folder name == frontmatter name, description present,
no links/paths escaping the skill folder. Exit 1 on any error."""
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FM = re.compile(r"\A---\r?\n(.*?)\r?\n---\r?\n", re.S)
ESCAPE = re.compile(r"(\]\(|\s)(\.\./|[A-Za-z]:[\\/]|/(?:usr|home|etc|tmp|Users)/)")


def frontmatter(text):
    m = FM.match(text)
    if not m:
        return None
    out = {}
    for line in m.group(1).splitlines():
        if ":" in line and not line.startswith(" "):
            k, v = line.split(":", 1)
            out[k.strip()] = v.strip()
    return out


def main() -> int:
    errors = []
    skills = [p for p in (ROOT / "skills").rglob("SKILL.md")]
    if not skills:
        errors.append("no skills found under skills/")
    for md in skills:
        folder = md.parent
        rel = md.relative_to(ROOT)
        text = md.read_text(encoding="utf-8")
        fm = frontmatter(text)
        if fm is None:
            errors.append(f"{rel}: missing frontmatter")
            continue
        if fm.get("name") != folder.name:
            errors.append(f"{rel}: name '{fm.get('name')}' != folder '{folder.name}'")
        if not fm.get("description"):
            errors.append(f"{rel}: missing description")
        for f in [md, *folder.rglob("*.md")]:
            if ESCAPE.search(f.read_text(encoding="utf-8")):
                errors.append(f"{f.relative_to(ROOT)}: path points outside skill folder")
    for e in errors:
        print("ERROR", e)
    print(f"{len(skills)} skill(s) checked, {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
