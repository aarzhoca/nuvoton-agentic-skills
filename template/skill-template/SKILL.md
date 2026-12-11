---
name: skill-template
description: One or two sentences on what this skill does and when to use it. Name chips and trigger phrases, e.g. "M55M1", "NuMaker-M467", "Nu-Link", "NuML".
---

# Skill title

**Supported chips:** <e.g. M55M1, M467>
**Supported BSP versions:** <e.g. verified against ...>

## When to use
<Trigger situations.>

## Steps
1. <Step. Keep short; put long tables in `references/`.>
2. <Use `scripts/` for deterministic work.>

## Safety
- Ask the user to confirm before any destructive action (flash erase, option bytes, lock bits).
- Commands not run on real hardware must be marked `UNVERIFIED`.
