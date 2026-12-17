# Assignment 2: GPDK045 design work

Run the following commands from `Assignment/CW2`. The [brief](../Assignment_2.pdf) requires Cadence results. Python checks the arithmetic and logic locally; it cannot validate the physical design.

Use the [cell and measurement conventions](conventions.md) for every task. Keep each issue in one tested commit and push it separately.

Set up the [GPDK045 environment](gpdk045.md) before sizing devices. It records the verified tools, kit limits and a reference inverter.

## Calculations and plots

Use [uv](https://docs.astral.sh/uv/) to run Python with the NumPy and Matplotlib dependencies declared in [compare.py](compare.py). Use Python truth tables for functional checks of the JK and BCD logic. Verify pulse widths and timing in Spectre.

```sh
uv run --with numpy --with matplotlib python -c 'from compare import delay_ps, switching_uw; print(delay_ps(10, 10), switching_uw(0.5, 10, 1, 100))'
```

Run `python3 task1_theory.py` for the Task 1 sizing, delay, power and buffer taper calculations, `python3 task2_theory.py` for the NAND2, pulse detector and JK flip-flop timing, and `python3 task3_bcd.py` to check the BCD counter equations, unused states and critical path. They use only the standard library and the device data in [gpdk045.md](gpdk045.md).

This illustrative RC step reaches 50% in 69.31 ps (10 kΩ, 10 fF). Charging 10 fF at 1 V with 0.5 rising transitions per cycle at 100 MHz uses 0.5 µW. These are unit checks, not GPDK045 measurements.

For each metric, export a CSV with the exact header `Case,Theory,Schematic,Post-layout`. Use one row per matched test case, with a label and three numeric values in the same unit. For example, `Example,10,11,13` is a synthetic plotting check. Never use zero for missing measurements.

```sh
uv run compare.py delay.csv 'Propagation delay (ps)'
```

Include the resulting `delay.comparison.pdf` with `\includegraphics[width=\linewidth]{delay.comparison.pdf}`. Keep the source CSV and record the test conditions with it.

## Report

Install pdfLaTeX with `geometry`, `amsmath`, `booktabs`, `graphicx` and `hyperref` (Debian: `texlive-latex-base texlive-latex-recommended`). Before submission, set `\studentname` and `\studentid` at the top of [report.tex](report.tex). The optional GF 45SPCLO comparison lives in the private submodule `gf45spclo` (foundry data, never copy it into this public repository). Run `git submodule update --init` with access to it and the report includes that section; otherwise it builds without it. The main text ends at the references; the appendix holds the remaining Virtuoso figures, the PMOS width sweep and a list of the calculation scripts.

```sh
pdflatex -halt-on-error report.tex
pdflatex -halt-on-error report.tex
```

The template uses A4, 12 pt body text and 2 cm margins. The build fails above 30 main pages, including pending figures. Add supplementary material after `\appendix`. Check annotations and embedded figures separately for legibility, units and the 11 pt minimum.
