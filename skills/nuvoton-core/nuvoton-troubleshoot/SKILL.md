---
name: nuvoton-troubleshoot
description: Diagnose problems with Nuvoton NuMicro development (M55M1, M467, NuMaker boards, Nu-Link): debugger not detected, cannot connect or download, locked chip, build errors, missing device pack, no UART output, peripheral not working, HardFault, wrong clock. Use when something fails or behaves unexpectedly.
---

# Nuvoton troubleshooting

**Supported chips:** NuMicro M55M1, M467 (v0.1 targets)
**Status:** diagnostic steps are general and `UNVERIFIED` against specific board revisions. Ask for facts; do not guess.

## Approach
1. **Collect facts first.** Ask: exact part/board, toolchain and version, BSP version, Nu-Link model, what changed since it last worked, and the exact error text or log. Do not propose a cause before you have the error text.
2. **Pick the branch** below, change one thing at a time, and ask the user to report the result.
3. **Report** the suspected cause, the evidence, what was tried, and what is still unknown.

## Branches
**Build fails.** Use the `nuvoton-build-flash` skill's log parser if it is installed; otherwise read the first error, not the last. Common causes: wrong BSP path or include path, missing device pack for the series, a driver `.c` file not added to the project, two startup files, or a project built for a different series than the board.

**Debugger not detected.** Check USB cable and port, that the Nu-Link driver is installed, the Nu-Link firmware version against what the IDE or tool expects, and that no other tool holds the debugger. Try another port or cable before changing software.

**Cannot connect or download.** Confirm the selected device matches the chip, power and the SWD/debug connector, and that the target is not in a low-power state that disables debug. Try connecting under reset. **If the chip may be locked or the debug pins were reconfigured by firmware, do not erase or reprogram option bytes without explicit user confirmation** that names the action and warns it erases existing firmware.

**Runs but nothing happens.** Check, in order: clock source and frequency, module clock enabled, pin multiplexing for the signal, peripheral reset released, and interrupt enabled in both peripheral and NVIC. Use `nuvoton-pin-clock` to verify names against the BSP.

**No UART output.** Confirm the UART's pins and MFP selection, module clock and its source, baud rate against the actual HCLK, the terminal's port and settings, and (on NuMaker boards) which UART is routed to the virtual COM port per the user's board documentation.

**HardFault or reset loop.** Ask for the fault status registers and stack frame from the debugger, build with symbols, and look at the faulting address. Common causes: stack overflow, access to a peripheral whose clock is off, writing a protected register while locked, bad vector table, or a misaligned/null pointer.

## Safety
- No erase, option-byte change, or lock-bit change without separate explicit confirmation.
- Do not claim a cause you have not seen evidence for; say what you would check next.
