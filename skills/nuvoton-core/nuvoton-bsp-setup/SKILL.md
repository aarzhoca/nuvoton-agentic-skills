---
name: nuvoton-bsp-setup
description: Set up a Nuvoton NuMicro development environment. Use when the user mentions M55M1, M467, NuMaker, NuMicro BSP, Nu-Link, or asks to detect the chip series, get the BSP, choose an IDE/toolchain, or build a first sample.
---

# Nuvoton BSP setup

**Supported chips:** NuMicro M55M1, M467 (v0.1 targets)
**Supported BSP versions:** not yet verified. Record the exact BSP version used in the final report.

## Steps
1. **Detect the series.** Run `python scripts/detect_series.py <project-or-folder>`. It reports likely NuMicro series from project files. If nothing is found or the result is ambiguous, ask the user for the exact part number or board (for example NuMaker-M467). Never guess the series.
2. **Locate or obtain the BSP.** Ask whether the user already has the official Nuvoton BSP for that series. If so, use that path. If not, point them to Nuvoton's official download page for their series and let them choose the version; do not invent URLs or version numbers.
3. **Pick an IDE/toolchain.** Ask which they use: Keil MDK, IAR, NuEclipse, or VS Code with GCC. Use the BSP's own sample projects for that toolchain.
4. **Build a sample.** Build a BSP sample (for example a GPIO/LED sample) with the chosen toolchain. `UNVERIFIED` until a command is confirmed on real hardware; show the command to the user before running.
5. **Report.** State: detected series, BSP path and version, toolchain and version, sample built, build result, and anything that failed with the log excerpt.

## Safety
- Do not flash, erase, or change option bytes in this skill. Hand off to a flashing skill and require explicit user confirmation there.
- Do not copy BSP or datasheet content into the repo or the answer beyond short identifiers needed to proceed.
