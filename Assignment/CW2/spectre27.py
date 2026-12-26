"""Run selected checks from a fresh scratch directory with the archived mesim helpers.

The PEX probes refer specifically to the original single-row netlists.
All outputs and Spectre decks are written below the working directory.
"""

import sys
import re
from pathlib import Path
from mesim import W, read, run, gate_delays, energy, crossings, tcross
from mesjk import CLOCK, pwl, capture, measure_capture
from mesbcd import clock, states
import csv


def writer(name, fields):
    w = csv.writer(open(name + ".csv", "w", buffering=1))
    w.writerow(fields.split())
    return w


def bench(d):
    src = W / d
    return (src / "tb.scs").read_text().split("\nsave ")[0] + "\n", (
        {"dut.sp": (src / "dut.sp").read_text()} if (src / "dut.sp").exists() else {}
    )


def sim(tag, body, extra, analysis="t.tran.tran"):
    return read(run(Path.cwd() / tag, body, extra) / analysis)


gates = [
    ("INV", "run5/tr_INV", "run6/INV_W450"),
    ("BUF", "run5/tr_BUF", "run6/post_BUF"),
    ("NAND-A", "run8/nand_A", "run9/nand_A"),
    ("NAND-B", "run8/nand_B", "run9/nand_B"),
    ("STD", "run5/tr_INV", "run6/post_INV_STD"),
]


def check_vt():
    v = writer("vtc", "case view vin y current")
    for case, a, b in gates:
        for view, d in zip(["pre", "post"], [a, b]):
            body, extra = bench(d)
            pin = "B" if case == "NAND-B" else "A"
            body = re.sub(
                "V_" + pin + " .*", "V_" + pin + " (" + pin + " 0) vsource dc=0", body
            )
            r = sim(
                "vt",
                body
                + "save Y VDUT:p\nv dc dev=V_"
                + pin
                + " param=dc start=0 stop=1.1 step=1m\n",
                extra,
                "v.dc",
            )
            for p in r:
                v.writerow([case, view, p["x"], p["Y"], -p["VDUT:p"]])
            print(case, view, len(r))


def check_nand00():
    out = writer("nand_idle", "view A B uW")
    for view, d in [("pre", "run8/nand_A"), ("post", "run9/nand_A")]:
        body, extra = bench(d)
        body = re.sub("V_A .*", "V_A (A 0) vsource dc=0", body).replace(
            "V_B (B 0) vsource dc=1.1", "V_B (B 0) vsource dc=0"
        )
        for x in sim(
            "zero",
            body + "save Y VDUT:p\nv dc dev=V_A param=dc start=0 stop=1.1 step=1.1\n",
            extra,
            "v.dc",
        ):
            out.writerow([view, int(x["x"] > 0), 0, -x["VDUT:p"] * 1.1e6])


