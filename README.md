# Low Power Device PCB Design

สกิลสำหรับให้ AI ช่วยออกแบบ PCB ตั้งแต่พูดคุยความต้องการจนถึงสั่งผลิต โดยให้การประหยัดพลังงานเป็นเกณฑ์อันดับต้นๆ และจำลองวงจรก่อนเดินลาย

An AI skill for designing battery-powered and energy-saving circuit boards: energy budget first, simulation before layout, and evidence at every gate.

- `SKILL.md`: workflow and priorities
- `references/`: topics people often miss, low-power design, layout and protection, ordering, first power-up, and sources
- `scripts/`: energy budget and reservoir capacitor, pad-gap check and BOM/CPL/rotation check (Python 3, no extra packages)

To install in Claude Code, copy this folder to `~/.claude/skills/low-power-device-pcb-design/` and start a new session.

The checks reduce risk but do not replace an engineer's review or measurement of a real board.

## ข้อควรระวังและความรับผิด / Disclaimer

สกิลนี้ให้ใช้ตามสภาพ โดยไม่มีการรับประกันใดๆ AI อาจให้คำตอบหรือออกแบบผิดได้ ผู้ใช้ต้องตรวจแบบ ชิ้นส่วน ขั้วแบตเตอรี่ และทดสอบบอร์ดจริงด้วยตัวเองก่อนสั่งผลิตหรือใช้งาน และเป็นผู้รับความเสี่ยงจากการใช้งานเอง ผู้จัดทำไม่รับผิดต่อความเสียหายต่อทรัพย์สิน การบาดเจ็บ หรือค่าใช้จ่ายที่เกิดจากการใช้สกิลนี้ เท่าที่กฎหมายอนุญาต

แบตเตอรี่ลิเธียมอาจร้อนจัดหรือติดไฟได้หากต่อหรือชาร์จผิด ห้ามใช้ผลจากสกิลนี้โดยไม่มีผู้เชี่ยวชาญตรวจในงานที่เกี่ยวกับความปลอดภัยของชีวิต อุปกรณ์การแพทย์ หรือไฟบ้าน

This skill is provided as is, without warranty. AI output can be wrong. You are responsible for reviewing the design, parts and battery polarity, and for testing the real board before ordering or using it. You use it at your own risk. To the extent permitted by law, the author is not liable for property damage, injury or costs arising from its use.

Lithium batteries can overheat or catch fire if connected or charged incorrectly. Do not use the output in life-safety, medical or mains-voltage work without review by a qualified professional.

## License

[MIT](LICENSE)
