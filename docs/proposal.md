# Proposal: nuvoton-agentic-skills (community)

## Goal
Let a developer install Nuvoton-specific knowledge and workflows into Claude Code, Codex, Copilot or similar agents with a single command, so the agent stops guessing at NuMicro BSP and tool details.

## Problem
Generic LLMs hallucinate register and API names, mix up NuMicro series, and don't know the Nu-Link, NuTool or NuML flows.

## Landscape (from our research)
- **NXP** ships official skills plus MCP (documentation MCP, IDE-integrated agent skills in MCUXpresso for VS Code).
- **TI** ships an official `ti-agentic-skills` repo with category layout, template, build/validate tools, Claude marketplace entry.
- **STMicro**: only community skills found.
- **Nuvoton**: nothing found. A package would be early. Best-fit pattern: NXP's (skills for workflows + MCP for docs/tool actions) with TI's repo layout and packaging.

## Positioning (decision)
**Community-first.** Published under a personal/community account, clearly labeled unofficial, with a name and README that do not imply endorsement. Only redistribute content we have rights to. Can migrate to an official home later if Nuvoton agrees.

## Scope v0.1
In: NuMicro M55M1 (AI), M467, one general Cortex-M series. Nuvoton already has NuML Toolkit, NuML Studio and NuEdgeWise for these.
Out: full register-level coverage, MA35D1 (MPU/Linux), MCP server.

## Success metrics
1. Install to blinking LED or running model in under 30 minutes.
2. At least 80% of a fixed set of 20 test prompts pass.
3. One customer/community pilot running.

## Risks
| Risk | Mitigation |
|---|---|
| BSP / datasheet licensing | Link to official sources instead of copying; check licenses before including any text; keep BSP out of repo |
| Skills go stale as BSP versions change | Every skill declares supported chips and BSP versions; evals re-run per BSP release |
| Skills can include scripts (supply chain) | Security review, CI script scan, no unverified commands |
| Endorsement ambiguity | "Community / unofficial" label; seek official sign-off before any rebrand |
| Wrong hardware actions (erase, option bytes) | Destructive actions require explicit user confirmation |
