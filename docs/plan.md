# Plan

| Phase | Weeks | Deliverables |
|---|---|---|
| 0. Align | 1 | Positioning (community, done), repo name/owner, target series, licensing check, owners |
| 1. Skeleton | 2 | Repo, template, validate script, CI, 1 skill (`nuvoton-bsp-setup`) |
| 2. Core | 3-5 | Build/flash, pin-clock, troubleshoot; 20-prompt eval set |
| 3. AI | 6-8 | `m55m1-model-deploy`, benchmark skill, demo video |
| 4. Pilot | 9-10 | 2-3 users/customers, feedback, fixes, v0.1 tag |
| 5. Extend | 11+ | Docs MCP, more series, Chinese-language descriptions |

## Exit criteria per phase
- **1**: `python tools/validate.py` passes in CI; bsp-setup runs end to end on one board.
- **2**: >= 80% of 20 eval prompts pass on real boards.
- **3**: INT8 model runs on M55M1 following only the skill.
- **4**: pilot feedback triaged; v0.1 tagged with quick-start in English and Chinese.
