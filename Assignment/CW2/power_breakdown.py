"""Run in CW2. Optional data/leakage.csv: case,view,leak_uW (state-weighted)."""
import csv
from pathlib import Path
import matplotlib.pyplot as plt

data = Path("data")
groups = {}
with (data / "native.csv").open(encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        groups.setdefault((row["case"], row["view"]), []).append(row)
leak = {}
source = data / "leakage.csv"
if source.exists():
    with source.open() as f:
        for r in csv.DictReader(f):
            leak[r["case"], r["view"]] = float(r["leak_uW"])
    if leak.keys() != groups.keys():
        raise ValueError("Supply matched leakage for every case and view")
cases = ["INV", "BUF", "NAND-A", "NAND-B", "Toggle", "JK", "BCD"]
plt.rcParams['font.size'] = 14
fig, ax = plt.subplots(figsize=(8, 4), layout="constrained")
with (data / "power_breakdown.csv").open("w", newline="") as f:
    out = csv.writer(f, lineterminator="\n")
    out.writerow("case view avg_uW load_uW residual_uW leak_uW internal_est_uW".split())
    for i, case in enumerate(cases):
        for j, view in enumerate(("pre", "post")):
            rows = groups[case, view]
            avg, = {float(r["avg_uW"]) for r in rows}
            ns, = {int(r["stop_ns"])-int(r["start_ns"]) for r in rows}
            load = sum(int(r["rises"]) for r in rows)*10*1.1**2/ns
            static = leak.get((case, view), 0)
            internal = avg-load-static
            if not (internal >= 0 and static >= 0):
                raise ValueError((case, view, internal, static))
            out.writerow([case, view, avg, round(load, 6), round(avg-load, 6),
                          static if leak else "", round(internal, 6) if leak else ""])
            x = i + (j-.5)*.4
            bottom = 0
            parts = [(load, "External load", "#207794"),
                     (internal, "Internal estimate" if leak else "Internal + leakage", "#e9a346")]
            if leak:
                parts.append((static, "Leakage", "#734d89"))
            for value, label, color in parts:
                ax.bar(x, value, .36, bottom=bottom, color=color,
                       label=label if not (i or j) else None)
                bottom += value
ax.set_xticks(range(len(cases)), ["INV","BUF","A","B","JK tog.","JK seq.","BCD"])
ax.set_ylabel("Supply power (µW)")
ax.set_title("100 MHz: schematic (left), extracted (right); A/B: NAND inputs", fontsize=14)
ax.legend(loc="upper left")
fig.savefig(data / "power_breakdown.pdf")
