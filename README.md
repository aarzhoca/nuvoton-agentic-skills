# Nuvoton Agentic Skills (community)

Bring Nuvoton NuMicro development workflows into your AI coding agent.

> **Unofficial community project.** Not affiliated with, endorsed by, or supported by Nuvoton Technology Corporation. "Nuvoton", "NuMicro", "Nu-Link", "NuMaker" and related names belong to their owners and are used only to describe compatibility.

Generic LLMs hallucinate register and API names, mix up NuMicro series, and don't know the Nu-Link, NuTool or NuML flows. These skills give agents (Claude Code, and other agents that read `SKILL.md`) verified, Nuvoton-specific instructions so they stop guessing.

The layout and packaging follow [TI Agentic Skills](https://github.com/TexasInstruments/ti-agentic-skills): skills grouped by category, one Claude Code plugin per category, a skill template, and validation tools. The pairing of skills with a documentation MCP server follows NXP's approach.

## What is available today?

| Component | Status | Notes |
|---|---|---|
| Core skills (`nuvoton-core-skills`) | Preview | `nuvoton-bsp-setup`, `nuvoton-build-flash`, `nuvoton-pin-clock`, `nuvoton-troubleshoot`; commands are `UNVERIFIED` until run on real boards |
| Peripheral recipes (PWM, ADC, UART, CAN, USB) | Planned | Phase 2 |
| Edge AI skills (`m55m1-model-deploy`, `m55m1-benchmark`) | Planned | Phase 3 |
| Nuvoton documentation MCP server | Planned (v0.2) | Not available yet; see [MCP](#mcp-documentation-server) |

**Targets for v0.1:** NuMicro M55M1 (edge AI), M467, and one general Cortex-M series.
**Out of scope for v0.1:** full register-level coverage, MA35D1 (MPU/Linux), MCP server.

## Get started

### Install as a Claude Code plugin

The marketplace has one plugin per category.

```text
/plugin marketplace add aarzhoca/nuvoton-agentic-skills
/plugin install nuvoton-core-skills@nuvoton-agentic-skills
```

If you added the marketplace earlier and the plugin is missing, refresh it first:

```text
/plugin marketplace update nuvoton-agentic-skills
```

### Install individual skills with the Skills CLI

UNVERIFIED for this repo; the command shape is the one TI documents for its repo.

```powershell
npx skills add aarzhoca/nuvoton-agentic-skills --list
npx skills add aarzhoca/nuvoton-agentic-skills --skill nuvoton-bsp-setup -a claude-code
```

### Install from a local checkout

```powershell
git clone https://github.com/aarzhoca/nuvoton-agentic-skills.git
```

Then copy a skill folder from `skills/<category>/<skill-name>/` into your agent's skills directory (for Claude Code, `.claude/skills/` in your project or `~/.claude/skills/`). A `tools/install.py` helper, like TI's `tools/install.sh`, is planned.

### Other agents

Codex: a `.codex-plugin/plugin.json` manifest is included but untested. Other agents: support depends on whether the agent reads Agent Skills (`SKILL.md`) folders.

## MCP (documentation server)

Planned for v0.2 as `mcp/nuvoton-docs`: search and retrieval of publicly available Nuvoton documentation, plus tool actions such as build, flash and debug, similar to TI's Processor SDK Documentation MCP and NXP's documentation MCP. Nothing is installed or configured by the skills today. Until then, skills link to official Nuvoton sources and do not copy BSP or datasheet content.

## Repository structure

```
skills/            # skills by category: nuvoton-core, nuvoton-peripherals, nuvoton-edge-ai
mcp/               # v0.2: nuvoton-docs MCP server (planned)
shared/            # series matrix, common tables, errata notes (planned)
template/          # starting point for a new skill
tools/             # validate.py today; build.py and install.py planned
evals/             # fixed test prompts and expected behaviors
docs/              # proposal, plan, architecture, implementation steps
.claude-plugin/    # Claude Code marketplace
.codex-plugin/     # Codex manifest (untested)
```

## Docs

- [Proposal](docs/proposal.md)
- [Plan](docs/plan.md)
- [Architecture](docs/architecture.md)
- [Implementation steps](docs/implementation-steps.md)

## Build and contribute a new skill

1. Copy `template/skill-template/` to `skills/<category>/<your-skill>/`.
2. Set `name` (equal to the folder name) and a `description` with chip names and trigger phrases ("M55M1", "NuMaker", "Nu-Link", "NuML").
3. State supported chips and BSP versions. Only include commands run on real hardware; mark others `UNVERIFIED`.
4. Add the skill path to the category's plugin entry in `.claude-plugin/marketplace.json`.
5. Add prompts to `evals/prompts.md`.
6. Validate locally, then open a PR.

```powershell
python tools/validate.py
```

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Compatibility and requirements

- Skills follow the Agent Skills layout (`SKILL.md` with `name` and `description` frontmatter).
- Helper scripts need Python 3.
- You supply the official Nuvoton BSP and your toolchain (Keil MDK, IAR, NuEclipse, or VS Code with GCC) and Nu-Link hardware. This repo does not redistribute them.

## Security and responsible use

Skills can include scripts that agents run. Review a skill before installing it. Destructive device actions (flash erase, option bytes, lock bits) must require explicit user confirmation. See [SECURITY.md](SECURITY.md) to report issues privately.

## License

BSD 3-Clause. See [LICENSE](LICENSE).
