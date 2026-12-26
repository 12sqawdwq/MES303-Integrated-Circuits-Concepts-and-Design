"""Generate restrained journal-style multi-panel composite figures for the CW2 report.

Outputs:
  - data/nature_waveforms.pdf : 2x2 cross-hierarchy pre/post & 4-row waveform comparison
  - data/nature_summary.pdf   : 1x2 delay/period hierarchy + three-part power breakdown
"""

import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

# Restrained journal typography (IEEE JSSC / Nature): serif text, thin lines,
# muted palette, no in-plot callouts. All numbers live in the LaTeX captions.
plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "STIXGeneral", "DejaVu Serif"],
    "mathtext.fontset": "stix",
    "font.size": 8.0,
    "axes.labelsize": 8.0,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.2,
    "axes.linewidth": 0.6,
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "xtick.major.size": 2.8,
    "ytick.major.size": 2.8,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "lines.linewidth": 1.0,
    "legend.handlelength": 1.8,
    "legend.borderaxespad": 0.3,
    "legend.labelspacing": 0.3,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

C_BLK = "#333333"   # stimulus / reference
C_BLU = "#3A5F8F"   # schematic / external load
C_RED = "#B5523B"   # single-row post-layout
C_GRN = "#4C8C6B"   # 4-row bit-slice post-layout
C_LBL = "#A9BCD3"   # theory / schematic internal
C_REF = "#B0B0B0"   # quiet reference lines


def load_csv_cols(path):
    with open(path, "r", encoding="utf-8") as f:
        r = csv.DictReader(f)
        cols = {k: [] for k in r.fieldnames}
        for row in r:
            for k in cols:
                cols[k].append(float(row[k]))
    return {k: np.array(v) for k, v in cols.items()}


def style_ax(ax, panel_label):
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.tick_params(length=2.8, width=0.6, pad=2)
    ax.text(-0.13, 1.04, panel_label, transform=ax.transAxes,
            fontsize=9.5, fontweight="bold", va="bottom", ha="left")


def ref_line(ax, y=0.55):
    ax.axhline(y, color=C_REF, lw=0.5, ls=(0, (4, 3)), zorder=0)


def find_rising_edge(t, v, t_min, thresh=0.55):
    m = t >= t_min
    idx = np.where(m[:-1] & (v[:-1] < thresh) & (v[1:] >= thresh))[0]
    i = idx[0]
    return t[i] + (thresh - v[i]) / (v[i + 1] - v[i]) * (t[i + 1] - t[i])


def window(t, lo, hi):
    return (t >= lo) & (t <= hi)


