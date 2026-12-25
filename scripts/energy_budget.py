"""Energy budget and reservoir capacitor sizing. Python 3, writes nothing.

python energy_budget.py budget.json
python energy_budget.py --pulse-cap 8x4,30x1 --vmax 2.6 --vmin 2.0 --ri 1000

budget.json:
{"battery_mAh": 1000, "usable": 0.7, "target_days": 365, "cycle_s": 900,
 "self_discharge_pct_month": 0,
 "blocks": [{"name": "sensor", "sleep_uA": 0.1, "active_mA": 1, "active_s": 0.5,
             "source": "datasheet max"}]}
active_mA and active_s may be left out for blocks that are always on.
cycle_s may be overridden in a block. Currents are at the battery.
"""
import argparse, json, sys

HOURS_MONTH = 730.5

def need(ok, msg):
    if not ok:
        sys.exit("ERROR: " + msg)

def budget(d):
    need(d.get("blocks"), "no blocks")
    use = d["battery_mAh"] * d["usable"]
    need(d["battery_mAh"] > 0 and 0 < d["usable"] <= 1, "battery_mAh > 0 and 0 < usable <= 1")
    need(d["target_days"] > 0, "target_days > 0")
    rows = []
    for b in d["blocks"]:
        cyc = b.get("cycle_s", d["cycle_s"])
        ma, s, sl = b.get("active_mA", 0), b.get("active_s", 0), b["sleep_uA"]
        need(min(ma, s, sl) >= 0 and cyc > 0 and s <= cyc, f"{b['name']}: check times and currents")
        rows.append((b["name"], sl, ma, s, sl * (1 - s / cyc) + ma * 1000 * s / cyc, b.get("source", "NOT STATED")))
    sd = d["battery_mAh"] * d.get("self_discharge_pct_month", 0) / 100 / HOURS_MONTH * 1000
    if sd:
        rows.append(("battery self-discharge", sd, 0, 0, sd, "estimate"))
    total = sum(r[4] for r in rows)
    limit = use / (d["target_days"] * 24) * 1000
    return rows, total, limit, use / total * 1000 / 24 if total else float("inf")

def pulse_cap(steps, vmax, vmin, ri):
    """TI SWRA349 appendix A. steps: (mA, ms). Returns uF before derating."""
    need(vmax > vmin > 0 and ri > 0, "need vmax > vmin > 0 and ri > 0")
    q = sum(i * t for i, t in steps) - vmin / ri * 1000 * sum(t for _, t in steps)
    return max(q, 0) / (vmax - vmin)

def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", nargs="?")
    p.add_argument("--pulse-cap", metavar="mAxms,...")
    p.add_argument("--vmax", type=float); p.add_argument("--vmin", type=float); p.add_argument("--ri", type=float)
    a = p.parse_args()
    if a.pulse_cap:
        need(None not in (a.vmax, a.vmin, a.ri), "--pulse-cap needs --vmax --vmin --ri")
        steps = [tuple(map(float, s.split("x"))) for s in a.pulse_cap.split(",")]
        print(f"minimum capacitance {pulse_cap(steps, a.vmax, a.vmin, a.ri):.1f} uF, effective at working voltage")
        print("Add margin for DC bias, tolerance and cold; check that it recharges between pulses.")
        return
    need(a.file, "give a budget file or --pulse-cap")
    rows, total, limit, days = budget(json.load(open(a.file, encoding="utf-8")))
    print(f"{'block':24}{'sleep uA':>10}{'active mA':>11}{'active s':>10}{'avg uA':>10}{'share':>7}  source")
    for n, sl, ma, s, avg, src in sorted(rows, key=lambda r: -r[4]):
        print(f"{n:24}{sl:10.3g}{ma:11.4g}{s:10.4g}{avg:10.3g}{avg / total if total else 0:7.0%}  {src}")
    print(f"\ntotal {total:.4g} uA, limit {limit:.4g} uA, estimated life {days:.0f} days")
    missing = [r[0] for r in rows if r[5] == "NOT STATED"]
    if missing:
        print("source missing: " + ", ".join(missing))
    print("PASS on these inputs" if total <= limit else "OVER BUDGET: start with the largest share")
    sys.exit(total > limit)

if __name__ == "__main__":
    main()
