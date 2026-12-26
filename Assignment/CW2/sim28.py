"""Issue #28: post-layout runs of the 4-row counter BCD_4ROW on the unchanged single-row bench.

Runs on the server next to mesim.py, mesbcd.py and mespex.py. The testbench, loads, edges, model
section, 5 ps maximum step and the 5 ps period bisection (state sampled 10 ps before each edge) are
those of the single-row run (sim12.py); only the extracted DUT netlist changes. Coupling,
capacitance and clock-to-Q are measured with the same code for both layouts.
usage: python3 sim28.py   (writes runb/post4_*, out/28/*.csv)
"""
import re
from mesbcd import *
from mespex import *

CELL, TAG = 'BCD_4ROW', 'post4'
UNITS = {'': 1.0, 'f': 1e-15, 'a': 1e-18, 'p': 1e-12}


def pex_text(cell):
    return re.sub(r'\n\+', ' ', (W / 'pv' / cell / 'pex' / (cell + '.pex.sp')).read_text())


def caps(cell):
    """Total and CLK-coupled capacitance of CLK and Q0..Q3 in the Quantus netlist, fF."""
    total, clk = {}, {}
    for line in pex_text(cell).split('\n'):
        p = line.split()
        if len(p) < 4 or not p[0].startswith('C'):
            continue
        m = re.match(r'([0-9.eE+-]+)([fap]?)$', p[3])
        if not m:
            continue
        c = float(m.group(1)) * UNITS[m.group(2)] * 1e15
        a, b = p[1].split('#')[0], p[2].split('#')[0]
        if a == b:
            continue
        for x, y in ((a, b), (b, a)):
            if re.match(r'(Q[0-3]|CLK)$', x):
                total[x] = total.get(x, 0) + c
                if y == 'CLK':
                    clk[x] = clk.get(x, 0) + c
    return total, clk


def glitch(rows, bit):
    """Largest value of a low output within 50 ps after a rising clock edge (sim12/glitch12 metric)."""
    k = 'Q%d' % bit
    low = [r[k] for r in rows if 0 <= (r['x'] - 4.99e-9) % 10e-9 < 0.05e-9 and r[k] < 0.55]
    return max(low), max(r[k] for r in rows), min(r[k] for r in rows)


def clkq(rows, bit, rising):
    xs = [r['x'] for r in rows]
    d = [((t - 5e-9) % 10e-9) * 1e12 for t in crossings(xs, [r['Q%d' % bit] for r in rows], 0.55, rising) if t > 5e-9]
    return len(d), sum(d) / len(d), min(d), max(d)


deck, extra = post_deck('TB_BCD', CELL)
body = '\n'.join(l for l in deck.split('\n') if not l.startswith('V_CLK ')) + '\n'
text = pex_text(CELL)
devs = [l.split() for l in text.split('\n') if l.startswith('M')]
base = lambda n: n.split('#')[0]
pmos = [(base(p[1]), base(p[2]), base(p[3]), p[2]) for p in devs if len(p) > 5 and p[5] == 'g45p1svt']
gates_of = lambda net: {g for d, g, s, _ in pmos if net in (d, s)}
outputs_of = lambda gate: {n for d, g, s, _ in pmos if g == gate for n in (d, s)} - {'VDD'}
node = lambda net: 'XDUT.' + next(p[2] for p in devs if base(p[2]) == net).replace('#', '\\#')
nodes = []
for bit in range(4):
    xb, = gates_of('Q%d' % bit)
    x, = outputs_of(xb) & gates_of(xb)
    nodes.append((node(x), node(xb)))
clk = {}
for p in devs:
    if base(p[2]) == 'CLK' and '#' in p[2]:
        clk.setdefault(p[0].split('/')[0], []).append(p[2])
assert len(clk) == 4, sorted(clk)
taps = sorted({n for v in clk.values() for n in v})
save = ' ' + ' '.join('XDUT.' + n.replace('#', '\\#') for n in taps)