def check_dc():
    out = writer("idle", "case view state clk j k uW")
    for case, a, b in [
        ("JK", "run8/jk5", "run9/jk"),
        ("BCD", "runb/pre_seq", "runb/post_seq"),
    ]:
        for view, d in zip(["pre", "post"], [a, b]):
            body, extra = bench(d)
            deck, top = body.split("\nXDUT ")
            pins = top.split(")")[0].strip("(").split()
            nodes = re.search("ic (.*)", top)[1].split()
            states = (
                [
                    (s, c, j, k)
                    for s in range(2)
                    for c in range(2)
                    for j in range(2)
                    for k in range(2)
                ]
                if case == "JK"
                else [(s, c, 0, 0) for s in range(10) for c in range(2)]
            )
            deck += "\nVREF (ref 0) vsource dc=0\n"
            outputs = ["Q", "QB"] if case == "JK" else ["Q0", "Q1", "Q2", "Q3"]
            for i, (s, c, j, k) in enumerate(states):
                u = str(i)
                deck += (
                    "X"
                    + u
                    + " ("
                    + " ".join(x + u if x != "0" else x for x in pins)
                    + ") "
                    + ("JKFF" if case == "JK" else "BCD")
                    + "\n"
                )
                for x, z in [("VDD", 1), ("CLK", c), ("J", j), ("K", k)]:
                    if x in pins:
                        deck += (
                            "V"
                            + x
                            + u
                            + " ("
                            + x
                            + u
                            + " 0) vsource dc=%g\n" % (z * 1.1)
                        )
                deck += (
                    "nodeset "
                    + " ".join(
                        x.split("=")[0].replace("XDUT", "X" + u)
                        + "="
                        + str(1.1 * (((s >> (m // 2)) & 1) ^ (m % 2)))
                        for m, x in enumerate(nodes)
                    )
                    + "\n"
                )
                deck += (
                    "save VVDD" + u + ":p " + " ".join(x + u for x in outputs) + "\n"
                )
            r = sim(
                "idle",
                deck + "v dc dev=VREF param=dc start=0 stop=0.001 step=0.001\n",
                extra,
                "v.dc",
            )[0]
            for i, (s, c, j, k) in enumerate(states):
                bits = [int(r[x + str(i)] > 0.55) for x in outputs]
                assert bits == (
                    [s, 1 - s] if case == "JK" else [(s >> m) & 1 for m in range(4)]
                ), (s, bits)
                assert all(
                    min(abs(r[x + str(i)] - z) for z in (0, 1.1)) < 0.11
                    for x in outputs
                )
                out.writerow(
                    [case, view, s, c, j, k, -1.1e6 * r["VVDD" + str(i) + ":p"]]
                )


def check_arch():
    out = writer("caps", "cell net supply_fF signal_fF clk_fF total_fF")
    for case, d, labels in [
        ("BCD", "runb/post_seq", {n: n for n in "Q0 Q1 Q2 Q3 CLK".split()}),
        (
            "JK",
            "run9/jk",
            dict(
                zip(
                    "17 18 19 20 21 22 4 9 1".split(),
                    "D1 D2 D3 D4 D5 PB P X XB".split(),
                )
            ),
        ),
    ]:
        caps = [
            l.split()[1:4]
            for l in (W / d / "dut.sp").read_text().splitlines()
            if l.startswith("C")
        ]
        for net, label in labels.items():
            c = [0.0, 0.0, 0.0]
            for a, b, v in caps:
                a, b = a.split("#")[0], b.split("#")[0]
                if a == b or net not in (a, b):
                    continue
                other = b if a == net else a
                c[int(other not in ("GND", "VDD", "0"))] += float(v) * 1e15
                if other == "CLK":
                    c[2] += float(v) * 1e15
            out.writerow([case, label] + c + [sum(c[:2])])
    out = writer("standard", "view hl lh tr tf uW")
    for view, d in [("pre", "run5/tr_INV"), ("post", "run6/post_INV_STD")]:
        r = read(W / d / "raw/t.tran.tran")
        out.writerow(
            [view]
            + list(gate_delays(r, "A", "Y", True))
            + [energy(r, "VDUT:p", 10e-9, 20e-9) * 1e14]
        )
    for file, dirs, signals, a, b in [
        (
            "nand",
            ["run8/nand_A", "run9/nand_A", "run8/nand_B", "run9/nand_B"],
            "A B Y VDUT:p",
            10,
            15.4,
        ),
        ("toggle", ["run8/jk5", "run9/jk"], "CLK Q QB VDUT:p", 50, 70),
        ("ptd3", ["run8/jk3"], "CLK XDUT.P Q QB", 0, 20),
    ]:
        out = writer(file, "run time_ns " + signals)
        for d in dirs:
            r = read(W / d / "raw/t.tran.tran")
            for x in r:
                if a <= x["x"] * 1e9 <= b and (
                    file != "nand" or x["x"] * 1e9 < 10.4 or x["x"] * 1e9 >= 15
                ):
                    out.writerow(
                        [d, round(x["x"] * 1e9, 8)]
                        + ["%.7g" % x[k] for k in signals.split()]
                    )


def check_freq():
    out = writer("limits", "view period_ps time_ps clk q0 q1 q2 q3")
    for view, periods in [
        ("pre", [201, 206, 207, 210]),
        ("post", [440, 445, 446, 450]),
    ]:
        body, extra = bench("runb/" + view + "_seq")
        for p in periods:
            deck = (
                re.sub("V_CLK .*", clock(p / 1000), body)
                + "save CLK Q0 Q1 Q2 Q3 VDUT:p"
                + (
                    " XDUT.J3 XDUT.FF3.P XDUT.FF3.X XDUT.FF3.XB"
                    if view == "pre"
                    else ""
                )
                + "\nt tran stop=%dp maxstep=1p\n" % (13 * p)
            )
            r = sim("freq", deck, extra)
            print(view, p, states(r, p / 1000, 12))
            for x in r:
                out.writerow(
                    [view, p, x["x"] * 1e12]
                    + [x[k] for k in ["CLK", "Q0", "Q1", "Q2", "Q3"]]
                )
            if view == "pre":
                with open("path%d.csv" % p, "w") as f:
                    w = csv.writer(f)
                    w.writerow(list(r[0]))
                    w.writerows([x.values() for x in r])


def check_postpath():
    body, extra = bench("runb/post_seq")
    for p in [440, 445]:
        deck = (
            re.sub("V_CLK .*", clock(p / 1000), body)
            + r"save CLK Q0 Q1 Q2 Q3 XDUT.11\#3 XDUT.65\#3 XDUT.75\#9 XDUT.63\#9"
            + "\nt tran stop=%dp maxstep=1p\n" % (9 * p)
        )
        r = sim("postpath", deck, extra)
        print(r[0].keys())
        probes = ["CLK", "Q0", "Q1", "Q2", "Q3"] + [
            next(k for k in r[0] if k.startswith("XDUT." + n))
            for n in ("11", "65", "75", "63")
        ]
        out = writer(
            "path%d" % p, "x CLK Q0 Q1 Q2 Q3 XDUTJ3 XDUTFF3P XDUTFF3X XDUTFF3XB"
        )
        for a in r:
            if 6 * p < a["x"] * 1e12:
                out.writerow([a["x"]] + [a[k] for k in probes])


def check_sens():
    body, extra = bench("runb/post_seq")
    out = writer("coupling", "mode time_ps clk q0 q1 q2 q3")
    body = body.replace("4.99000n", "0.49000n")
    for tag in ["original", "shunt"]:
        if tag == "shunt":
            lines = []
            for line in extra["dut.sp"].splitlines():
                p = line.split()
                if line.startswith("C") and {n.split("#")[0] for n in p[1:3]} == {
                    "CLK",
                    "Q0",
                }:
                    lines.extend(
                        [
                            "%s%s %s 0 %s" % (p[0], k, n, p[3])
                            for k, n in zip("ab", p[1:3])
                        ]
                    )
                else:
                    lines.append(line)
            extra = {"dut.sp": "\n".join(lines) + "\n"}
        r = sim(
            "sens", body + "save CLK Q0 Q1 Q2 Q3\nt tran stop=1n maxstep=1p\n", extra
        )
        for x in r:
            if x["x"] > 450e-12:
                out.writerow(
                    [tag, x["x"] * 1e12 - 500]
                    + [x[k] for k in ["CLK", "Q0", "Q1", "Q2", "Q3"]]
                )


def check_capture():
    """Archive the offset and delay at every original setup/hold bisection step."""
    out = writer("capture", "view direction kind offset_ps tcq_ps")
    for view, d in [("pre", "run8/jk5"), ("post", "run9/jk")]:
        body, extra = bench(d)
        nodes = [a.split("=")[0] for a in re.search("ic (.*)", body)[1].split()]
        body = body.split("V_J (")[0]
        for direction in ("set", "reset"):

            def trial(offset, kind):
                test = capture(body, direction, offset, kind, *nodes)
                rows = sim(
                    "sh", test + "save CLK Q J K\nt tran stop=20n maxstep=2p\n", extra
                )
                value = measure_capture(rows, direction)
                out.writerow([view, direction, kind, offset, value])
                return value

            limit = 1.1 * trial(-1000, "setup")
            for kind, good, bad in [("setup", -600.0, 300.0), ("hold", 600.0, -300.0)]:
                first, last = trial(good, kind), trial(bad, kind)
                assert first is not None and first <= limit
                assert last is None or last > limit
                while abs(good - bad) > 1:
                    mid = (good + bad) / 2
                    delay = trial(mid, kind)
                    if delay is not None and delay <= limit:
                        good = mid
                    else:
                        bad = mid


def check_tight():
    out = writer("tight", "view direction kind offset_ps tcq_ps")
    for view, d, limits in [
        ("post", "run9/jk", [(37.2, 89.4), (21.4, 99.9)]),
        ("pre", "run8/jk5", [(17, 38.4), (14.4, 40.1)]),
    ]:
        body, extra = bench(d)
        nodes = [x.split("=")[0] for x in re.search("ic (.*)", body)[1].split()]
        body = body.split("V_J (")[0]
        for direction, (a, b) in zip(("set", "reset"), limits):
            for kind, offset in [
                ("setup", -400),
                ("setup", a - 1),
                ("setup", a + 1),
                ("hold", b - 1),
                ("hold", b + 1),
            ]:
                active = "J" if direction == "set" else "K"
                init = int(direction == "reset")
                deck = body + pwl(
                    "V_" + active,
                    active,
                    0,
                    (
                        [(0.6 + offset * 0.001, 1)]
                        if kind == "setup"
                        else [(0.15, 1), (0.6 + offset * 0.001, 0)]
                    ),
                )
                deck += (
                    "VK (K 0)" if active == "J" else "VJ (J 0)"
                ) + " vsource dc=0\n"
                deck += (
                    "VCLK (CLK 0) vsource type=pulse val0=0 val1=1.1 delay=590p rise=20p fall=20p width=4.98n period=10n\nic %s=%g %s=%g\n"
                    % (nodes[0], init * 1.1, nodes[1], (1 - init) * 1.1)
                )
                r = sim(
                    "tight", deck + "save Q CLK\nt tran stop=1.4n maxstep=1p\n", extra
                )
                edges = crossings([x["x"] for x in r], [x["Q"] for x in r], 0.55)
                out.writerow(
                    [
                        view,
                        direction,
                        kind,
                        offset,
                        (
                            edges[0] * 1e12 - 600
                            if len(edges) == 1
                            and abs(r[-1]["Q"] - 1.1 * (1 - init)) < 0.11
                            else None
                        ),
                    ]
                )


def check_ptd():
    v = writer("detector", "view delay_ps width_ps peak_V avg_uW")
    trace = writer("pulse_trace", "view time_ps P")
    for view in ["pre", "post", "three"]:
        body, extra = bench("run8/jk3" if view == "three" else "run8/jk5")
        body = body.split("V_J (")[0]
        body = (
            body.replace("CLK GND P VDD) PTD", "CLK GND P DET) PTD")
            .replace(
                "subckt JKFF CLK GND J K Q QB VDD",
                "subckt JKFF CLK GND J K Q QB VDD DET",
            )
            .replace("Q QB VDD) JKFF", "Q QB VDD DET) JKFF")
        )
        if view == "post":
            body = re.sub(
                "subckt PTD5.*?ends PTD5", 'include "dut.sp"', body, flags=re.S
            )
            extra = {"dut.sp": (W / "pv/PTD5/pex/PTD5.pex.sp").read_text()}
        body += (
            "VD (DET 0) vsource dc=1.1\nV_J (J 0) vsource dc=1.1\nV_K (K 0) vsource dc=1.1\nic XDUT.X=0 XDUT.XB=1.1\n"
            + CLOCK
            + "save CLK XDUT.P VD:p Q QB\nt tran stop=30n maxstep=2p\n"
        )
        r = sim("detector", body, extra)
        k = "XDUT.P"
        a = tcross(r, k, 0.55, True, 14e-9, 16e-9)
        b = tcross(r, k, 0.55, False, 14e-9, 16e-9)
        v.writerow(
            [
                view,
                a - 15000,
                b - a,
                max(x[k] for x in r if 14e-9 < x["x"] < 16e-9),
                energy(r, "VD:p", 10e-9, 30e-9) * 5e13,
            ]
        )
        for x in r:
            if 14.95e-9 < x["x"] < 15.4e-9:
                trace.writerow([view, x["x"] * 1e12 - 15000, x[k]])


def check_pulse():
    f = open("pulse.csv", "w", buffering=1)
    out = csv.writer(f)
    out.writerow("view initial width_ps step_ps edges finalQ finalQB result".split())
    for view, d in [("pre", "run8/jk5"), ("post", "run9/jk")]:
        src = W / d
        body = (src / "tb.scs").read_text().split("V_J (")[0]
        extra = {}
        if view == "pre":
            body = body.replace(
                "IPTD (CLK GND P VDD) PTD5",
                "VP (P GND) vsource type=pulse val0=0 val1=1.1 delay=500p rise=5p fall=5p width=WIDTHp period=3n",
            )
            x, xb = "X", "XB"
        else:
            sp = (src / "dut.sp").read_text()
            sp = re.sub(r"^(MX33/\S+\s+)4#(11|9)\s", r"\1isolated ", sp, flags=re.M)
            assert sp.count("isolated") == 2
            extra = {"dut.sp": sp}
            body += "VP (XDUT.4\\#9 0) vsource type=pulse val0=0 val1=1.1 delay=500p rise=5p fall=5p width=WIDTHp period=3n\n"
            x, xb = "9\\#9", "1\\#9"
        body += "V_J (J 0) vsource dc=1.1\nV_K (K 0) vsource dc=1.1\nV_CLK (CLK 0) vsource dc=0\n"
        for q in [0, 1]:

            def test(w, step=1):
                deck = body.replace(
                    "WIDTH", str(w - 5)
                ) + "ic XDUT.%s=%g XDUT.%s=%g\nsave Q QB\nt tran stop=2n maxstep=%gp\n" % (
                    x,
                    q * 1.1,
                    xb,
                    (1 - q) * 1.1,
                    step,
                )
                r = read(run(Path.cwd() / "p", deck, extra) / "t.tran.tran")
                n = len(crossings([a["x"] for a in r], [a["Q"] for a in r], 0.55))
                assert abs(r[0]["Q"] - 1.1 * q) < 0.11
                a, b = r[-1]["Q"], r[-1]["QB"]
                result = (
                    2
                    if n >= 2
                    else int(
                        n == 1
                        and abs(a - 1.1 * (1 - q)) < 0.11
                        and abs(b - q * 1.1) < 0.11
                    )
                )
                out.writerow([view, q, w, step, n, a, b, result])
                return result

            last = 0
            for w in [6, 20, 40, 60, 90, 130, 180, 250, 350, 500, 800]:
                v = test(w)
                for threshold in range(last + 1, v + 1):
                    lo, hi = prev, w
                    while hi - lo > 1:
                        m = (hi + lo) // 2
                        if test(m) >= threshold:
                            hi = m
                        else:
                            lo = m
                    test(lo, 0.5)
                    test(hi, 0.5)
                last, prev = v, w
                if v == 2:
                    break


def check_batch():
    out = writer(
        "window",
        "view initial width_ps step_ps q_edges x_edges q_end qb_end peakQ width_rx",
    )
    for view, d in [("post", "run9/jk"), ("pre", "run8/jk5")]:
        body, extra = bench(d)
        body = body.split("XDUT (")[0]
        if view == "pre":
            body = body.replace("IPTD (CLK GND P VDD) PTD5", "").replace(
                "subckt JKFF CLK GND J K Q QB VDD", "subckt JKFF CLK GND J K Q QB VDD P"
            )
            x, xb, rx = "X", "XB", "P"
        else:
            sp = extra["dut.sp"]
            sp = re.sub(r"^(MX33/\S+\s+)4#(11|9)\s", r"\1isolated ", sp, flags=re.M)
            assert sp.count("isolated") == 2
            extra = {
                "dut.sp": re.sub(
                    r"(?<!\S)4#9(?=\s)",
                    "PIN",
                    sp.replace(
                        ".SUBCKT JKFF CLK GND J K Q QB VDD",
                        ".SUBCKT JKFF CLK GND J K Q QB VDD PIN",
                    ),
                )
            }
            x, xb, rx = "9\\#9", "1\\#9", "4\\#6"

        def batch(widths, step):
            deck = body + "VS (dd 0) vsource dc=1.1\n"
            names = []
            for w in widths:
                for q in [0, 1]:
                    u = str(w) + "b" + str(q)
                    deck += "X%s (0 0 dd dd q%s b%s dd p%s) JKFF\n" % (u, u, u, u)
                    deck += (
                        "V%s (p%s 0) vsource type=pulse val0=0 val1=1.1 delay=300p rise=5p fall=5p width=%dp period=3n\n"
                        % (u, u, w - 5)
                    )
                    deck += (
                        "C%s (q%s 0) capacitor c=10f\nCB%s (b%s 0) capacitor c=10f\n"
                        % (u, u, u, u)
                    )
                    deck += "ic X%s.%s=%g X%s.%s=%g\n" % (
                        u,
                        x,
                        q * 1.1,
                        u,
                        xb,
                        (1 - q) * 1.1,
                    )
                    probes = [
                        "q" + u,
                        "b" + u,
                        "X" + u + "." + x,
                        "X" + u + "." + rx if view == "post" else "p" + u,
                    ]
                    deck += "save " + " ".join(probes) + "\n"
                    names.append((w, q, probes))
            r = sim("batch", deck + "t tran stop=1500p maxstep=%gp\n" % step, extra)
            keys = {k.replace("\\", ""): k for k in r[0]}
            t = [a["x"] for a in r]
            for w, q, probes in names:
                v, b, z, p = [[a[keys[k.replace("\\", "")]] for a in r] for k in probes]
                assert abs(v[0] - q * 1.1) < 0.11
                n, m = [len(crossings(t, a, 0.55)) for a in (v, z)]
                a, c = crossings(t, p, 0.55)
                out.writerow(
                    [
                        view,
                        q,
                        w,
                        step,
                        n,
                        m,
                        v[-1],
                        b[-1],
                        max(v) if not q else min(v),
                        (c - a) * 1e12,
                    ]
                )
                yield q, w, (n, m)

        old = {}
        fine = set()
        for start in range(10, 311, 50):
            for q, w, result in batch(range(start, min(start + 50, 311), 10), 1):
                print(view, q, w, result)
                if q in old and old[q] != result:
                    fine.update(range(w - 10, w + 1))
                old[q] = result
        for i in range(0, len(fine), 7):
            list(batch(sorted(fine)[i : i + 7], 0.5))


if __name__ == "__main__":
    checks = {
        "vt": check_vt,
        "nand00": check_nand00,
        "dc": check_dc,
        "arch": check_arch,
        "freq": check_freq,
        "postpath": check_postpath,
        "sens": check_sens,
        "tight": check_tight,
        "capture": check_capture,
        "ptd": check_ptd,
        "pulse": check_pulse,
        "batch": check_batch,
    }
    if not sys.argv[1:] or not set(sys.argv[1:]) <= set(checks):
        sys.exit("Choose experiments: " + ", ".join(checks))
    if any(Path.cwd().iterdir()):
        sys.exit("Run in an empty scratch directory.")
    for key in sys.argv[1:]:
        checks[key]()
