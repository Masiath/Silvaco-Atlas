# Silicon PN Junction Diode in Silvaco Atlas

Author: Masiath Ibna Jamil

This project simulates a silicon PN junction diode in Silvaco Atlas. It covers the forward I-V curve from 0 to 1 V, the reverse current from 0 to -5 V, and the bands, field and carriers at 0 V. Each main result is checked against a hand calculation.

Software: Atlas 5.26.1.R.

## Device

| Item | Value |
|---|---|
| Size | 1 µm wide, 2 µm deep (1 µm default third dimension) |
| p side (anode) | 1×10¹⁷ cm⁻³ acceptors, y = 0 to 0.5 µm |
| n side (cathode) | 1×10¹⁶ cm⁻³ donors, y = 0.5 to 2.0 µm |
| Models | conmob, fldmob, consrh, auger, bgn |
| Lifetimes | τn0 = τp0 = 100 ns |
| Sweeps | 0.05 to 1.0 V in 0.05 V steps, and -0.1 to -5.0 V in 0.1 V steps |

Atlas gives current per micron of width in the third dimension. All currents below use the default 1 µm, so the junction area is 1 µm × 1 µm.

## Main results

| Quantity | Atlas | Hand calculation |
|---|---|---|
| Built-in potential | 0.751 V | 0.755 V |
| Peak field at 0 V | 44.0 kV/cm | 45.9 kV/cm |
| Depletion width at 0 V | not extracted | 0.33 µm (0.30 µm on the n side) |
| Ideality factor, 0.45 to 0.60 V | 1.01 | 1 for ideal diffusion current |
| Saturation current I0 (fit) | 5.9×10⁻¹⁸ A | about 4.4×10⁻¹⁸ A (short diode estimate) |
| Current at 0.7 V | 1.75 µA | |
| Reverse current at -1 V | 3.1 fA | about 7 fA (generation estimate) |
| Reverse current at -5 V | 9.3 fA | |

* The hand calculations use ni = 1.45×10¹⁰ cm⁻³ and ignore bandgap narrowing. The I0 estimate also assumes mobilities of about 800 cm²/V·s for electrons on the p side and 400 cm²/V·s for holes on the n side. Treat it as a check of the order of magnitude, not an exact match. The generation estimate uses the depletion width at -1 V and a lifetime of about 83 ns, which is what consrh gives at 1×10¹⁶ cm⁻³.
* Below about 0.3 V the ideality factor rises to 1.3 to 1.6. Recombination in the depletion region adds current there.
* Above about 0.65 V the ideality factor climbs again. By about 0.70 V the injected hole density on the n side reaches the donor level, so the diode enters high injection. The resistance of the neutral regions also limits the current at the top of the sweep.
* The reverse current grows with reverse voltage instead of saturating. This fits generation current in a widening depletion region. The small steps in the curve are probably from the coarse mesh on the n side.
* Impact ionization was not turned on, so this run says nothing about breakdown.
* These are simulation results. They have not been compared with a measured device.

![Forward I-V on a log scale](figures/plots/1_forward_IV_log.png)

The dashed line is an n = 1 diode with the fitted I0. It is not Atlas output.

![Ideality factor](figures/plots/3_ideality_factor.png)

![Energy bands at 0 V](figures/plots/5_band_diagram_0V.png)

The other graphs are in `figures/plots/`.

## Tonyplot screenshots

These are screenshots taken straight from Tonyplot, before any Python processing. Atlas gives the cathode current, which has the opposite sign to the anode current in the CSV files and in the Python graphs. That is why the forward current is negative in the first screenshot.

![Forward I-V from pn_forward.log](figures/atlas-screenshots/1_forward_IV_tonyplot.png)

![Reverse I-V from pn_reverse.log](figures/atlas-screenshots/2_reverse_IV_tonyplot.png)

![Absolute net doping](figures/atlas-screenshots/3_abs_net_doping_tonyplot.png)

![Net doping, p type on top and n type below](figures/atlas-screenshots/4_net_doping_tonyplot.png)

![Mesh](figures/atlas-screenshots/5_mesh_tonyplot.png)

## Folders

| Folder | Contents |
|---|---|
| `atlas/` | The Atlas deck |
| `data/` | CSV files taken from the Atlas log and structure outputs |
| `figures/plots/` | Graphs made with Python from the CSV files |
| `figures/atlas-screenshots/` | Tonyplot screenshots of the I-V curves, doping and mesh |
| `scripts/` | Plotting script and requirements |

## How to run

**Atlas:** open `atlas/pn_diode.in` in DeckBuild and run it. It writes `pn_equilibrium.str`, `pn_forward.log`, `pn_forward.str` and `pn_reverse.log`.

**Graphs:**

```bash
pip install -r scripts/requirements.txt
python scripts/make_figures.py
```

## Limitations

The mesh is coarse. It has only three points across the device and a spacing of up to 0.2 µm deep in the n side, and there was no mesh convergence study. Temperature was fixed at 300 K. Lifetimes and mobility models were left at the values in the deck.

## Files not included

Raw Atlas `.log` and `.str` files are not included. The numbers needed for the graphs are in `data/`.
