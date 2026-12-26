"""Run from CW2: python verify27.py, then python power_breakdown.py."""

from pathlib import Path
import csv
import numpy as np
import matplotlib.pyplot as plt

root = Path("data/verification")
plt.rcParams.update(
    {
        "font.size": 12,
        "axes.spines.top": False,
        "axes.spines.right": False,
        "axes.grid": True,
        "grid.alpha": 0.18,
        "legend.frameon": False,
    }
)
blue, red = "#136487", "#b8461f"


def read(name):
    return np.genfromtxt(
        root / (name + ".csv"), delimiter=",", names=True, dtype=None, encoding="utf8"
    )


def write(name, header, rows):
    with (root / (name + ".csv")).open("w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(header.split())
        w.writerows(rows)


def save(fig, name):
    fig.savefig(root / (name + ".pdf"))
    plt.close(fig)


dc, idle = read("vtc"), read("idle")
margins, weights, leakage = [], [], []
fig, axes = plt.subplots(1, 3, figsize=(9, 3.3), layout="constrained", sharey=True)
for view, color in [("pre", blue), ("post", red)]:
    for i, case in enumerate(["INV", "BUF", "NAND-A", "NAND-B", "STD"]):
        a = dc[(dc["view"] == view) & (dc["case"] == case)]
        x, y = a["vin"], a["y"]
        gain = np.gradient(y, x) * (1 if case == "BUF" else -1)
        ix = np.flatnonzero(gain >= 1)
        lo, hi = x[ix[0]], x[ix[-1]]
        margins.append([case, view, *np.round([lo, hi, lo, 1.1 - hi], 4)])
        if case != "STD":
            ax = axes[min(i, 2)]
            ax.plot(
                x,
                y,
                "--" if i == 3 else "-",
                color=color,
                label=(case[-1] + " " if i >= 2 else "") + view,
            )
            ax.set(title=case.split("-")[0], xlabel="Input (V)", xlim=(0.39, 0.68))
            ax.legend(fontsize=11)
        for k in (0, 1):
            weights.append([case, view, str(k), 0.5, 1.1e6 * a["current"][k * (-1)]])
    for case in ["BCD", "JK", "Toggle"]:
        a = idle[
            (idle["view"] == view)
            & (idle["case"] == ("BCD" if case == "BCD" else "JK"))
        ]
        for r in a:
            q, c, j, k = [int(r[t]) for t in ["state", "clk", "j", "k"]]
            if case == "BCD":
                frac = 1 / 20
            elif case == "Toggle":
                frac = 0.25 if j == k == 1 else 0
            else:
                # Each clock: first half before capture, second half after capture.
                states = [0, 0, 1, 1, 0, 1, 0, 1, 0, 0, 0]
                seq = list(
                    zip(
                        states[c : c + 10],
                        [0, 1, 0, 0, 1, 1, 1, 1, 0, 0],
                        [0, 0, 0, 1, 0, 1, 1, 1, 1, 0],
                    )
                )
                frac = seq.count((q, j, k)) / 20
            weights.append([case, view, "%d:%d:%d:%d" % (q, c, j, k), frac, r["uW"]])
    for case in ["INV", "BUF", "NAND-A", "NAND-B", "BCD", "JK", "Toggle"]:
        group = [r for r in weights if r[:2] == [case, view]]
        assert abs(sum(r[3] for r in group) - 1) < 1e-9
        leakage.append([case, view, sum(r[3] * r[4] for r in group)])
axes[0].set_ylabel("Output (V)")
save(fig, "transfer")
write("margins", "case view VIL VIH NML NMH", margins)
write("weights", "case view input_or_state_clk_j_k occupancy uW", weights)
write("../leakage", "case view leak_uW", leakage)

fig, axes = plt.subplots(1, 2, figsize=(8, 3.5), layout="constrained")
for name, color in [("three", "#68696f"), ("pre", blue), ("post", red)]:
    a = read("pulse_trace")
    a = a[a["view"] == name]
    axes[0].plot(
        a["time_ps"],
        a["P"],
        color=color,
        label={"three": "3 pre", "pre": "5 pre", "post": "5 post"}[name],
    )
axes[0].set(xlabel="From CLK rise (ps)", ylabel="Pulse (V)", xlim=(-10, 240))
axes[0].legend(fontsize=10)
a = read("coupling")
for mode, color in [("original", blue), ("shunt", red)]:
    b = a[a["mode"] == mode]
    axes[1].plot(b["time_ps"], 1000 * b["q0"], label=mode, color=color)
axes[1].set(
    xlabel="From CLK rise (ps)", ylabel="Q0 (mV)", xlim=(-35, 85), ylim=(-5, 160)
)
axes[1].legend(fontsize=10)
save(fig, "pulse_coupling")

fig, axes = plt.subplots(
    4, 2, figsize=(8.6, 6), layout="constrained", sharex="col", sharey=True
)
for col, periods in enumerate([(201, 206), (440, 445)]):
    for period, color, style in zip(periods, [red, blue], ["-", "--"]):
        a = read("path" + str(period))
        t = a["x"] * 1e12 - 7.5 * period
        for ax, key, label in zip(
            axes[:, col],
            ["XDUTJ3", "XDUTFF3P", "XDUTFF3X", "Q3"],
            ["J3", "P", "X", "Q3"],
        ):
            ax.plot(t, a[key], style, color=color, label=str(period) + " ps")
            ax.set(
                xlim=(-55, 380 if col else 220),
                ylim=(-0.1, 1.23),
                yticks=[0, 0.55, 1.1],
            )
            if not col:
                ax.set_ylabel(label + " (V)")
            ax.axvline(0, c="gray", ls=":")
    axes[0, col].legend(loc="upper left", bbox_to_anchor=(0, 1.4), ncols=2, fontsize=11)
    axes[-1, col].set_xlabel("From clock edge 8 (ps)")
save(fig, "failure")

fig, axes = plt.subplots(2, 1, figsize=(8, 4.4), layout="constrained", sharex=True)
grid = read("window")
for ax, view in zip(axes, ["pre", "post"]):
    checks = read("pulse")
    for q, color, shift in [(0, blue, -0.07), (1, red, 0.07)]:
        a = grid[
            (grid["initial"] == q) & (grid["step_ps"] == 1) & (grid["view"] == view)
        ]
        b = checks[
            (checks["initial"] == q)
            & (checks["view"] == view)
            & (checks["step_ps"] == 0.5)
        ]
        ax.scatter(
            a["width_ps"],
            a["q_edges"] + shift,
            s=21,
            color=color,
            label="Initial Q = " + str(q),
        )
        ax.scatter(
            b["width_ps"], b["edges"] + shift, s=50, facecolors="none", edgecolors=color
        )
    ax.set(
        yticks=[0, 1, 2], ylim=(-0.35, 2.35), xlim=(0, 320), ylabel=view + " : Q edges"
    )
axes[0].legend(loc="center right", fontsize=11)
axes[-1].set_xlabel("Commanded 50% pulse width (ps)")
save(fig, "window_plot")

fig, axes = plt.subplots(1, 2, figsize=(8, 3.3), layout="constrained", sharey=True)
a = read("nand")
for ax, t0, label in zip(axes, [10, 15], ["fall", "rise"]):
    for name, c in [("A", blue), ("B", red)]:
        for num, ls in [("8", "--"), ("9", "-")]:
            m = (a["run"] == "run" + num + "/nand_" + name) & (
                abs(a["time_ns"] - t0) < 0.22
            )
            ax.plot(
                1000 * (a["time_ns"][m] - t0) - 10,
                a["Y"][m],
                ls,
                color=c,
                label=name + (" pre" if num == "8" else " post"),
            )
    ax.set(title="Y " + label, xlabel="From input midpoint (ps)", xlim=(-10, 190))
axes[0].legend(fontsize=10)
axes[0].set_ylabel("Output (V)")
save(fig, "nand_edges")

a = read("limits")
rows = []
for view, p in sorted(set(zip(a["view"], a["period_ps"]))):
    b = a[(a["view"] == view) & (a["period_ps"] == p)]
    states = []
    for cycle in range(13):
        ix = np.searchsorted(b["time_ps"], (cycle + 0.5) * p - 10, side="right") - 1
        volts = [b["q" + str(k)][ix] for k in range(4)]
        states.append(
            -1
            if any(0.22 < v < 0.88 for v in volts)
            else sum(2**k for k, v in enumerate(volts) if v > 0.55)
        )
    rows.append([view, p] + states)
write("counts", "view period_ps " + " ".join("s" + str(i) for i in range(13)), rows)

fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), layout="constrained")
c = read("caps")
for ax, cell in zip(axes, ["JK", "BCD"]):
    b = c[c["cell"] == cell]
    ax.barh(b["net"], b["supply_fF"], color=blue, label="To rails")
    ax.barh(
        b["net"],
        b["signal_fF"],
        left=b["supply_fF"],
        color="#efa747",
        label="To signals",
    )
    ax.set(xlabel="Explicit capacitance (fF)", title=cell)
    ax.invert_yaxis()
