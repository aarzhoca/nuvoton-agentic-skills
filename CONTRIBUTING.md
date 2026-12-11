# Contributing

1. Copy `template/skill-template/` to `skills/<category>/<your-skill>/`.
2. Set `name` (must equal the folder name) and a `description` with chip names and trigger phrases.
3. List supported chips and BSP versions in the skill.
4. Only include commands you have run on real hardware; otherwise mark `UNVERIFIED`.
5. Add at least one prompt to `evals/prompts.md`.
6. Run `python tools/validate.py`, then open a PR.

Do not contribute BSP source, datasheet excerpts, or anything you lack the right to redistribute.
