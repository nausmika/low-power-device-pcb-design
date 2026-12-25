# Low Power Device PCB Design

สกิลสำหรับให้ AI ช่วยออกแบบ PCB ตั้งแต่พูดคุยความต้องการจนถึงสั่งผลิต โดยให้การประหยัดพลังงานเป็นเกณฑ์อันดับต้นๆ และจำลองวงจรก่อนเดินลาย

An AI skill for designing battery-powered and energy-saving circuit boards: energy budget first, simulation before layout, and evidence at every gate.

- `SKILL.md`: workflow and priorities
- `references/`: low-power design, layout and protection, ordering, first power-up
- `scripts/`: pad-gap check and BOM/CPL/rotation check (Python 3, no extra packages)

To install in Claude Code, copy this folder to `~/.claude/skills/low-power-device-pcb-design/` and start a new session.

The checks reduce risk but do not replace an engineer's review or measurement of a real board.