def make_waveforms():
    fig, axes = plt.subplots(2, 2, figsize=(7.0, 4.8), dpi=300)
    fig.subplots_adjust(left=0.08, right=0.985, top=0.95, bottom=0.10,
                        wspace=0.26, hspace=0.42)
    leg = dict(frameon=False, loc="lower right")

    # (a) Task 1 buffer rising edge
    ax = axes[0, 0]
    b_pre = load_csv_cols(DATA / "task1/tran_buf_pre.csv")
    b_post = load_csv_cols(DATA / "task1/tran_buf_post.csv")
    t0 = find_rising_edge(b_pre["time_s"], b_pre["va_V"], 9.0e-9)
    tp_pre = (b_pre["time_s"] - t0) * 1e12
    tp_post = (b_post["time_s"] - t0) * 1e12
    m1, m2 = window(tp_pre, -20, 115), window(tp_post, -20, 115)
    ref_line(ax)
    ax.plot(tp_pre[m1], b_pre["va_V"][m1], color=C_BLK, lw=0.8, ls="--", label="Input A")
    ax.plot(tp_pre[m1], b_pre["vy_V"][m1], color=C_BLU, label="Schematic")
    ax.plot(tp_post[m2], b_post["vy_V"][m2], color=C_RED, label="Post-layout")
    ax.set_xlim(-20, 115)
    ax.set_ylim(-0.05, 1.18)
    ax.set_xlabel("Time from input 50% crossing (ps)")
    ax.set_ylabel("Voltage (V)")
    ax.legend(**leg)
    style_ax(ax, "(a)")

    # (b) Task 2 JKFF clock-to-Q, Q rising
    ax = axes[0, 1]
    j_pre = load_csv_cols(DATA / "task2/tran_jkff_ptd5.csv")
    j_post = load_csv_cols(DATA / "task2/tran_jkff_post.csv")
    tq0 = find_rising_edge(j_pre["time_s"], j_pre["vq_V"], 5.0e-9)
    tclk = find_rising_edge(j_pre["time_s"], j_pre["vclk_V"], tq0 - 2e-9)
    tj_pre = (j_pre["time_s"] - tclk) * 1e12
    tj_post = (j_post["time_s"] - tclk) * 1e12
    m1, m2 = window(tj_pre, -30, 360), window(tj_post, -30, 360)
    ref_line(ax)
    ax.plot(tj_pre[m1], j_pre["vclk_V"][m1], color=C_BLK, lw=0.8, ls="--", label="CLK")
    ax.plot(tj_pre[m1], j_pre["vq_V"][m1], color=C_BLU, label="Schematic")
    ax.plot(tj_post[m2], j_post["vq_V"][m2], color=C_RED, label="Post-layout")
    ax.set_xlim(-30, 360)
    ax.set_ylim(-0.05, 1.18)
    ax.set_xlabel("Time from CLK 50% rising edge (ps)")
    ax.set_ylabel("Voltage (V)")
    ax.legend(**leg)
    style_ax(ax, "(b)")

    # (c) Task 3 BCD Q0 rising edge: schematic vs 1-row vs 4-row
    ax = axes[1, 0]
    c_pre = load_csv_cols(DATA / "task3/tran_bcd_pre.csv")
    c_1r = load_csv_cols(DATA / "task3/tran_bcd_post.csv")
    c_4r = load_csv_cols(DATA / "task3/tran_bcd_4row_post.csv")
    tq_c = find_rising_edge(c_pre["time_s"], c_pre["vq0_V"], 20.0e-9)
    tc0 = find_rising_edge(c_pre["time_s"], c_pre["vclk_V"], tq_c - 2e-9)
    tc_pre = (c_pre["time_s"] - tc0) * 1e12
    tc_1r = (c_1r["time_s"] - tc0) * 1e12
    tc_4r = (c_4r["time_s"] - tc0) * 1e12
    m_pre, m_1r, m_4r = (window(tc_pre, -40, 500), window(tc_1r, -40, 500),
                         window(tc_4r, -40, 500))
    ref_line(ax)
    ax.plot(tc_4r[m_4r], c_4r["vclk_V"][m_4r], color=C_BLK, lw=0.8, ls="--", label="CLK")
    ax.plot(tc_pre[m_pre], c_pre["vq0_V"][m_pre], color=C_BLU, label="Schematic")
    ax.plot(tc_1r[m_1r], c_1r["vq0_V"][m_1r], color=C_RED, label="1-Row post")
    ax.plot(tc_4r[m_4r], c_4r["vq0_V"][m_4r], color=C_GRN, label="4-Row post")
    ax.set_xlim(-40, 500)
    ax.set_ylim(-0.05, 1.18)
    ax.set_xlabel("Time from CLK 50% rising edge (ps)")
    ax.set_ylabel("Voltage (V)")
    ax.legend(**leg)
    style_ax(ax, "(c)")

    # (d) Q0 held low at a CLK edge: clock-coupling spike, 1-row vs 4-row
    ax = axes[1, 1]
    mz_1r, mz_4r = window(tc_1r, -30, 140), window(tc_4r, -30, 140)
    ax.axvline(0, color=C_REF, lw=0.5, ls=(0, (4, 3)), zorder=0)
    ax.axhline(0, color=C_REF, lw=0.5, zorder=0)
    ax.plot(tc_1r[mz_1r], c_1r["vq0_V"][mz_1r] * 1e3, color=C_RED, label="1-Row post")
    ax.plot(tc_4r[mz_4r], c_4r["vq0_V"][mz_4r] * 1e3, color=C_GRN, label="4-Row post")
    ax.set_xlim(-30, 140)
    ax.set_ylim(-15, 175)
    ax.set_xlabel("Time from CLK 50% rising edge (ps)")
    ax.set_ylabel("$Q_0$ voltage (mV)")
    ax.legend(frameon=False, loc="upper right")
    style_ax(ax, "(d)")

    out = DATA / "nature_waveforms.pdf"
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    print(f"Saved {out}")


