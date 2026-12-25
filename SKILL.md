---
name: low-power-device-pcb-design
description: Low Power Device PCB Design. Design circuit boards for battery-powered and energy-saving devices, from the first conversation to a checked manufacturing order, with energy use as a leading criterion in every part and circuit choice. Covers requirements, energy budget, part selection, simulation before layout, layout, independent checks, BOM/CPL and rotation checks, ordering, and first power-up. Use whenever the user wants to design, revise, audit, cost or order a PCB, schematic, sensor node, IoT, wearable or battery device, or asks about sleep current, battery life, Gerber, BOM, CPL, EasyEDA, KiCad or JLCPCB, including Thai requests such as "ออกแบบ PCB", "ทำบอร์ด", "บอร์ดประหยัดพลังงาน", "สั่งบอร์ด", even if they do not mention low power.
---

# Low Power Device PCB Design

Take a device from an idea to a board that can be ordered with confidence. Three principles drive the work:

1. **Energy is a leading criterion from the first conversation.** Sleep current is set by the choice of parts and topology, and is expensive to fix after layout.
2. **Evidence before money.** A wrong pinout or rotated part can waste a whole batch, so each gate needs proof, not "it looks right".
3. **Lead, do not wait to be asked.** The user may not know about pin leakage, a back-powered sensor or an ageing battery. Raise what matters in plain words, with a default they can accept.

## Order of priorities

When choices conflict, decide in this order and tell the user what was traded:

1. Safety and correct function, including battery and fault protection
2. Energy use, in sleep and per working cycle
3. Reliability in the real environment
4. Availability and total cost
5. Size and appearance

If the device is always mains powered, say that low power matters less and move it down the list.

## Gates

Twelve gates in four stages. Finish each stage with its deliverable before starting the next. If a circuit, part or footprint changes, repeat every gate after it that depends on the change, including the budget. For an audit or a small question, enter at the relevant gate and say which earlier ones were not checked.

### Stage A: Understand. Deliverable: agreed requirements and an energy budget

1. **Requirements, led by you.** Purpose, power source and connector, target battery life, storage time, how often it measures and how often it sends, sensors, radio, cables, temperature and moisture, housing, quantity, budget, who services it, and what the user can solder. Read `references/lead-the-user.md`, raise the 3 to 6 topics that matter most here, and propose defaults.
2. **Energy budget.** Before choosing parts, turn the battery-life target into an average-current limit and split it between blocks. Include a bad-network day, storage and derated capacity. Follow `references/low-power.md` and run `scripts/energy_budget.py`. If the target is impossible, say so now and offer choices: larger battery, fewer transmissions, or shorter life.

### Stage B: Design the circuit. Deliverable: parts list, power-state map and a simulation that meets the budget

3. **Architecture and parts.** Compare at least two options for each block that is always powered. Record quiescent, shutdown and leakage current, at the highest working temperature, from the datasheet of the exact part to be ordered. Similar part names from different makers can differ in pinout and limits. Look for the maker's application note on each risky block; `references/sources.md` says how.
4. **Power-state map.** Fill in the table below for every rail and every microcontroller pin, used or not. No cell may stay "unknown". This finds floating inputs, back-powered parts and resistors that waste current, before any layout exists.
5. **Simulate the whole circuit.** Include normal work, sleep, switched loads off, low battery with high internal resistance, inrush, temperature limits and every fault the design claims to survive. If the result misses the budget, go back to gate 3.
6. **Stock and price, live.** Compare total cost including assembly fees per part type. Do not remove protection to save a fee, or accept a cheaper part that breaks the energy budget without the user's agreement.

### Stage C: Build the board file. Deliverable: checked manufacturing files

7. **Layout.** Use official footprints. Generate the board, schematic picture, BOM and CPL from one source so they cannot disagree. Follow `references/layout-and-protection.md`. Include the current-measuring link.
8. **Independent check.** Read the saved board file back with separate code. Confirm layout nets = schematic nets = simulation netlist, no unconnected pads, continuous ground, and a clear antenna area. Run `scripts/check_board.py`.
9. **DRC, BOM and CPL.** Run DRC with the chosen manufacturer's rules and rebuilt copper pours, to zero errors; fix the layout instead of relaxing the rule. Run `scripts/check_fab.py`, then view every polarised part in the manufacturer's preview.
10. **Adversarial review.** Re-read the design trying to prove it wrong. Go through every topic in `references/lead-the-user.md` and mark it decided, to be measured, or not applicable with a reason. Use a separate reviewer if the user agrees. State which risks only a real board can settle.

### Stage D: Order, measure, learn. Deliverable: measured values beside the budget

11. **Order.** Follow `references/ordering.md`. The user logs in, accepts terms, pays and gives the final placement approval.
12. **First power-up and measurement.** Follow `references/bring-up.md`. Compare measured sleep current and one full cycle with the budget. Explain every large difference, and carry the lesson into the next revision.

## Power-state map

| Pin or rail | Connected to | Reset | Active | Sleep | Held by | Path for current in sleep |
|---|---|---|---|---|---|---|

For each row ask: is the level defined, can current flow through a resistor or into an unpowered part, and is this pin able to wake the chip if it must?

## Report energy with every design

| Block | Sleep current | Active current | Active time per cycle | Average | Source |
|---|---|---|---|---|---|

Below the table give the total average, the estimated battery life, the assumptions, and the largest consumer with one way to reduce it. In "Source" write measured, simulated, datasheet typical, datasheet maximum or assumed. Never present a simulated or typical value as a measurement.

## Scripts

They need only Python 3 and write nothing. Set `PYTHONUTF8=1` on Windows.

```
python scripts/energy_budget.py budget.json
python scripts/energy_budget.py --pulse-cap 8x4,30x1 --vmax 2.6 --vmin 2.0 --ri 1000
python scripts/check_board.py board.kicad_pcb [--min-gap 0.15]
python scripts/check_fab.py board.kicad_pcb bom.csv cpl.csv [--footprints DIR]
```

- `energy_budget.py` ranks each block's share, compares the total with the limit and estimates life. `--help` shows the file format. The second form sizes a reservoir capacitor from pulses given as mA x ms, for a high-resistance battery. A pass is only as good as the inputs.
- `check_board.py` lists sides, the smallest gaps between pads of different nets, and nets with one pad. It does not check tracks, vias or pours.
- `check_fab.py` cross-checks the reference designators in the board, BOM and CPL. It tests rotations when `DIR` holds EasyEDA component JSON named `<LCSC code>.json`. It expects JLCPCB column names: `Designator`, `JLCPCB Part #`, `Mid X`, `Mid Y`, `Layer`, `Rotation`. "NOT CHECKED" is not a pass: compare those parts by eye.

## Working habits

- End each stage with a short summary: what was decided, what surprised you, and what the user should know next.
- Cite the source of a design rule when it changes a decision. Say plainly when a value comes from memory, a summary or an assumption.
- Match the user's language and level. Lead with the answer and show pictures of both sides of the board at decisions.
- When the user questions something they see, inspect that exact spot in the file before answering.
- Give each revision a new name everywhere: files, silkscreen, documents and online project. Say which is current.
- When a check and a drawing disagree, find out which is wrong before changing either.
- Ask before deleting, downloading, paying or messaging anyone. Do not bypass logins, blocks or CAPTCHAs.
- Keep names, addresses, order numbers and account details out of design files and public posts.
