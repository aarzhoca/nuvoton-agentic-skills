# Implementation steps

1. [ ] Create the GitHub repo (community account, public or private TBD), BSD-3-Clause, with AGENTS.md, CONTRIBUTING.md, SECURITY.md. *(scaffolded locally; push pending GitHub access)*
2. [x] Write `template/skill-template/SKILL.md` and `tools/validate.py` (folder name == `name`, description exists, no paths outside the skill folder).
3. [x] Write the first skill `nuvoton-bsp-setup`: detect chip series, locate or clone BSP, pick IDE/toolchain, build a sample, report result. *(draft; commands UNVERIFIED until run on hardware)*
4. [ ] Add scripts for deterministic work: project detection (started: `detect_series.py`), build wrapper, log parsing. Keep SKILL.md short; API tables in `references/`.
5. [ ] Write descriptions with chip names and trigger phrases so agents select skills reliably.
6. [ ] Build `evals/` with real prompts ("blink an LED on NuMaker-M467", "deploy my INT8 model to M55M1"); test each in Claude Code and Codex on real boards. *(seed prompts written)*
7. [ ] Verify and finalize `.claude-plugin/marketplace.json` and `.codex-plugin/plugin.json`; test install locally.
8. [x] Add CI running validate plus a secrets/script scan on each PR. *(validate wired; secrets scan to add)*
9. [ ] Release v0.1: quick-start README in English and Chinese, then run the pilot.

## Phase 2 status
- [x] `nuvoton-build-flash` drafted (detect_toolchain.py, parse_build_log.py); commands UNVERIFIED.
- [x] `nuvoton-pin-clock` drafted (find_symbol.py to verify BSP names); NuTool usage UNVERIFIED.
- [x] `nuvoton-troubleshoot` drafted.
- [ ] Run each skill on a real M467 / M55M1 board and replace UNVERIFIED items.
- [ ] Grow evals from 15 to 20 prompts and record results per agent.
