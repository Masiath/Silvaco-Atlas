# Silicon Schottky Diode in Silvaco Atlas

Author: Masiath Ibna Jamil

This project simulates the forward I-V curve of an n-type silicon Schottky diode in Silvaco Atlas. It also compares the anode contact with and without `surf.rec`.

**Full report:** [report/Schottky_Diode_Report.pdf](report/Schottky_Diode_Report.pdf)

Software: Atlas 5.26.1.R, TonyPlot 3.10.18.R.

## Device

| Item | Value |
|---|---|
| Size | 2 µm wide, 2 µm deep (1 µm default third dimension) |
| Drift region | n type, 5×10¹⁶ cm⁻³ |
| Bottom layer | extra 1×10²⁰ cm⁻³ donors, y = 1.7 to 2.0 µm |
| Anode | work function 4.97 eV (intended barrier 0.80 eV) |
| Sweep | 0.05 to 1.0 V forward, 0.05 V steps |

## Main results

| Quantity | Without `surf.rec` | With `surf.rec` |
|---|---|---|
| Current at 0.30 V | 3.82 nA | 0.683 nA |
| Current at 1.00 V | 318 µA | 291 µA |
| Ideality factor (fit, 0.15 to 0.35 V) | 1.001 | 1.000 |
| Apparent barrier (assumes A* = 110 A cm⁻² K⁻²) | 0.759 eV | 0.804 eV |

* The first run looked like a normal diode and had n close to 1, but its low-voltage current was about 5.6 times higher.
* Series resistance strongly affects the current at high voltage. The estimate for the corrected run is about 1.28 kΩ.
* These are simulation results. They have not been compared with a measured device.

![Forward I-V on a log scale](figures/plots/3_forward_IV_log.png)

The dashed line is ideal theory, not Atlas output.

![Net doping in TonyPlot](figures/atlas/net_doping.png)

The doping step in the deck is at 1.7 µm. It looks gradual here because the mesh has no point at 1.7 µm.

## Folders

| Folder | Contents |
|---|---|
| `atlas/` | Corrected deck and the first-run deck |
| `data/` | CSV files taken from the Atlas log and structure outputs |
| `figures/atlas/` | Cropped TonyPlot screenshots |
| `figures/plots/` | Graphs made with Python from the CSV files |
| `scripts/` | Plotting script and requirements |
| `report/` | LaTeX source and PDF |

## How to run

**Atlas:** put both decks in one folder. In DeckBuild, run `schottky_without_surfrec.in` first, then `schottky_diode.in`. The overlay plot in the second deck needs the log from the first.

**Graphs:**

```bash
pip install -r scripts/requirements.txt
python scripts/make_figures.py
```

**Report:**

```bash
cd report
pdflatex Schottky_Diode_Report.tex
pdflatex Schottky_Diode_Report.tex
```

## Limitations

Only forward bias was simulated. There is no study of barrier lowering, tunnelling, temperature or mesh convergence. Lifetimes, surface recombination velocity and the Richardson constant were left at Atlas defaults.

## Files not included

Raw Atlas `.log` and `.str` files are not included. The numbers needed for the graphs are in `data/`.
