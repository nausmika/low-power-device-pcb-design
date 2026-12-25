# Low-power design

## Energy budget
1. Average current limit = usable battery capacity / target hours. Reduce the rated capacity for cold, ageing, self-discharge and cut-off voltage.
2. Average current of a block = sleep current x (1 - active time / cycle time) + active current x active time / cycle time. Add all blocks. Refer every current to the battery, not to the regulator output.
3. Find the dominant term. With long sleep it is usually sleep current; with frequent radio use it is the transmission. Improve that one first.
4. Leave margin for leakage at high temperature and moisture.
5. Add a second budget for a bad day: failed connections, retries and cold. Do not count self-discharge twice if the usable capacity already includes it.
6. Check peak current too: the battery, protection, regulator and tracks must carry radio peaks without a reset.

## Choosing parts
- For every always-powered part, record quiescent, shutdown and leakage current, typical and maximum. Development modules may draw far more in sleep than the chip alone: include regulators, chargers, LEDs, USB chips and antenna switches.
- Regulators: compare the input current at the real sleep load, not the headline IQ, as well as efficiency at working load, dropout at low battery, and reverse current when off.
- Sensors: compare energy per reading (current x start-up and conversion time), not only sleep current.
- Prefer parts that work directly from the available rail. Each extra converter adds quiescent current.
- Avoid always-on LEDs, or give them a cut link or a control pin.
- Choose MOSFETs for guaranteed on-resistance at the real gate voltage, and for leakage at temperature.

## Circuit patterns
- Do not leave a battery divider connected. Switch its high side with a P-MOSFET. If the battery is above the logic voltage, drive that gate through an N-MOSFET, or the P-MOSFET cannot turn off.
- Cut power to sensors in sleep. Also tie bus pull-ups to the switched rail and release the data pins, or current enters through the sensor's protection diodes.
- Prove the switched rail falls when off. A light load can let leakage hold it up; a bleed resistor on the switched side fixes this without a sleep cost.
- Give every control pin a resistor that holds the off state during reset and deep sleep.
- Balance resistor values: large ones save current but lose to moisture and leakage. Simulate an assumed leakage path before using megohms.
- Slow the load switch turn-on to limit inrush: I = C x dV/dt.
- For a battery with high internal resistance, add a reservoir capacitor sized by the charge of the whole pulse, then check that it recharges before the next one and count its leakage.
- Give every unused or released input a defined level. A pull resistor costs current only when something drives against it.
- Size pull-ups for cable capacitance, then tie them to the switched rail so that strong values cost nothing in sleep.

## Firmware decisions that affect the board
- Put wake-up sources on pins that can wake the chip from its deepest sleep.
- Measure the battery before starting the radio, and skip transmission when it is low.
- Use timeouts everywhere: a missing network must not keep the device awake.
- Document the active level and safe sleep state of each control pin.

## Simulation checklist
Sleep at low, room and high temperature; active cycle; switched rails off with a very light load; assumed moisture leakage; lowest battery voltage; inrush; ADC settling time; bus rise time with cable; each battery fault. State model limits: many library models do not represent leakage well.

Topics to raise with the user are in `lead-the-user.md`; the sources behind these rules are in `sources.md`.
