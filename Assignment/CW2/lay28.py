"""Issue #28: 4-row bit-slice layout of the BCD counter (cell BCD_4ROW, LVS against schematic BCD).

Runs on the server next to genlay.py. The JKFF, NAND2 and INV_STD layouts are reused unchanged.
Row r holds FF<r>; rows 1-3 also hold the next-state pair A<r>/B<r> that drives J<r>, right of a
five-track Metal2 riser channel. Odd rows are mirrored (MX) so neighbours share a rail. Every leaf
Metal2 pin column spans local y 0.2..3.0, so rails abut (row pitch 3.2 um) instead of overlapping:
a 0.4 um overlap would butt each JKFF pin column against its mirror image and short the rows.
CLK pins line up at x = 3.3 and are joined by one vertical Metal2 spine.
"""
import json
from genlay import LAY, LIB, f, rect, via, pin, emit

ROW, NROW = 3.2, 4
FFW = 16.4
JK = json.loads((LAY / 'JKFF.json').read_text())
RISER = {'Q0': 16.6, 'Q3B': 16.8, 'Q1': 17.0, 'J2': 17.2, 'Q2': 17.4}   # Metal2 channel
XL = 17.6                                   # NAND2 origin; INV_STD at XL + 1.2
VDDX, GNDX = 19.85, 20.2                    # Metal2 power straps joining the rail stripes
WIDTH = 20.4
HEIGHT = ROW * NROW
LOCAL = [2.0, 2.2, 2.4, 2.6, 0.8, 0.6, 0.4, 2.8]   # free local Metal3 tracks (JKFF uses 1.0..1.8)


def gy(r, y):
    return round(ROW * r + y if r % 2 == 0 else ROW * (r + 1) - y, 4)


FF = {p: x for p, x in JK['pins'].items()}
NAND = {'A': XL + 0.3, 'B': XL + 0.1, 'Y': XL + 0.905}
INV = {'A': XL + 1.3, 'Y': XL + 1.7}
nets = {
    'Q0': [(0, FF['Q']), (1, FF['K']), (1, NAND['A']), (2, NAND['B']), (3, FF['K'])],
    'Q3B': [(3, FF['QB']), (1, NAND['B'])],
    'J1B': [(1, NAND['Y']), (1, INV['A'])], 'J1': [(1, INV['Y']), (1, FF['J'])],
    'Q1': [(1, FF['Q']), (2, NAND['A'])],
    'J2B': [(2, NAND['Y']), (2, INV['A'])],
    'J2': [(2, INV['Y']), (2, FF['J']), (2, FF['K']), (3, NAND['B'])],
    'Q2': [(2, FF['Q']), (3, NAND['A'])],
    'J3B': [(3, NAND['Y']), (3, INV['A'])], 'J3': [(3, INV['Y']), (3, FF['J'])],
}

out, info = [], {'width': WIDTH, 'height': HEIGHT, 'pins': {}, 'tracks': {}}


def inst(name, cell, x, r):
    mx = r % 2 == 1
    out.append('let((m) m = dbOpenCellViewByType("%s" "%s" "layout" "" "r")\n'
               '  dbCreateInst(cv m "%s" list(%s %s) "%s"))'
               % (LIB, cell, name, f(x), f(ROW * (r + mx)), 'MX' if mx else 'R0'))


for r in range(NROW):
    inst('FF%d' % r, 'JKFF', 0.0, r)
    if r:
        inst('A%d' % r, 'NAND2', XL, r)
        inst('B%d' % r, 'INV_STD', XL + 1.2, r)

# Metal3 segments, one per net and row; a multi-row net also lands on its riser in that row
used = {r: {'%.1f' % y: [list(s) for s in JK['used'].get('%.1f' % y, [])] for y in LOCAL} for r in range(NROW)}
vias = {}
segments = []
for net, pts in nets.items():
    rows = sorted({r for r, _ in pts})
    for r in rows:
        xs = sorted({round(x, 4) for q, x in pts if q == r} | ({RISER[net]} if len(rows) > 1 else set()))
        segments.append((r, net, xs))
