---
name: nuvoton-build-flash
description: Build and flash firmware for Nuvoton NuMicro chips (M55M1, M467, NuMaker boards) using Keil MDK, IAR, NuEclipse or a GCC/CMake project and a Nu-Link debugger. Use when the user asks to compile, build, download, program, flash, or run a NuMicro project, or to read a build log.
---

# Nuvoton build and flash

**Supported chips:** NuMicro M55M1, M467 (v0.1 targets)
**Supported BSP versions:** not yet verified; record the BSP version in the report.
**Status:** every command below is `UNVERIFIED` until run on real hardware. Show each command to the user before running it.

## Steps
1. **Detect the toolchain.** Run `python scripts/detect_toolchain.py <project-folder>`. It reports Keil (`.uvprojx`), IAR (`.ewp`), NuEclipse/Eclipse (`.project`/`.cproject`), or GCC (`CMakeLists.txt`/`Makefile`). If several or none match, ask the user which one they use.
2. **Confirm the target.** Confirm the exact part or board with the user (see `nuvoton-bsp-setup`). Do not build for a guessed device.
3. **Build** with the project's own command line, after showing it to the user:
   - Keil: `UV4 -b <project>.uvprojx -j0 -o <log>` (UNVERIFIED; UV4 must be on PATH or called by full path).
   - IAR: `IarBuild <project>.ewp -build <configuration>` (UNVERIFIED).
   - GCC/CMake/Make: the project's documented `cmake --build` or `make` command.
   - NuEclipse: build in the IDE, or export the build log and parse it.
4. **Read the log.** Run `python scripts/parse_build_log.py <logfile>` for error/warning counts and the first errors with hints. If the log fails to build, switch to `nuvoton-troubleshoot`.
5. **Flash (only after explicit confirmation).** Tell the user which tool and which action will run, then wait for a clear yes. Options, in order of preference:
   - Download from the IDE's debugger with a Nu-Link (Keil/IAR/NuEclipse).
   - NuMicro ICP Programmer or the Nu-Link command-line tool, if the user has them installed.
   - OpenOCD with Nuvoton support, if the user already uses it. UNVERIFIED.
6. **Verify.** Ask the user to confirm the expected behavior (LED, UART output). Report: toolchain and version, device, build result, flash tool used, outcome.

## Safety
- Building and reading logs need no confirmation. **Flashing does.**
- Never mass-erase, change CONFIG/option bytes, enable security lock, or change boot mode without a separate, explicit confirmation that names the action and warns it can lock the chip or erase existing firmware.
- Do not invent tool paths, device names or flags. If a tool is not found, ask the user where it is installed.