# 1. two decades at 100 MHz, 22 edges from a settled 0
rows = simulate('runb/%s_seq' % TAG, body, nodes, 0, 22, 10.0, save, extra, '5p')
got = states(rows, 10.0, 22)
print('P %s sequence %s %s' % (TAG, ','.join(map(str, got)), 'PASS' if got == path(0, 22) else 'FAIL'))

# 2. recovery from the six unused states
for start in range(10, 16):
    got = states(simulate('runb/%s_i%d' % (TAG, start), body, nodes, start, 6, 10.0, '', extra, '5p'), 10.0, 6)
    legal = next((k for k, v in enumerate(got) if 0 <= v <= 9), None)
    print('P %s illegal %d path %s legal_after %s matches_equations %s' % (
        TAG, start, ','.join(map(str, got)), legal, got == path(start, 6)))

# 3. power over ten periods between settled zeros at the same clock phase
e = energy(rows, 'VDUT:p', 100e-9, 200e-9)
print('P %s power_uW %.4f energy_per_count_fJ %.3f' % (TAG, e / 100e-9 * 1e6, e / 10 * 1e15))


# 4. minimum period: the single-row bisection (12 edges, 5 ps), then a 22-edge confirmation
def works(period_ns, edges=12):
    got = states(simulate('runb/%s_f' % TAG, body, nodes, 0, edges, period_ns, '', extra, '5p'), period_ns, edges)
    return got == path(0, edges)


good, bad = 2.0, 0.1
assert works(good) and not works(bad)
while good - bad > 0.005:
    mid = (good + bad) / 2
    if works(mid):
        good = mid
    else:
        bad = mid
print('P %s min_period_ps %.0f fmax_GHz %.3f (last fail %.0f ps)' % (TAG, good * 1000, 1 / good, bad * 1000))
print('P %s two_decades_at_min %s below_min %s' % (TAG, works(good, 22), works(good - 0.005, 22)))
print('P %s longer_periods_pass %s' % (TAG, ' '.join(
    '%.0fps:%s' % (good * k * 1000, works(good * k)) for k in (1.1, 1.25, 1.5, 2.0, 3.0, 5.0))))

# 5. clock-to-Q, skew, coupling: new layout and the archived single-row run with identical code
old = read(W / 'runb/post_seq/raw/t.tran.tran')
for name, r in (('single', old), ('4row', rows)):
    for bit in range(4):
        up, down = clkq(r, bit, True), clkq(r, bit, False)
        peak = glitch(r, bit)
        print('P CLKQ %s Q%d rise n %d mean %.1f | fall n %d mean %.1f | bump_V %.4f max_V %.3f min_V %.3f' % (
            name, bit, up[0], up[1], down[0], down[1], peak[0], peak[1], peak[2]))
for cell in ('BCD', CELL):
    total, coupled = caps(cell)
    print('P CAP %s %s' % (cell, ' '.join('%s total %.2f to_CLK %.3f' % (k, total[k], coupled.get(k, 0))
                                          for k in ('CLK', 'Q0', 'Q1', 'Q2', 'Q3'))))
keys = {k.replace('\\', '').split('XDUT.')[-1]: k for k in rows[0] if 'CLK#' in k.replace('\\', '')}
t_ref = tcross(rows, 'CLK', 0.55, True, 100e-9, 110e-9)
arrive = {n: tcross(rows, keys[n], 0.55, True, 100e-9, 110e-9) - t_ref for n in taps}
per = sorted((sum(arrive[n] for n in v) / len(v), k) for k, v in clk.items())
for mean, k in per:
    print('P SKEW %s mean_ps %.3f' % (k, mean))
print('P SKEW max_minus_min_ps %.3f between_ff_means_ps %.3f' % (
    max(arrive.values()) - min(arrive.values()), per[-1][0] - per[0][0]))

# 6. fine-step trace for the report: native 5 ps step, supply current drawn by the DUT
fine = resample(rows, ['CLK', 'Q3', 'Q2', 'Q1', 'Q0', 'VDUT:p'], 230e-9, 5e-12)
csv('out/28/tran_bcd_4row_post.csv', 'time_s,vclk_V,vq3_V,vq2_V,vq1_V,vq0_V,ivdd_A',
    [r[:6] + [-r[6]] for r in fine])
print('P DONE')
