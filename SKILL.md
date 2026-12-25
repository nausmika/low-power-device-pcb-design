---
name: low-power-device-pcb-design
description: Low Power Device PCB Design. Design circuit boards for battery-powered and energy-saving devices, from the first conversation to a checked manufacturing order, with energy use as a leading criterion in every part and circuit choice. Covers requirements, energy budget, part selection, simulation before layout, layout, independent checks, BOM/CPL and rotation checks, ordering, and first power-up. Use whenever the user wants to design, revise, audit, cost or order a PCB, schematic, sensor node, IoT, wearable or battery device, or asks about sleep current, battery life, Gerber, BOM, CPL, EasyEDA, KiCad or JLCPCB, including Thai requests such as "ออกแบบ PCB", "ทำบอร์ด", "บอร์ดประหยัดพลังงาน", "สั่งบอร์ด", even if they do not mention low power.
---

# Low Power Device PCB Design

Take a device from an idea to a board that can be ordered with confidence. Two principles drive the work:

1. **Energy is a leading criterion from the first conversation.** Sleep current is set by the choice of parts and topology, and is expensive to fix after layout.
2. **Evidence before money.** A wrong pinout or rotated part can waste a whole batch, so each gate needs proof, not "it looks right".

## Order of priorities

When choices conflict, decide in this order and tell the user what was traded:

1. Safety and correct function, including battery and fault protection
2. Energy use, in sleep and per working cycle
3. Reliability in the real environment
4. Availability and total cost
5. Size and appearance

If the device is always mains powered, say that low power matters less and move it down the list.

## Gates

If a circuit, part or footprint changes, repeat every gate after it.

1. **Talk through the requirements.** Purpose, power source and connector, battery capacity, target battery life, wake-up interval, sensors, radio, cable lengths, temperature and moisture, size, quantity, budget, and what the user can solder. Ask only what changes the design, and propose sensible defaults.
2. **Set the energy budget.** Before choosing parts, turn the battery-life target into an average-current limit and split it between blocks. Follow `references/low-power.md`.
3. **Choose architecture and parts.** Compare at least two options for each block that is always powered. Record quiescent, shutdown and leakage current, at the highest working temperature, from the datasheet of the exact part to be ordered. Similar part names from different makers can differ in pinout and limits.
4. **Simulate the whole circuit before layout.** Include normal work, sleep, switched loads off, low battery, inrush, temperature limits and every fault the design claims to survive. Compare the result with the energy budget. If it misses, go back to gate 3.
5. **Check stock and price live.** Compare total cost including assembly fees per part type. Do not remove protection to save a fee, or accept a cheaper part that breaks the energy budget without the user's agreement.
6. **Layout.** Use official footprints. Generate the board, schematic picture, BOM and CPL from one source so they cannot disagree. Follow `references/layout-and-protection.md`.
7. **Check independently.** Read the saved board file back with separate code. Confirm layout nets = schematic nets = simulation netlist, no unconnected pads, continuous ground, and a clear antenna area. Run `scripts/check_board.py`.
8. **DRC** with the chosen manufacturer's rules and rebuilt copper pours, to zero errors. Fix the layout instead of relaxing the rule.
9. **BOM and CPL.** Run `scripts/check_fab.py`, then view every polarised part in the manufacturer's preview.
10. **Adversarial review.** Re-read the design trying to prove it wrong. Use a separate reviewer if the user agrees. State which risks only a real board can settle.
11. **Order.** Follow `references/ordering.md`. The user logs in, accepts terms, pays and gives the final placement approval.
12. **First power-up and measurement.** Follow `references/bring-up.md`. Measure sleep current and compare it with the budget, then record what was learned.

## Report energy with every design

| Block | Sleep current | Active current | Active time per cycle | Average | Source |
|---|---|---|---|---|---|

Below the table give the total average, the estimated battery life, the assumptions, and the largest consumer with one way to reduce it. In "Source" write measured, simulated, datasheet typical, datasheet maximum or assumed. Never present a simulated or typical value as a measurement.

## Scripts

They need only Python 3 and write nothing. Set `PYTHONUTF8=1` on Windows.

```
python scripts/check_board.py board.kicad_pcb [--min-gap 0.15]
python scripts/check_fab.py board.kicad_pcb bom.csv cpl.csv [--footprints DIR]
```

- `check_board.py` lists sides, the smallest gaps between pads of different nets, and nets with one pad. It does not check tracks, vias or pours.
- `check_fab.py` cross-checks the reference designators in the board, BOM and CPL. It tests rotations when `DIR` holds EasyEDA component JSON named `<LCSC code>.json`. It expects JLCPCB column names: `Designator`, `JLCPCB Part #`, `Mid X`, `Mid Y`, `Layer`, `Rotation`. "NOT CHECKED" is not a pass: compare those parts by eye.

## Working habits

- Match the user's language and level. Lead with the answer and show pictures of both sides of the board at decisions.
- When the user questions something they see, inspect that exact spot in the file before answering.
- Give each revision a new name everywhere: files, silkscreen, documents and online project. Say which is current.
- When a check and a drawing disagree, find out which is wrong before changing either.
- Ask before deleting, downloading, paying or messaging anyone. Do not bypass logins, blocks or CAPTCHAs.
- Keep names, addresses, order numbers and account details out of design files and public posts.
