# Layout and protection

## Battery and faults
- Simulate reversed battery with external power absent, already on, and connected later. A single P-MOSFET protector can stay on and overheat when a charger holds the output up. Also test an empty and a disconnected battery.
- A resettable fuse is slow. It supports the battery's protection circuit and does not replace it.
- Check charge current against battery capacity and temperature limits.
- Connector families with similar looks have different pitches. Measure the real plug. Never trust wire colour for polarity; print + and - and measure.
- If there are two battery inputs, warn that only one may be used.

## Layout
- Keep battery and load-switch paths short and wide, with few vias.
- Use continuous ground on both layers. Connect ground pads with real tracks or vias, not only the pour.
- Keep copper, parts, battery and metal hardware out of the antenna area. Put a module's antenna at or beyond the board edge and follow the maker's clearance, including inside the housing.
- Place ESD protection at the external connector, with the line running through the protector's pad to the chip, no stub, no via before it, and a very short path to ground. Keep unprotected tracks away from that stretch. Place decoupling near power pins. Add series resistors on data lines that leave the board.
- Keep high-impedance nodes short, clean and away from board edges; flux and moisture there raise sleep current.
- Separate nets whose accidental solder bridge would defeat protection.
- Keep assembled parts on one side where possible.
- Leave space for plug bodies, cables and screw heads. Check that connector mouths face outwards.
- Provide test points for battery, each rail, ground and switched rails, and a way to insert a current meter.
- Print pin names, polarity, version and warnings. Mirror text on the back. Keep vias out of labels.
