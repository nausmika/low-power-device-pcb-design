# Sources

Checked in December 2026. Facts are paraphrased. Open the current revision before relying on a number, and use the datasheet of the exact part first. Values below belong to the parts tested, not to every design.

## Read for this skill

- **S1** Texas Instruments, *Basics of Load Switches*, SLVA652A (2018): leakage, inrush, output discharge and when not to use it. https://www.ti.com/lit/pdf/slva652
- **S2** Texas Instruments, *IQ: What it is, what it isn't, and how to use it*, SLYT412 (2011): why IQ is not battery current. https://www.ti.com/lit/pdf/slyt412
- **S3** Texas Instruments, SLVAER8A (2020), on low quiescent current and battery life: divider current and energy per phase. https://www.ti.com/lit/pdf/slvaer8
- **S4** Texas Instruments, *Coin cells and peak current draw*, SWRA349 (2010): CR2032 pulse tests and capacitor sizing. https://www.ti.com/lit/pdf/swra349
- **S5** Texas Instruments, *Reverse Current/Battery Protection Circuits*, SLVA139 (2003): diode and MOSFET protection. It does not cover a charger holding the output up. https://www.ti.com/lit/pdf/slva139
- **S6** Texas Instruments, *Implications of Slow or Floating CMOS Inputs*, SCBA004E (2021). Its curves are for 5 V logic. https://www.ti.com/lit/pdf/scba004
- **S7** Murata, capacitor FAQ on DC voltage and capacitance. https://www.murata.com/en-us/support/faqs/capacitor/ceramiccapacitor/char/0005
- **S8** Espressif, ESP-IDF *Sleep Modes*, ESP32-C6 (v6.1.1; read in part): pin isolation, wake-up, flash. https://docs.espressif.com/projects/esp-idf/en/stable/esp32c6/api-reference/system/sleep_modes.html
- **S9** Espressif, *ESP Hardware Design Guidelines*, ESP32-C6: schematic checklist and PCB layout. https://docs.espressif.com/projects/esp-hardware-design-guidelines/en/latest/esp32c6/
- **S10** Texas Instruments, *ESD Protection Layout Guide*, SLVA680A (2022). https://www.ti.com/lit/pdf/slva680

## Books for deeper study

The books themselves were not read for this skill, and no number here comes from them. Never claim that they were.

- Horowitz and Hill, *The Art of Electronics*, 3rd edition: contents list micropower digital design (10.7) and batteries and capacitors (9.12).
- Sarpeshkar, *Ultra Low Power Bioelectronics* (Cambridge, 2010): principles of ultra-low-power design and energy sources.

## Finding the right note for another part

1. Start from the exact part's datasheet, then its errata and hardware design guide.
2. Search the maker's site for the question, such as "sleep current", "floating input" or "inrush", not only the part name.
3. Read the test conditions: voltage, temperature, load, typical or maximum.
4. Record title, number, revision and what it changed in the design. Say so if only a summary was read.
5. If sources disagree, prefer the newer one from the maker of the part, and measure.
