# Lead the user: things people often miss

The user may not know what to ask, so raise these yourself. Do not read out the whole list. Pick the 3 to 6 topics that could change this design most, explain each in one plain sentence, propose a default, and ask only what you cannot decide. Return to the rest at the gate shown. Report every topic as **decided**, **to be measured** or **does not apply, because...**.

S numbers refer to `sources.md`. Items without one are design practice, not a quoted source.

## Current that flows while "everything is off"

| Topic | What to tell or ask the user | How to deal with it | Gate |
|---|---|---|---|
| Microcontroller pins | "A pin left undecided can draw current while the chip sleeps." | List every pin, used or not: level in sleep, who drives it, internal pull state. A CMOS input sitting between low and high turns on both input transistors; at 5 V one logic input can reach milliamps (S6). | 4, 7 |
| Pull resistor against a driven pin | "The chip's internal resistor can fight an outside part all night." | On ESP32-C6, internal pulls stay enabled in deep sleep by default; isolate or hold the pin (S8). Check the same point on any other chip. | 4, 7 |
| Back-powering an "off" part | "Cutting a sensor's supply is not enough if its data wires stay high." | Switch bus pull-ups with the sensor rail; put data pins low or high-impedance before sleep. | 4, 5 |
| Module versus chip | "The chip's sleep figure is not the module's." | Add regulator, charger, LED, USB chip and flash. ESP32-C6 documentation gives flash standby of about 10 to 30 uA, or often below 1 uA in deep power-down (S8). | 3, 12 |
| Regulator quiescent current | "The headline IQ is not what the battery sees." | IQ is measured with no load and no switching. Use no-load input current, or light-load efficiency at the real sleep load. In a boost converter, IQ taken from the output is multiplied at the input by at least VOUT/VIN (S2). | 3 |
| Feedback and battery dividers | "Two resistors can use more than the chip." | Compute V/R for every permanent path. At a few uA of load, a feedback divider can be a large share (S3). | 3, 4 |
| Capacitor and semiconductor leakage | "Leakage grows with heat, and large or cheap capacitors can matter." | Use the maximum at the highest temperature. Prefer ceramic over electrolytic or tantalum on always-on rails after checking the datasheet. | 3, 5 |
| Moisture, flux and dirt | "A damp or unwashed board leaks." | Limit resistor values, clean the board, coat if needed, simulate an assumed leakage path. | 5, 7 |
| Switched rail that never falls | "Off may mean floating, not zero." | Use a load switch with output discharge or a bleed resistor on the switched side. Do not use output discharge on a node tied to a battery or a second supply (S1). | 4, 5 |

## The battery is not an ideal source

| Topic | What to tell or ask the user | How to deal with it | Gate |
|---|---|---|---|
| Rated capacity is optimistic | "Printed capacity is not usable capacity." | Derate for cut-off voltage, cold, ageing and self-discharge. In one TI test some CR2032 brands gave only about half of rated capacity under radio-like pulses (S4). | 2 |
| Internal resistance rises | "A battery can look fine and still reset the radio." | Test the lowest voltage and highest internal resistance. Size a reservoir capacitor with `scripts/energy_budget.py` (S4). | 2, 5 |
| Average before peak | "Halving the peak may gain little; halving the average gains a lot." | In the same test, 30 mA instead of 15 mA pulses cost about 9% capacity (S4). This is for CR2032 only. | 2 |
| Cold and charging | "Will it be charged in a cold place?" | Lithium-ion cells can be damaged by charging near or below 0 C. Follow the cell datasheet and give the charger a temperature input or block charging. | 1, 3 |
| Self-discharge and storage | "How long will it sit on a shelf?" | Include storage months. Consider a disconnect or ship mode. | 1, 2 |
| Reverse insertion | "What happens if the plug is reversed?" | A series diode costs voltage; a MOSFET drops only R x I (S5). Test it with a charger present too. | 4, 5 |

## Time and behaviour

| Topic | What to tell or ask the user | How to deal with it | Gate |
|---|---|---|---|
| Bad network day | "What if it cannot connect for a week?" | Budget a failed-connection cycle. Set a time limit and longer waits between retries. | 2, 5 |
| Sensor warm-up | "Some sensors need seconds before a true reading." | Budget current x (start-up + conversion), and settling after power-on. | 2, 3 |
| Reporting less often | "Must every reading be sent at once?" | Compare measuring often with sending in batches; it is often the cheapest saving. | 1, 2 |
| Wake-up path | "Which event must wake it?" | Not every pin can wake a chip from its deepest sleep. Choose pins before layout. | 3, 4 |
| Reset and brown-out | "What happens as the battery slowly dies?" | Check enable/reset timing, boot-select pins and a supervisor for slow supplies. Avoid an endless reset loop. | 4, 5 |

## The board and its surroundings

| Topic | What to tell or ask the user | How to deal with it | Gate |
|---|---|---|---|
| Ceramic capacitors shrink | "A 10 uF part may not be 10 uF in the circuit." | X5R/X7R types lose capacitance under DC voltage; C0G does not (S7). Use the maker's curve at the real voltage. | 3, 5 |
| Antenna | "Metal, battery and case can shorten range, and retries cost energy." | Place the antenna at or beyond the board edge. Espressif recommends at least 15 mm clear space around it inside the housing (S9). | 1, 7 |
| Static on cables | "Anyone touching the cable can kill the board." | Place the TVS at the connector, route line to TVS to chip with no stub, and ground the TVS through the shortest path (S10). | 4, 7 |
| Inrush | "Switching a sensor on may reset the processor." | I = C x dV/dt. Slow the switch or reduce the capacitance (S1). | 4, 5 |
| Measuring it | "How will we prove the sleep current?" | Add a current-measuring link and test points now; adding them later means a new board. | 7, 12 |
| Service life | "Who changes the battery, how, and how often?" | Settle access, connector, indicator and spare parts. | 1 |
