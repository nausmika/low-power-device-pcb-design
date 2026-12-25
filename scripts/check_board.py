"""Pad-level check of a .kicad_pcb. Does NOT check tracks, vias or pours: run DRC for those."""
import argparse, math, sys
from collections import defaultdict
from kicad_read import read_pads

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument('board')
ap.add_argument('--min-gap', type=float, default=0.15, help='mm between pads of different nets')
ap.add_argument('--show', type=int, default=10)
a = ap.parse_args()
pads = read_pads(a.board)
if not pads:
    sys.exit('FAIL: no pads found')
sides, nets = defaultdict(set), defaultdict(list)
for p in pads:
    sides[p['side']].add(p['ref'])
    if p['net']:
        nets[p['net']].append(p['ref'] + '.' + p['pin'])
print(len(pads), 'pads,', len(nets), 'nets')
for s, r in sides.items():
    print(' ', s, len(r), 'footprints:', ' '.join(sorted(r)))
gaps = []
for i, p in enumerate(pads):
    for q in pads[i + 1:]:
        if (p['net'] and p['net'] == q['net']) or not p['layers'] & q['layers']:
            continue
        if p['ref'] == q['ref'] and p['pin'] == q['pin']:
            continue
        # bounding boxes: exact for 0/90 degree pads, cautious for others
        dx = abs(p['x'] - q['x']) - (p['w'] + q['w']) / 2
        dy = abs(p['y'] - q['y']) - (p['h'] + q['h']) / 2
        gaps.append((math.hypot(max(dx, 0), max(dy, 0)), p, q))
gaps.sort(key=lambda g: g[0])
print('smallest gaps between different nets (mm):')
for g, p, q in gaps[:a.show]:
    print('  %.3f  %s.%s [%s]  -  %s.%s [%s]' % (g, p['ref'], p['pin'], p['net'] or 'no net', q['ref'], q['pin'], q['net'] or 'no net'))
single = [n + ' ' + v[0] for n, v in sorted(nets.items()) if len(v) == 1]
print('nets with only one pad (confirm each is intended):', ', '.join(single) or 'none')
bad = [g for g in gaps if g[0] < a.min_gap - 1e-6]
print('FAIL: %d pad gaps below %.3f mm' % (len(bad), a.min_gap) if bad else 'PASS: pad gaps only; tracks, vias and pours not checked')
sys.exit(bool(bad))
