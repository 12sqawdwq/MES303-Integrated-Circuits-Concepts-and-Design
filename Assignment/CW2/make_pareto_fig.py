"""Generate a restrained journal-style Energy-Delay Pareto frontier figure (data/nature_pareto.pdf).

Uses only verified task1_theory.py analytical sweep and measured GPDK045 points
(no private GF 45SPCLO data, so safe for both GPDK045 and Full report builds).
"""

from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from task1_theory import C_IN_SCHEMATIC as C_IN, C_LOAD, CDD_N, CDD_P, LN2, R_N, R_P, VDD, WN, WP

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "data"

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["Times New Roman", "DejaVu Serif", "Times"],
    "mathtext.fontset": "stix",
    "font.size": 8.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.8,
    "ytick.labelsize": 7.8,
    "legend.fontsize": 7.2,
    "axes.linewidth": 0.6,
    "lines.linewidth": 1.0,
    "xtick.direction": "out",
    "ytick.direction": "out",
    "xtick.major.width": 0.6,
    "ytick.major.width": 0.6,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})

C_BLU = "#2B5B84"   # Pareto / Schematic
C_RED = "#A63A2B"   # Post-layout 1-row
C_GRN = "#2E6F52"   # 4-row bit-slice / EDP knee
C_GRY = "#888888"   # Dominated / contours


def buf_ed(k):
    """Analytical two-stage buffer delay (ps) and switching energy (fJ) for taper k."""
    c_par = CDD_N * WN + CDD_P * WP
    tau = LN2 * 0.5 * (R_N + R_P) * C_IN
    p_inv = c_par / C_IN
    f_tot = C_LOAD / C_IN
    d_ps = (k + p_inv + f_tot / k + p_inv) * tau
    c_sw = (c_par + k * C_IN) + (k * c_par + C_LOAD)
    e_fj = c_sw * (VDD ** 2)
    return d_ps, e_fj


def style_ax(ax, tag):
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.text(-0.14, 1.07, tag, transform=ax.transAxes,
            fontsize=9.5, fontweight="bold", va="top", ha="left")


def main():
    fig, axes = plt.subplots(1, 2, figsize=(7.0, 3.05), dpi=300)
    fig.subplots_adjust(left=0.09, right=0.98, top=0.88, bottom=0.18, wspace=0.28)

    # --- Panel (a): Two-stage buffer E-D Pareto frontier ---
    ax = axes[0]
    k_opt = np.sqrt(C_LOAD / C_IN)  # ~4.128
    k_pareto = np.linspace(1.65, k_opt, 120)
    k_dom = np.linspace(k_opt, 6.2, 80)

    d_p, e_p = buf_ed(k_pareto)
    d_d, e_d = buf_ed(k_dom)

    # Subtle constant-EDP contours
    d_grid = np.linspace(22, 54, 200)
    for edp in [400, 550, 750, 1000]:
        ax.plot(d_grid, edp / d_grid, color="#DDDDDD", lw=0.6, ls=":", zorder=1)

    ax.plot(d_p, e_p, color=C_BLU, lw=1.2, label="Pareto frontier (theory)", zorder=3)
    ax.plot(d_d, e_d, color=C_GRY, lw=1.0, ls="--", label="Dominated taper", zorder=2)

    d2, e2 = buf_ed(2.0)
    d3, e3 = buf_ed(3.0)
    d4, e4 = buf_ed(4.0)
    ax.scatter([d2], [e2], color=C_BLU, marker="o", s=24, zorder=4, label="1\u00d7\u20132\u00d7 (theory)")
    ax.scatter([d3], [e3], color=C_GRN, marker="s", s=26, zorder=4, label="1\u00d7\u20133\u00d7 (EDP knee)")
    ax.scatter([d4], [e4], color=C_BLU, marker="^", s=28, zorder=4, label="1\u00d7\u20134\u00d7 (min delay)")
    # Measured 1x-4x schematic & post-layout points (E = P / 100 MHz -> 17.7, 20.2 fJ)
    ax.scatter([38.8], [17.7], color=C_RED, facecolors="none", edgecolors=C_RED,
               marker="^", s=34, linewidths=1.0, zorder=5, label="1\u00d7\u20134\u00d7 (schematic)")
    ax.scatter([48.7], [20.2], color=C_RED, marker="^", s=32, zorder=5, label="1\u00d7\u20134\u00d7 (post-layout)")

    ax.set_xlim(22, 53)
    ax.set_ylim(13.0, 22.5)
    ax.set_xlabel(r"Mean propagation delay $t_{\mathrm{pd}}$ (ps)")
    ax.set_ylabel("Energy per cycle (fJ)")
    ax.legend(frameon=False, loc="lower right", ncol=1, handlelength=1.6, borderpad=0.2, fontsize=6.9)
    style_ax(ax, "(a)")

    # --- Panel (b): BCD counter E-D design space ---
    ax = axes[1]
    t_grid = np.linspace(150, 490, 200)
    for edp in [20000, 40000, 65000, 85000]:
        ax.plot(t_grid, edp / t_grid, color="#DDDDDD", lw=0.6, ls=":", zorder=1)

    ax.scatter([206], [84.1], color=C_BLU, marker="o", s=36, zorder=4, label="Schematic")
    ax.scatter([445], [163.6], color=C_RED, marker="s", s=36, zorder=4, label="Single-row post-layout")
    ax.scatter([404], [159.6], color=C_GRN, marker="D", s=36, zorder=4, label="Four-row bit-slice post-layout")

    ax.set_xlim(170, 480)
    ax.set_ylim(65, 190)
    ax.set_xlabel(r"Minimum clock period $T_{\min}$ (ps)")
    ax.set_ylabel("Energy per count at 100 MHz (fJ)")
    ax.legend(frameon=False, loc="lower right", handlelength=1.4, borderpad=0.2)
    style_ax(ax, "(b)")

    out = DATA / "nature_pareto.pdf"
    fig.savefig(out, bbox_inches="tight")
    plt.close(fig)
    print(f"Saved {out}")


if __name__ == "__main__":
    main()
