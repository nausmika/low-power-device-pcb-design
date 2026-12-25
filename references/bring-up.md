# First power-up

1. Inspect for bridges, rotated and missing parts.
2. Without power, measure resistance from each rail to ground and test risky neighbouring pads for bridges.
3. Measure the real battery plug's polarity.
4. Start with a current-limited supply. Check voltages and polarity before fitting modules.
5. Test protection with a small dummy load and the module removed. Without a load, leakage can look like a failure.
6. Check that each switched rail turns on and really falls when off.
7. Compare battery readings with a meter.
8. Measure sleep current in series with the battery, with USB and debuggers removed. Use an instrument that handles both microamps and radio peaks. Capacitors keep absorbing current after power-on, so wait until the reading stops falling and record the time.
9. Compare each block with its budget line. If sleep current is high, remove or disable one block at a time. Check floating pins, bus pull-ups, unswitched rails, module LEDs and flux residue.
10. Measure one full active cycle and recalculate battery life.
11. Repeat at temperature limits if the device will work there.

Stop at the first unexpected reading. Record measured values beside the simulated ones.

## Firmware handoff
Give the programmer a pin table with active levels and reset states, sequences and delays for power-on and sleep, rules that waste power or damage hardware if broken, the battery formula, and a test checklist. Mark which values were measured.
