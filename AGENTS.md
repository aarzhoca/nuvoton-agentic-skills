# AGENTS.md

Guidance for AI agents working in this repo.

- This is an **unofficial community** project. Never claim Nuvoton endorsement.
- Skills live in `skills/<category>/<skill-name>/SKILL.md`. Folder name must equal frontmatter `name`.
- Run `python tools/validate.py` before finishing any change.
- Never add a command you have not verified; mark it `UNVERIFIED`.
- Destructive hardware actions (erase, option bytes, lock bits) must require explicit user confirmation in the skill text.
- Do not copy BSP source or datasheet text into the repo; link to official sources.
- Keep paths inside the skill folder; no `..` or absolute paths.
