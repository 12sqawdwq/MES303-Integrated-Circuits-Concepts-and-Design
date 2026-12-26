"""Run from the archived GPDK045 work directory with its mesim reader; stdout is CSV."""
import csv
import sys
from pathlib import Path
from statistics import mean
from mesim import read, crossings, energy

writer = csv.writer(sys.stdout, lineterminator="\n")
writer.writerow("case view pin start_ns stop_ns rises tr_ps tf_ps delay_rise_ps delay_fall_ps avg_uW".split())
for name, pre, post in [
    ("INV", "run5/tr_INV", "post-site"), ("BUF", "run5/tr_BUF", "run6/post_BUF"),
    ("NAND-A", "run8/nand_A", "run9/nand_A"), ("NAND-B", "run8/nand_B", "run9/nand_B"),
    ("JK", "run8/jk5", "run9/jk"), ("BCD", "runb/pre_seq", "runb/post_seq")]:
    for view, run in zip(("pre", "post"), (pre, post)):
        rows = read(Path(run) / "raw/t.tran.tran")
        t = [r["x"] for r in rows]
        keys = {k.upper(): k for k in rows[0]}

        def edges(pin, v, up):
            return crossings(t, [r[keys[pin]] for r in rows], v, up)

        seq = name in ("JK", "BCD")
        ref = "CLK" if seq else "B" if name == "NAND-B" else "A"
        pins = {"JK": ["Q", "QB"], "BCD": ["Q0", "Q1", "Q2", "Q3"]}.get(name, ["Y"])
        windows = {"JK": [(0, 100), (50, 70)], "BCD": [(100, 200)]}.get(name, [(10, 20)])
        for a, b in windows:
            power = energy(rows, keys["VDUT:P"], a*1e-9, b*1e-9)*1e15/(b-a)
            for pin in pins:
                slew, delay = [], []
                for up in (True, False):
                    events = [x for x in edges(pin, .55, up) if a*1e-9 <= x < b*1e-9]
                    if up:
                        rises = len(events)
                    lead = edges(pin, .11 if up else .99, up)
                    tail = edges(pin, .99 if up else .11, up)
                    cause = edges(ref, .55, seq or (up if name == "BUF" else not up))
                    widths, lags = [], []
                    for x in events:
                        widths.append(min(y for y in tail if y >= x)-max(y for y in lead if y <= x))
                        lags.append(x-max(y for y in cause if y <= x))
                    assert max(widths+lags) < 1e-9
                    slew.append(mean(widths)*1e12)
                    delay.append(mean(lags)*1e12)
                writer.writerow([name if a != 50 else "Toggle", view, pin, a, b, rises] +
                                [round(v, 6) for v in slew+delay+[power]])