def make_summary():
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 2.9), dpi=300)
    fig.subplots_adjust(left=0.08, right=0.985, top=0.90, bottom=0.19, wspace=0.26)
    bar = dict(edgecolor="none")

    # (a) Delay / minimum period across the hierarchy
    ax = axes[0]
    labels = ["INV\n$t_{\\mathrm{pd}}$", "NAND2\n$t_{\\mathrm{pd}}$", "BUF\n$t_{\\mathrm{pd}}$",
              "JKFF\n$t_{\\mathrm{cq}}$", "BCD\n$T_{\\min}$"]
    theory = [46.0, 47.6, 24.7, 92.3, 131.3]
    schem = [51.9, 55.2, 38.8, 138.0, 206.0]
    post1 = [55.1, 59.2, 48.7, 241.0, 445.0]
    x = np.arange(len(labels))
    w = 0.2
    # Three bars per group; the BCD group carries a fourth (4-row) bar,
    # so it is re-centred to keep the group symmetric about its tick.
    off3 = np.array([-1, 0, 1]) * w
    off4 = np.array([-1.5, -0.5, 0.5, 1.5]) * w
    for i in range(len(labels)):
        off = off4 if i == len(labels) - 1 else off3
        lab = i == 0
        ax.bar(x[i] + off[0], theory[i], w, color=C_LBL, label="Theory" if lab else None, **bar)
        ax.bar(x[i] + off[1], schem[i], w, color=C_BLU, label="Schematic" if lab else None, **bar)
        ax.bar(x[i] + off[2], post1[i], w, color=C_RED, label="Post-layout" if lab else None, **bar)
    ax.bar(x[-1] + off4[3], 404.0, w, color=C_GRN, label="4-Row post", **bar)
    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel("Delay or minimum period (ps)")
    ax.set_ylim(0, 480)
    ax.set_xlim(-0.55, len(labels) - 0.45)
    ax.legend(frameon=False, loc="upper left")
    style_ax(ax, "(a)")

    # (b) Average supply power at 100 MHz: external load + internal
    ax = axes[1]
    pb = {}
    with open(DATA / "power_breakdown.csv", "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            pb[(row["case"], row["view"])] = (float(row["load_uW"]),
                                              float(row["internal_est_uW"]))
    groups = [
        ("INV", "INV"), ("NAND2", "NAND-B"), ("BUF", "BUF"),
        ("JKFF", "Toggle"), ("BCD\n1-Row", "BCD"),
    ]
    x = np.arange(len(groups) + 1)
    w = 0.34
    xp = x[:-1]
    pre = [pb[(k, "pre")] for _, k in groups]
    post = [pb[(k, "post")] for _, k in groups]
    pre_load, pre_int = zip(*pre)
    post_load, post_int = zip(*post)

    ax.bar(xp - w / 2, pre_load, w, color=C_BLU, label="External load", **bar)
    ax.bar(xp - w / 2, pre_int, w, bottom=pre_load, color=C_LBL, label="Internal (sch.)", **bar)
    ax.bar(xp + w / 2, post_load, w, color=C_BLU, **bar)
    ax.bar(xp + w / 2, post_int, w, bottom=post_load, color=C_RED, label="Internal (post)", **bar)
    bcd4_load = 1.089
    bcd4_int = 15.960 - 1.089 - 0.003
    ax.bar(x[-1], bcd4_load, w, color=C_BLU, **bar)
    ax.bar(x[-1], bcd4_int, w, bottom=bcd4_load, color=C_GRN, label="Internal (4-Row)", **bar)
    ax.set_xticks(x)
    ax.set_xticklabels([g[0] for g in groups] + ["BCD\n4-Row"])
    ax.tick_params(axis="x", length=0)
    ax.set_ylabel("Average power at 100 MHz ($\\mu$W)")
    ax.set_ylim(0, 18)
    ax.set_xlim(-0.55, len(x) - 0.45)
    ax.legend(frameon=False, loc="upper left")
    style_ax(ax, "(b)")

    out = DATA / "nature_summary.pdf"
    fig.savefig(out, bbox_inches="tight", pad_inches=0.02)
    plt.close(fig)
    print(f"Saved {out}")


if __name__ == "__main__":
    make_waveforms()
    make_summary()
