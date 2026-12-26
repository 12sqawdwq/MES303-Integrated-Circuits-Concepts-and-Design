"""Generate Nature-style multi-panel composite figures for the CW2 report.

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

# Nature-style typography and colorblind-safe Okabe-Ito palette
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans", "Arial", "Helvetica"],
    "font.size": 8.5,
    "axes.titlesize": 9.0,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.4,
    "axes.linewidth": 0.8,
    "lines.linewidth": 1.35,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

C_BLK = "#222222"
C_BLU = "#0072B2"   # Schematic / External load
C_VER = "#D55E00"   # Post-layout 1-row / Internal
C_GRN = "#009E73"   # Post-layout 4-row Bit-Slice
C_SKY = "#56B4E9"   # Theory
C_GRY = "#888888"


def load_csv_cols(path):
    with open(path, "r", encoding="utf-8") as f:
        r = csv.DictReader(f)
        cols = {k: [] for k in r.fieldnames}
        for row in r:
            for k in cols:
                cols[k].append(float(row[k]))
    return {k: np.array(v) for k, v in cols.items()}


def style_ax(ax, panel_label, title):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.grid(True, linestyle=":", linewidth=0.5, alpha=0.5, color="#AAAAAA")
    ax.set_axisbelow(True)
    ax.text(-0.14, 1.07, panel_label, transform=ax.transAxes,
            fontsize=11, fontweight="bold", va="top", ha="left")
    ax.set_title(title, loc="left", pad=6, fontweight="bold")


def find_rising_edge(t, v, t_min, thresh=0.55):
    m = t >= t_min
    idx = np.where(m[:-1] & (v[:-1] < thresh) & (v[1:] >= thresh))[0]
    i = idx[0]
    return t[i] + (thresh - v[i]) / (v[i + 1] - v[i]) * (t[i + 1] - t[i])


def make_waveforms():
    fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.1), dpi=300)
    fig.subplots_adjust(left=0.09, right=0.98, top=0.93, bottom=0.10, wspace=0.28, hspace=0.38)

    # --- Panel a: Task 1 Buffer Rising Edge ---
    ax = axes[0, 0]
    b_pre = load_csv_cols(DATA / "task1/tran_buf_pre.csv")
    b_post = load_csv_cols(DATA / "task1/tran_buf_post.csv")
    t0 = find_rising_edge(b_pre["time_s"], b_pre["va_V"], 9.0e-9)
    tp_pre = (b_pre["time_s"] - t0) * 1e12
    tp_post = (b_post["time_s"] - t0) * 1e12
    m1 = (tp_pre >= -20) & (tp_pre <= 115)
    m2 = (tp_post >= -20) & (tp_post <= 115)
    ax.plot(tp_pre[m1], b_pre["va_V"][m1], "--", color=C_BLK, lw=1.1, label="Input A")
    ax.plot(tp_pre[m1], b_pre["vy_V"][m1], color=C_BLU, label="Schematic (38.1 ps)")
    ax.plot(tp_post[m2], b_post["vy_V"][m2], color=C_VER, label="Post-layout (49.4 ps)")
    ax.axhline(0.55, color=C_GRY, lw=0.6, ls="-.")
    ax.annotate("+11.3 ps", xy=(49.4, 0.55), xytext=(62, 0.34),
                fontsize=7.3, color=C_VER, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_VER, lw=0.8))
    ax.set_xlim(-20, 115)
    ax.set_ylim(-0.08, 1.20)
    ax.set_xlabel("Time from 50% input crossing (ps)")
    ax.set_ylabel("Voltage (V)")
    ax.legend(frameon=False, loc="lower right")
    style_ax(ax, "a", "Task 1: Buffer rising transition")

    # --- Panel b: Task 2 JKFF Clock-to-Q Rising Edge ---
    ax = axes[0, 1]
    j_pre = load_csv_cols(DATA / "task2/tran_jkff_ptd5.csv")
    j_post = load_csv_cols(DATA / "task2/tran_jkff_post.csv")
    # First rising Q edge in the 10-edge sequence (near 15 ns)
    tq0 = find_rising_edge(j_pre["time_s"], j_pre["vq_V"], 5.0e-9)
    tclk = find_rising_edge(j_pre["time_s"], j_pre["vclk_V"], tq0 - 2e-9)
    tj_pre = (j_pre["time_s"] - tclk) * 1e12
    tj_post = (j_post["time_s"] - tclk) * 1e12
    m1 = (tj_pre >= -30) & (tj_pre <= 360)
    m2 = (tj_post >= -30) & (tj_post <= 360)
    ax.plot(tj_pre[m1], j_pre["vclk_V"][m1], "--", color=C_BLK, lw=1.1, label="CLK")
    ax.plot(tj_pre[m1], j_pre["vq_V"][m1], color=C_BLU, label="Schematic (138 ps)")
    ax.plot(tj_post[m2], j_post["vq_V"][m2], color=C_VER, label="Post-layout (241 ps)")
    ax.axhline(0.55, color=C_GRY, lw=0.6, ls="-.")
    ax.annotate("+103 ps (+75%)", xy=(241, 0.55), xytext=(155, 0.74),
                fontsize=7.3, color=C_VER, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_VER, lw=0.8))
    ax.set_xlim(-30, 360)
    ax.set_ylim(-0.08, 1.20)
    ax.set_xlabel("Time from 50% CLK rising edge (ps)")
    ax.set_ylabel("Voltage (V)")
    ax.legend(frameon=False, loc="lower right")
    style_ax(ax, "b", "Task 2: JKFF clock-to-Q (rising)")

    # --- Panel c: Task 3 BCD Q0 Rising Edge (Sch vs 1-Row vs 4-Row) ---
    ax = axes[1, 0]
    c_pre = load_csv_cols(DATA / "task3/tran_bcd_pre.csv")
    c_1r = load_csv_cols(DATA / "task3/tran_bcd_post.csv")
    c_4r = load_csv_cols(DATA / "task3/tran_bcd_4row_post.csv")
    # Pick a clean rising Q0 edge after 20 ns
    tq_c = find_rising_edge(c_pre["time_s"], c_pre["vq0_V"], 20.0e-9)
    tc0 = find_rising_edge(c_pre["time_s"], c_pre["vclk_V"], tq_c - 2e-9)
    tc_pre = (c_pre["time_s"] - tc0) * 1e12
    tc_1r = (c_1r["time_s"] - tc0) * 1e12
    tc_4r = (c_4r["time_s"] - tc0) * 1e12
    m_pre = (tc_pre >= -40) & (tc_pre <= 500)
    m_1r = (tc_1r >= -40) & (tc_1r <= 500)
    m_4r = (tc_4r >= -40) & (tc_4r <= 500)
    ax.plot(tc_4r[m_4r], c_4r["vclk_V"][m_4r], "--", color=C_BLK, lw=1.1, label="CLK")
    ax.plot(tc_pre[m_pre], c_pre["vq0_V"][m_pre], color=C_BLU, label="Schematic (149 ps)")
    ax.plot(tc_1r[m_1r], c_1r["vq0_V"][m_1r], color=C_VER, label="1-Row post (299 ps)")
    ax.plot(tc_4r[m_4r], c_4r["vq0_V"][m_4r], color=C_GRN, lw=1.5, label="4-Row post (276 ps)")
    ax.axhline(0.55, color=C_GRY, lw=0.6, ls="-.")
    ax.annotate("−23 ps", xy=(276, 0.55), xytext=(190, 0.78),
                fontsize=7.3, color=C_GRN, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_GRN, lw=0.8))
    ax.set_xlim(-40, 500)
    ax.set_ylim(-0.08, 1.25)
    ax.set_xlabel("Time from 50% CLK rising edge (ps)")
    ax.set_ylabel("Voltage (V)")
    ax.legend(frameon=False, loc="lower right")
    style_ax(ax, "c", "Task 3: BCD Q0 transition (1-Row vs. 4-Row)")

    # --- Panel d: Task 3 Q0 Clock-Edge Crosstalk Zoom (Low Q0 at CLK rise) ---
    ax = axes[1, 1]
    # Zoom into the first 120 ps after tc0 where Q0 is still low before toggling
    mz_1r = (tc_1r >= -30) & (tc_1r <= 140)
    mz_4r = (tc_4r >= -30) & (tc_4r <= 140)
    ax.plot(tc_1r[mz_1r], c_1r["vq0_V"][mz_1r] * 1e3, color=C_VER, lw=1.4,
            label="1-Row baseline (3.87 fF, 147 mV)")
    ax.plot(tc_4r[mz_4r], c_4r["vq0_V"][mz_4r] * 1e3, color=C_GRN, lw=1.5,
            label="4-Row bit-slice (0.00 fF, 1.3 mV)")
    ax.axvline(0, color=C_BLK, lw=0.7, ls="--", alpha=0.6)
    ax.text(-26, 92, "CLK\n50%", fontsize=6.9, color=C_BLK, alpha=0.75)
    pk_idx = np.argmax(c_1r["vq0_V"][mz_1r])
    pk_t = tc_1r[mz_1r][pk_idx]
    pk_v = c_1r["vq0_V"][mz_1r][pk_idx] * 1e3
    ax.annotate("−99% spike\n(147 → 1.3 mV native)", xy=(pk_t, pk_v), xytext=(48, 72),
                fontsize=7.2, color=C_GRN, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_VER, lw=0.8))
    ax.set_xlim(-30, 140)
    ax.set_ylim(-15, 175)
    ax.set_xlabel("Time from 50% CLK rising edge (ps)")
    ax.set_ylabel("Q0 voltage (mV)")
    ax.legend(frameon=False, loc="upper right")
    style_ax(ax, "d", "Task 3: Q0 clock-coupling spike suppression")

    out = DATA / "nature_waveforms.pdf"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


def make_summary():
    fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.25), dpi=300)
    fig.subplots_adjust(left=0.08, right=0.98, top=0.86, bottom=0.18, wspace=0.25)

    # --- Panel a: Delay & Minimum Period Across Hierarchy ---
    ax = axes[0]
    labels = ["INV\ntpd", "NAND2\nworst tpd", "BUF\ntpd", "JKFF\ntcq (rise)", "BCD\nTmin"]
    theory = [46.0, 47.6, 24.7, 92.3, 131.3]
    schem = [51.9, 55.2, 38.8, 138.0, 206.0]
    post1 = [55.1, 59.2, 48.7, 241.0, 445.0]
    x = np.arange(len(labels))
    w = 0.22

    ax.bar(x - w, theory, w, color=C_SKY, label="Theory")
    ax.bar(x, schem, w, color=C_BLU, label="Schematic")
    ax.bar(x + w, post1, w, color=C_VER, label="Post-layout (1-row)")
    # Add 4-Row Bit-Slice bar right next to BCD 1-row
    ax.bar(x[-1] + 2 * w, 404.0, w, color=C_GRN, label="4-Row bit-slice")
    ax.annotate("404 ps\n(−9.2%)", xy=(x[-1] + 2 * w, 404), xytext=(x[-1] - 1.35, 455),
                fontsize=7.0, color=C_GRN, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=C_GRN, lw=0.8))

    ax.set_xticks(x)
    ax.set_xticklabels(labels)
    ax.set_ylabel("Delay or minimum period (ps)")
    ax.set_ylim(0, 535)
    ax.legend(frameon=False, loc="upper left", ncol=1)
    style_ax(ax, "a", "Timing across hierarchy (10 fF load)")

    # --- Panel b: Power Breakdown at 100 MHz (External Load vs Internal + Leakage note) ---
    ax = axes[1]
    # Read power_breakdown.csv
    pb = {}
    with open(DATA / "power_breakdown.csv", "r", encoding="utf-8") as f:
        for row in csv.DictReader(f):
            pb[(row["case"], row["view"])] = (float(row["load_uW"]), float(row["internal_est_uW"]), float(row["avg_uW"]))

    groups = [
        ("INV", ("INV", "pre"), ("INV", "post")),
        ("NAND2", ("NAND-B", "pre"), ("NAND-B", "post")),
        ("BUF", ("BUF", "pre"), ("BUF", "post")),
        ("JKFF*", ("Toggle", "pre"), ("Toggle", "post")),
        ("BCD\n1-Row", ("BCD", "pre"), ("BCD", "post")),
    ]
    x = np.arange(len(groups) + 1)
    w = 0.34

    pre_load = [pb[g[1]][0] for g in groups]
    pre_int = [pb[g[1]][1] for g in groups]
    post_load = [pb[g[2]][0] for g in groups]
    post_int = [pb[g[2]][1] for g in groups]

    # Plot pre (left bar) and post (right bar) for groups 0..4
    xp = x[:-1]
    ax.bar(xp - w / 2, pre_load, w, color=C_BLU, alpha=0.85, label=r"External load ($P_{\mathrm{load}}$)")
    ax.bar(xp - w / 2, pre_int, w, bottom=pre_load, color=C_SKY, alpha=0.95, label="Internal, schematic")
    ax.bar(xp + w / 2, post_load, w, color=C_BLU, alpha=0.85)
    ax.bar(xp + w / 2, post_int, w, bottom=post_load, color=C_VER, alpha=0.90, label="Internal, post-layout")

    # Add 4-Row BCD post bar at x[-1]
    bcd4_load = 1.089
    bcd4_int = 15.960 - 1.089 - 0.003
    ax.bar(x[-1], bcd4_load, w, color=C_BLU, alpha=0.85)
    ax.bar(x[-1], bcd4_int, w, bottom=bcd4_load, color=C_GRN, alpha=0.92, label="Internal, 4-Row post")
    ax.text(x[-1], 16.3, "15.96", ha="center", va="bottom", fontsize=7.0, color=C_GRN, fontweight="bold")
    ax.text(xp[-1] + w / 2, 16.6, "16.35", ha="center", va="bottom", fontsize=7.0, color=C_VER, fontweight="bold")

    ax.set_xticks(x)
    ax.set_xticklabels([g[0] for g in groups] + ["BCD\n4-Row"])
    ax.set_ylabel("Average supply power at 100 MHz (µW)")
    ax.set_ylim(0, 19.2)
    ax.legend(frameon=False, loc="upper left", fontsize=7.0)
    ax.text(0.02, 0.56, "Static leakage < 3.3 nW\n(<0.05% of total; DC op)",
            transform=ax.transAxes, fontsize=6.8, color="#444444",
            bbox=dict(boxstyle="round,pad=0.25", fc="#F7F7F7", ec="#CCCCCC", lw=0.6))
    style_ax(ax, "b", "Power decomposition (Sch. vs. Post)")

    out = DATA / "nature_summary.pdf"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


if __name__ == "__main__":
    make_waveforms()
    make_summary()
