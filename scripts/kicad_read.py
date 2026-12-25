"""Minimal .kicad_pcb pad reader (no KiCad needed)."""
import math, re

def parse(text):
    stack = [[]]
    for m in re.finditer(r'"((?:[^"\\]|\\.)*)"|([()])|([^\s()"]+)', text):
        if m[2] == '(':
            stack.append([])
        elif m[2] == ')':
            node = stack.pop()
            stack[-1].append(node)
        else:
            stack[-1].append(m[1] if m[1] is not None else m[3])
    return stack[0][0]

def child(node, key):
    return next((c for c in node if isinstance(c, list) and c and c[0] == key), None)

def ref_of(fp):
    for c in fp:
        if isinstance(c, list) and len(c) > 2 and (c[:2] == ['fp_text', 'reference'] or c[:2] == ['property', 'Reference']):
            return c[2]
    return '?'

def read_pads(path):
    """List of dicts: ref, pin, net, x, y, w, h, layers, side, kind (mm, KiCad axes)."""
    pads = []
    for fp in parse(open(path, encoding='utf-8').read()):
        if not (isinstance(fp, list) and fp and fp[0] in ('footprint', 'module')):
            continue
        at = [float(v) for v in child(fp, 'at')[1:4]]
        turn = math.radians(at[2] if len(at) > 2 else 0)
        for p in fp:
            if not (isinstance(p, list) and p and p[0] == 'pad') or p[2] == 'np_thru_hole':
                continue
            q = [float(v) for v in child(p, 'at')[1:4]]
            w, h = (float(v) for v in child(p, 'size')[1:3])
            a = math.radians(q[2] if len(q) > 2 else 0)  # pad angle in the file is absolute
            c, s = abs(math.cos(a)), abs(math.sin(a))
            net = child(p, 'net')
            layers = child(p, 'layers')[1:]
            sides = {'F', 'B'} if '*.Cu' in layers else {l[0] for l in layers if l.endswith('.Cu')}
            pads.append(dict(ref=ref_of(fp), pin=p[1], net=net[-1] if net else '', kind=p[2],
                x=at[0] + q[0] * math.cos(turn) + q[1] * math.sin(turn),
                y=at[1] - q[0] * math.sin(turn) + q[1] * math.cos(turn),
                w=w * c + h * s, h=w * s + h * c, layers=sides, side=child(fp, 'layer')[1]))
    return pads
