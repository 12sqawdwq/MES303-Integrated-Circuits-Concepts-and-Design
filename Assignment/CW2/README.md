# From a CMOS inverter to a synchronous BCD counter

[Course home](../../README.md) · [Standalone CW2 Showcase Repo](https://github.com/12sqawdwq/MES303TC-CW2-GPDK045-BCD-Counter) · [Assignment brief](../Assignment_2.pdf) · [Marking criteria](../Assignment_2_Marking_Criteria.pdf) · [Report source](report.tex) · [Build the report](#report)

The counter still counts correctly after layout, but its minimum passing period grows from **206 to 445 ps**. A single inverter slows by only 6%. The difference becomes visible when four flip-flops share long clock and feedback routes.

![Full GPDK045 counter layout with Metal3 routing above the cells](figures/task3/bcd_layout.png)

These are Cadence Virtuoso layouts and ViVA traces. The [GPDK045 v6.0 setup](gpdk045.md) and [measurement conventions](conventions.md) define the common bench: typical models, 1.1 V, 25 °C, 20 ps input edges and 10 fF per output. Power uses a 100 MHz clock. A separate period sweep finds the fastest passing point.

## 1. How much drive does the buffer buy?

The inverter uses a 240 nm NMOS and a 450 nm PMOS to balance the two delays. The buffer places a second inverter with four times the drive width beside the first. The vertical Metal2 pins connect to Metal3 while the cells share Metal1 supply rails.

| Compact inverter | Four-times output stage | Complete buffer |
|:---:|:---:|:---:|
| ![Compact inverter layout](figures/task1/inv_std_layout.png) | ![Two-finger INVX4 layout](figures/task1/invx4_layout.png) | ![Abutted buffer layout](figures/task1/buf_layout.png) |
| 0.80 µm wide | 1.00 µm wide | 1.80 µm wide |

At 10 fF, the extracted buffer cuts the output fall time from 105.6 to 34.7 ps. The mean propagation delay improves less, from 55.1 to 48.7 ps, because the first stage must charge the larger second stage. Power rises from 1.32 to 2.02 µW. The stand-alone inverter measurements use the original 5.12 µm² layout; the buffer uses the compact cell shown above.

| Rising input | Falling input |
|:---:|:---:|
| ![Rising buffer edge before and after extraction](figures/task1/buf_pre_post_a_rise.png) | ![Falling buffer edge before and after extraction](figures/task1/buf_pre_post_a_fall.png) |

Black is the input. The red extracted output crosses halfway later than the violet schematic output. [Inspect the width sweep](data/task1/inv_post_wp_sweep.csv) · [Buffer waveforms](data/task1/)

## 2. Why use five delay inverters?

The pulse transition detector (PTD) opens the JK latch briefly on each rising clock edge. Three inverters produce a pulse too short to set the latch reliably. Five give one update per edge. Seven also work, but hold the latch open longer.

| NAND2 | Five-stage PTD |
|:---:|:---:|
| ![Two-input NAND cell](figures/task2/nand2_layout.png) | ![Five inverters and pulse logic](figures/task2/ptd_layout.png) |

![Complete 16.4 µm JK flip-flop row](figures/task2/jkff_layout.png)

| Pulse widths with 3, 5 and 7 stages | Toggle test with J = K = 1 |
|:---:|:---:|
| ![Delay chain comparison in ViVA](figures/task2/ptd_pulse_3_5_7.png) | ![Q and its complement switch once per clock](figures/task2/jkff_toggle_jk11.png) |

Extraction widens the loaded pulse from 47 ps to 94–99 ps. The set hold time grows from 38.4 to 89.4 ps, so the data must stay stable longer after the clock edge. [JK timing data](data/task2/) · [DRC and LVS results](figures/task2/jkff_drc_lvs_pass.png)

## 3. How does the counter handle rollover?

All four flip-flops share the same rising clock edge. Three NAND2–inverter pairs compute the next-state inputs. The four flip-flops occupy 65.6 µm of the row, leaving 6.0 µm for the three pairs. Open either half below at its original resolution to follow the wiring.

![Left half of the counter row](figures/task3/bcd_layout_left.png)

![Right half of the counter row](figures/task3/bcd_layout_right.png)

![Extracted counter at 100 MHz, with CLK above Q3 through Q0](figures/task3/bcd_post_two_decades.png)

Read the outputs from Q3 down to Q0. At count 9 the bits are `1001`; the next edge returns them to `0000`. The two high intervals on Q3 mark counts 8 and 9 in each decade. The six unused starting states also recover: [10 → 11 → 4](figures/task3/bcd_illegal_10.png), [12 → 13 → 4](figures/task3/bcd_illegal_12.png) and [14 → 15 → 0](figures/task3/bcd_illegal_14.png).

| Metric | Schematic | Extracted |
|---|---:|---:|
| Shortest passing period | 206 ps | 445 ps |
| Highest passing frequency | 4.85 GHz | 2.25 GHz |
| Q0 rising clock-to-Q | 149 ps | 299 ps |
| Average power at 100 MHz | 8.41 µW | 16.35 µW |
| Energy per count at 100 MHz | 84.1 fJ | 163.6 fJ |

| Physical checks | Timing at the same clock edge |
|:---:|:---:|
| ![PVS design-rule and layout-versus-schematic checks](figures/task3/bcd_drc_lvs_pass.png) | ![Schematic and extracted Q0 rising transitions](figures/task3/bcd_pre_post_clkq.png) |

PVS checked the layout rules (DRC) and matched connectivity against the schematic (LVS). Quantus extracted the parasitic network for Spectre. The clock reaches all four flip-flops within 0.26 ps, far less than the 150 ps increase in Q0 delay. The added load on internal and feedback paths matters more than clock skew here.

### 4-row bit-slice layout

A second top-level cell, `BCD_4ROW`, keeps the original row as the baseline. It reuses the same JKFF, NAND2 and inverter layouts, stacks the four flip-flops in mirrored rows and places each next-state pair beside the flip-flop it drives. The four clock pins line up under one Metal2 spine. The rails abut rather than overlap because each leaf's Metal2 pin column reaches y = 3.0 µm, so the block is 20.4 × 12.8 µm (1.59:1) instead of 71.6 × 3.2 µm. It is clean in DRC, matches the unchanged `BCD` schematic in LVS and extracts cleanly in Quantus.

On the same bench, the Q0 clock spike falls from 147 to 1.3 mV, because no Q0–CLK coupling is extracted. The minimum period falls from 445 to 404 ps, and power at 100 MHz falls from 16.35 to 15.96 µW. The area grows by 14%. The full comparison is in [bcd_4row_compare.csv](data/task3/bcd_4row_compare.csv), and the 5 ps trace with supply current is [tran_bcd_4row_post.csv](data/task3/tran_bcd_4row_post.csv).

![4-row bit-slice counter layout](figures/task3/bcd_4row_layout.png)

[Counter schematic](figures/task3/bcd_schematic.png) · [Raw traces](data/task3/) · [Theory versus simulation](data/summary_delay.csv)

## Calculations and plots

Run these commands from `Assignment/CW2`. Python checks the arithmetic and logic. Physical verification and transistor timing require Cadence. [uv](https://docs.astral.sh/uv/) installs the dependencies declared in [compare.py](compare.py).

```sh
uv run --with numpy --with matplotlib python -c 'from compare import delay_ps, switching_uw; print(delay_ps(10, 10), switching_uw(0.5, 10, 1, 100))'
```

Run `python3 task1_theory.py` for the Task 1 sizing, delay, power and buffer taper calculations, `python3 task2_theory.py` for the NAND2, pulse detector and JK flip-flop timing, and `python3 task3_bcd.py` to check the BCD counter equations, unused states and critical path. They use only the standard library and the device data in [gpdk045.md](gpdk045.md).

This illustrative RC step reaches 50% in 69.31 ps (10 kΩ, 10 fF). Charging 10 fF at 1 V with 0.5 rising transitions per cycle at 100 MHz uses 0.5 µW. These are unit checks, not GPDK045 measurements.

For each metric, export a CSV with the exact header `Case,Theory,Schematic,Post-layout`. Use one row per matched test case, with a label and three numeric values in the same unit. For example, `Example,10,11,13` is a synthetic plotting check. Never use zero for missing measurements.

```sh
uv run compare.py data/summary_delay.csv 'Delay or period (ps)'
```

The report uses the resulting [comparison plot](data/summary_delay.comparison.pdf). The last bar measures a full counter period, not a single gate delay.

## Report

Install pdfLaTeX with `geometry`, `amsmath`, `booktabs`, `graphicx` and `hyperref` (Debian: `texlive-latex-base texlive-latex-recommended`). Before submission, set `\studentname` and `\studentid` at the top of [report.tex](report.tex). The main text ends at the references. The appendices contain the remaining Virtuoso figures, the PMOS width sweep and a list of the calculation scripts.

Appendix A groups the original Virtuoso cell layouts and enlarges both halves of the GPDK045 counter. The public report builds without the optional GF 45SPCLO study. With access to the private submodule, run `git submodule update --init gf45spclo` from this directory to include the comparison as a separate final appendix. Keep the combined PDF and the submodule contents private. Build the public version in a checkout without the submodule, using a clean output directory so the private table of contents cannot carry over.

```sh
pdflatex -halt-on-error report.tex
pdflatex -halt-on-error report.tex
```

The template uses A4, 12 pt body text and 2 cm margins. The build fails above 30 main pages, including pending figures. Add supplementary material after `\appendix`. Check annotations and embedded figures separately for legibility, units and the 11 pt minimum.

### Native transient measurements

From the archived GPDK045 working directory with its original mesim reader, run
`python3 -B extract_native.py > native.csv` (or pipe the script to Python over SSH).
Only copy the summary to `data/native.csv`. The file contains per-pin means of
interpolated 10–90% edges and 50% delays. Power is for the whole DUT and repeats
across pins; never add it across rows. The original BUF fall is 34.744 ps;
the 1 ps export gives 34.762 ps. Use native values before rounding.

Run `python power_breakdown.py` in CW2 with Matplotlib. Optional
`data/leakage.csv` must contain case,view,leak_uW for every stimulus and view,
weighted by state occupancy. Blank leakage means unavailable, not zero.