for r, net, xs in sorted(segments, key=lambda s: -(s[2][-1] - s[2][0])):
    lo, hi = round(xs[0] - 0.07, 4), round(xs[-1] + 0.07, 4)
    for y in LOCAL:
        key = '%.1f' % y
        if all(hi + 0.05 <= a or lo >= b + 0.05 for a, b in used[r][key]):
            break
    else:
        raise SystemExit('P ROUTE no free track for %s in row %d' % (net, r))
    used[r][key].append([lo, hi])
    g = gy(r, y)
    info['tracks']['%s/row%d' % (net, r)] = [y, g, xs[0], xs[-1]]
    out.append(rect('Metal3', xs[0] - 0.04, g - 0.04, xs[-1] + 0.04, g + 0.04))
    out += [via('M3_M2', x, g) for x in xs]
    if net in RISER:
        vias.setdefault(net, []).append(g)

for net, ys in vias.items():
    x = RISER[net]
    out.append(rect('Metal2', x - 0.04, min(ys) - 0.07, x + 0.04, max(ys) + 0.07))
    info['tracks'][net + '/riser'] = [x, min(ys), max(ys)]

# CLK: the four aligned PTD input columns joined into one spine across the shared rails
cx = FF['CLK']
out.append(rect('Metal2', cx - 0.04, 0.2, cx + 0.04, HEIGHT - 0.2))
info['tracks']['CLK/spine'] = [cx, 0.2, HEIGHT - 0.2]

# rails: GND at the outer edges and every even boundary, VDD at the odd boundaries (doubled where rows abut)
gnd = [(0, 0.4), (2 * ROW - 0.4, 2 * ROW + 0.4), (HEIGHT - 0.4, HEIGHT)]
vdd = [(ROW - 0.4, ROW + 0.4), (3 * ROW - 0.4, 3 * ROW + 0.4)]
for a, b in gnd + vdd:
    out.append(rect('Metal1', 0, a, WIDTH, b))
for r in range(0, NROW, 2):
    out.append(rect('Nwell', 0, ROW * r + 1.6, WIDTH, ROW * (r + 1) + 1.6))
# mirrored tap implants face each other 0.11 um apart across a shared rail (NIMP/PIMP.SP.1 needs 0.12):
# one continuous implant strip along each double rail merges them
for a, b in vdd:
    out.append(rect('Nimp', 0, (a + b) / 2 - 0.15, WIDTH, (a + b) / 2 + 0.15))
for a, b in gnd[1:-1]:
    out.append(rect('Pimp', 0, (a + b) / 2 - 0.15, WIDTH, (a + b) / 2 + 0.15))
# a 0.8 um double rail is wide Metal1, so every Via1 landing on it is doubled (VIA1.X.1)
out.append(rect('Metal2', VDDX - 0.05, vdd[0][0], VDDX + 0.05, vdd[-1][1]))
out.append(rect('Metal2', GNDX - 0.05, 0, GNDX + 0.05, HEIGHT))
out += [via('M2_M1', VDDX, (a + b) / 2, 2) for a, b in vdd] + [via('M2_M1', GNDX, (a + b) / 2, 2) for a, b in gnd]
out += [pin('VDD', 'Metal1', 'inputOutput', 0, vdd[0][0], WIDTH, vdd[0][1]),
        pin('GND', 'Metal1', 'inputOutput', 0, 0, WIDTH, 0.4)]

# FF0 toggles: J and K strapped to the VDD rail, as in the single-row counter
out += [via('M2_M1', FF[p], 2.9, 2) for p in ('J', 'K')]

for name, r, x, direction in [('CLK', 0, cx, 'input')] + [('Q%d' % b, b, FF['Q'], 'output') for b in range(4)]:
    a, b = sorted((gy(r, 0.2), gy(r, 0.3)))
    out.append(pin(name, 'Metal2', direction, x - 0.04, a, x + 0.04, b))
    info['pins'][name] = [x, a]

emit('BCD_4ROW', out, info)
print('P LAY BCD_4ROW %.2f x %.2f um = %.2f um2, aspect %.3f, CLK spine %.2f um' % (
    WIDTH, HEIGHT, WIDTH * HEIGHT, WIDTH / HEIGHT, HEIGHT - 0.4))
for k, v in sorted(info['tracks'].items()):
    print('P TRACK', k, v)
print('P DONE')