axes[1].legend(loc="center right", fontsize=10)
save(fig, "parasitics")

a = read("tight")
summary = []
fig, axes = plt.subplots(1, 2, figsize=(8.6, 3.8), layout="constrained")
for ax, kind in zip(axes, ["setup", "hold"]):
    for i, (view, direction) in enumerate(
        [("pre", "set"), ("pre", "reset"), ("post", "set"), ("post", "reset")]
    ):
        b = a[(a["view"] == view) & (a["direction"] == direction)]
        nominal = b["tcq_ps"][b["offset_ps"] == -400][0]
        b = b[(b["kind"] == kind) & (b["offset_ps"] != -400)]
        ratio = 100 * (b["tcq_ps"] / nominal - 1)
        assert min(ratio) < 10 < max(ratio)
        for j in range(2):
            summary.append(
                [
                    view,
                    direction,
                    kind,
                    b["offset_ps"][j],
                    round(nominal, 4),
                    round(ratio[j], 3),
                    int(ratio[j] <= 10),
                ]
            )
        ax.plot([i, i], ratio, c="#888888")
        ax.scatter(
            [i, i],
            ratio,
            color=[blue if z < 10 else red for z in ratio],
            s=44,
            zorder=3,
        )
    ax.axhline(10, ls="--", color="black", lw=1)
    ax.set(
        xticks=range(4),
        xticklabels=["Pre\nset", "Pre\nreset", "Post\nset", "Post\nreset"],
        title=kind.capitalize(),
        xlim=(-0.45, 3.45),
    )
axes[0].set_ylabel("Clock-to-Q increase (%)")
save(fig, "capture_check")
write(
    "thresholds", "view direction test offset_ps nominal_ps increase_pct pass", summary
)
