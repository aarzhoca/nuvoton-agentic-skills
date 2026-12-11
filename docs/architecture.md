# Architecture

## Repo layout
```
nuvoton-agentic-skills/
├─ skills/
│  ├─ nuvoton-core/             # BSP setup, toolchain, flash/debug
│  │  ├─ nuvoton-bsp-setup/
│  │  ├─ nuvoton-build-flash/   (Keil/IAR/NuEclipse/VS Code GCC, Nu-Link)
│  │  ├─ nuvoton-pin-clock/     (NuTool PinConfigure/ClockConfig)
│  │  └─ nuvoton-troubleshoot/
│  ├─ nuvoton-peripherals/      # PWM, ADC, UART, CAN, USB recipes
│  └─ nuvoton-edge-ai/
│     ├─ m55m1-model-deploy/    (TFLite -> INT8 -> Vela -> NuML)
│     └─ m55m1-benchmark/
├─ mcp/                         # v0.2: nuvoton-docs MCP
├─ shared/                      # series matrix, common tables, errata notes
├─ template/skill-template/
├─ tools/{build,validate,install}.py
├─ evals/                       # test prompts + expected behaviors
├─ .claude-plugin/{plugin.json,marketplace.json}
├─ .codex-plugin/plugin.json
├─ AGENTS.md  CONTRIBUTING.md  SECURITY.md  LICENSE  docs/
```

## Layers
1. **Skills** hold knowledge and workflows. A skill is a folder with `SKILL.md` (frontmatter `name`, `description`, then instructions) and optional `scripts/`, `references/`, `assets/`.
2. **MCP (v0.2)**: documentation search and tool actions (build, flash, debug), as NXP and TI do.
3. **Distribution**: Claude plugin marketplace, Codex plugin, and `npx skills add`.

## Design rules
- Each skill is self-contained: links and script paths stay inside its own folder (shared data is copied in by `tools/build.py`).
- Destructive actions (flash erase, option bytes, security/lock bits) require explicit user confirmation.
- Unverified commands never ship; every command was run on real hardware or marked `UNVERIFIED` and excluded from release.
- Every skill states supported chips and BSP versions.
- Keep `SKILL.md` short; long API tables go in `references/`. Deterministic work (project detection, build wrapper, log parsing) goes in `scripts/`.
- Descriptions name chips and trigger phrases ("M55M1", "NuMaker", "Nu-Link", "NuML") so agents select skills reliably.

## Open technical points (verify in Phase 1)
- Whether Claude Code discovers skills nested under category folders, or the plugin manifest must list each path. Fallback: flat `skills/` with category prefix in the name, or `tools/build.py` flattens for packaging.
- Claude marketplace follows TI's pattern: one plugin per category in `.claude-plugin/marketplace.json`, `"strict": false`, and an explicit `skills` list of each skill folder (no `plugin.json`). The first attempt (root plugin with category directories) was installable but not found in plugin discovery.
- `.codex-plugin` schema is untested; validate with OpenAI's tooling.
