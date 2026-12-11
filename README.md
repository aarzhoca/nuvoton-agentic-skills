# nuvoton-agentic-skills (community)

> **Unofficial community project.** Not affiliated with, endorsed by, or supported by Nuvoton Technology Corporation. "Nuvoton", "NuMicro", "Nu-Link" and related names belong to their owners and are used only to describe compatibility.

Agent skills that give AI coding agents (Claude Code, Codex, Copilot, and others that read `SKILL.md`) reliable, Nuvoton-specific knowledge and workflows, so they stop guessing at NuMicro BSP, tool and flow details.

## Status

v0.1 in development. Targets: **NuMicro M55M1** (edge AI), **M467**, and one general Cortex-M series.
Out of scope for v0.1: full register-level coverage, MA35D1 (MPU/Linux), and a docs MCP server (planned v0.2).

## Layout

```
skills/            # skills grouped by category (nuvoton-core, nuvoton-peripherals, nuvoton-edge-ai)
template/          # starting point for a new skill
tools/validate.py  # structure and safety checks run in CI
evals/             # fixed test prompts and expected behaviors
docs/              # proposal, plan, architecture, implementation steps
```

## Docs

- [Proposal](docs/proposal.md)
- [Plan](docs/plan.md)
- [Architecture](docs/architecture.md)
- [Implementation steps](docs/implementation-steps.md)

## Validate

```powershell
python tools/validate.py
```

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md) and [SECURITY.md](SECURITY.md). License: BSD-3-Clause.
