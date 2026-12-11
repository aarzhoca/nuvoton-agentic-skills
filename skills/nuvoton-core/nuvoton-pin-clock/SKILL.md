---
name: nuvoton-pin-clock
description: Configure pin multiplexing (MFP), GPIO, and system clocks on Nuvoton NuMicro chips (M55M1, M467, NuMaker boards), including NuTool PinConfigure and ClockConfigure. Use when the user asks to route a peripheral to pins, fix a pin conflict, set up PLL/HCLK/HXT, enable a module clock, or choose a clock frequency.
---

# Nuvoton pin and clock configuration

**Supported chips:** NuMicro M55M1, M467 (v0.1 targets)
**Supported BSP versions:** not yet verified; record the BSP version in the report.

## Rule one: never invent names
Register, macro and function names differ between NuMicro series and BSP versions. Before writing any `SYS_`, `CLK_`, `GPIO_` or `*_MFP*` symbol, confirm it exists in the user's BSP:

`python scripts/find_symbol.py <bsp-folder> <symbol>`

If it is not found, do not use it. Look for the nearest real name in the BSP, or ask the user.

## Steps
1. **Confirm the part and package.** Pin availability depends on the exact part and package. Ask for the part number or board, and use the board schematic or the official datasheet pin table the user provides.
2. **Prefer the generator.** For the pin map and clock tree, recommend Nuvoton's NuTool PinConfigure and ClockConfigure (UNVERIFIED for these chips: confirm the tools list the user's part). Have the user export the generated code, then review and integrate it. If the user wants code by hand, use BSP examples as the model.
3. **Check pins.** For each signal list: pin, function, alternate-function selection, conflicts with other peripherals on the same pin, and whether the board uses the pin for something else (debug, crystal, on-board device). Report conflicts before writing code.
4. **Check clocks.** List the clock source (HIRC, HXT, LIRC, LXT, PLL), the resulting HCLK and peripheral clocks, and confirm each is within the part's documented maximum. Check that the module clock is enabled and a clock source is selected for each peripheral used, and that any required flash wait-state or power-level setting is handled by the BSP's own init sequence.
5. **Protected registers.** Many NuMicro system registers are write-protected. Follow the BSP pattern of unlocking before and locking after system-level register writes; copy the exact function names from the BSP example, verified with `find_symbol.py`.
6. **Report.** Give the pin table, the clock tree with frequencies, the code, and what you could not verify.

## Safety
- Do not drive pins that the board uses for debug or boot-mode selection without telling the user.
- Do not change clock settings that affect the debug interface or flash timing without warning that the board may become unreachable until reset.
- Frequencies and limits come from the user's official documents, not from memory.
