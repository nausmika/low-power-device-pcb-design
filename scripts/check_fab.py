"""Cross-check JLCPCB BOM and CPL against a .kicad_pcb, including part rotation.
CPL convention: X as in KiCad, Y negated, positions in mm, rotation counter-clockwise.
Exit code: 0 pass, 1 fault found, 2 no fault but some rotations not checked."""
import argparse, csv, json, math, os, re, sys
from collections import defaultdict
from kicad_read import read_pads

ap = argparse.ArgumentParser(description=__doc__)
ap.add_argument('board'); ap.add_argument('bom'); ap.add_argument('cpl')
ap.add_argument('--footprints', help='folder with EasyEDA component JSON named <LCSC code>.json')
ap.add_argument('--tolerance', type=float, default=0.5, help='mm, pad centre error')
a = ap.parse_args()
rows = lambda f: list(csv.DictReader(open(f, encoding='utf-8-sig', newline='')))
num = lambda s: float(re.sub(r'mm$', '', s.strip()))
board = defaultdict(list)
for p in read_pads(a.board):
    board[p['ref']].append(p)
errors, unchecked, code = [], [], {}
for r in rows(a.bom):
    for d in filter(None, (x.strip() for x in r['Designator'].split(','))):
        if d in code: errors.append(d + ' is twice in the BOM')
        code[d] = r['JLCPCB Part #'].strip()
        if not re.fullmatch(r'C\d+', code[d]): errors.append('%s has no valid LCSC code' % d)
cpl = {}
for r in rows(a.cpl):
    if r['Designator'] in cpl: errors.append(r['Designator'] + ' is twice in the CPL')
    cpl[r['Designator']] = r
errors += ['%s is in the BOM but not the CPL' % d for d in sorted(set(code) - set(cpl))]
errors += ['%s is in the CPL but not the BOM' % d for d in sorted(set(cpl) - set(code))]
errors += ['%s is in BOM/CPL but not on the board' % d for d in sorted((set(cpl) | set(code)) - set(board))]
print('on the board but not assembled (confirm):', ' '.join(sorted(set(board) - set(cpl))) or 'none')
mid = lambda v: (min(v) + max(v)) / 2
for d in sorted(set(cpl) & set(board)):
    r, pads = cpl[d], board[d]
    x, y, ang = num(r['Mid X']), -num(r['Mid Y']), float(r['Rotation'])
    off = math.hypot(x - mid([p['x'] for p in pads]), y - mid([p['y'] for p in pads]))
    if off > a.tolerance: errors.append('%s CPL centre is %.2f mm from its pads' % (d, off))
    top = pads[0]['side'] == 'F.Cu'
    if (r['Layer'].strip().lower()[:1] == 't') != top: errors.append(d + ' is on a different side in the CPL')
    path = os.path.join(a.footprints or '', code.get(d, '') + '.json')
    if not (a.footprints and code.get(d) and os.path.isfile(path)) or not top:
        unchecked.append(d); continue
    j = json.load(open(path, encoding='utf-8'))
    shape = j.get('result', j)['packageDetail']['dataStr']['shape']
    lib = [(f[8], float(f[2]) * .254, float(f[3]) * .254) for f in (s.split('~') for s in shape) if f[0] == 'PAD']
    cx, cy = mid([l[1] for l in lib]), mid([l[2] for l in lib])
    def error(deg):
        c, s, worst, seen = math.cos(math.radians(deg)), math.sin(math.radians(deg)), 0, 0
        for n, lx, ly in lib:
            same = [p for p in pads if p['pin'] == n]
            if same:
                u, v = lx - cx, ly - cy; seen += 1
                worst = max(worst, min(math.hypot(x + u * c + v * s - p['x'], y - u * s + v * c - p['y']) for p in same))
        return worst if seen > 1 else None
    e = error(ang)
    if e is None: unchecked.append(d); continue
    print('%-5s %-10s rotation %5g  pad error %.2f mm  %s' % (d, code[d], ang, e, 'ok' if e <= a.tolerance else 'BAD'))
    if e > a.tolerance:
        best = min((0, 90, 180, 270), key=error)
        errors.append('%s rotation %g is wrong; best fit is %d (error %.2f mm)' % (d, ang, best, error(best)))
print('rotation NOT CHECKED, compare by eye:', ' '.join(unchecked) or 'none')
for e in errors: print('ERROR', e)
print('FAIL' if errors else 'PASS, except rotations listed above' if unchecked else 'PASS')
sys.exit(1 if errors else 2 if unchecked else 0)
