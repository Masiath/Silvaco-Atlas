"""Draw the PN diode graphs from the CSV files in ../data.
Run from any folder:  python make_figures.py"""
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'figures' / 'plots'; OUT.mkdir(parents=True, exist_ok=True)
load = lambda f: np.loadtxt(ROOT / 'data' / f, delimiter=',', skiprows=1).T

V, I = load('pn_forward_iv.csv')
Vr, Ir = load('pn_reverse_iv.csv')
Vm, n_id = load('pn_ideality_factor.csv')
y, net, pot, E, ne, ph, Ec, Ev = load('pn_equilibrium_profile.csv')

VT = 0.025852                                  # kT/q at 300 K, V
fit = (V >= 0.45) & (V <= 0.60)                # range where n is close to 1
slope, icpt = np.polyfit(V[fit], np.log(I[fit]), 1)
I0 = np.exp(icpt)

BLUE, ORG, GR, INK, INK2 = '#257de0', '#f47230', '#8a8a8a', '#191919', '#555555'
plt.rcParams.update({'font.size': 15, 'axes.edgecolor': '#bbbbbb', 'text.color': INK,
    'axes.labelcolor': INK2, 'xtick.color': INK2, 'ytick.color': INK2, 'axes.grid': True,
    'grid.color': '#e6e6e6', 'axes.spines.top': False, 'axes.spines.right': False,
    'legend.frameon': False})
M = dict(lw=2, ms=8, mec='white', mew=1)
XV, XY = 'Anode voltage (V)', 'Depth from anode, y (µm)'

def new_fig():
    return plt.subplots(figsize=(9, 6))

def save(fig, ax, name, title, xlabel, ylabel, legend=None, **kw):
    ax.set(title=title, xlabel=xlabel, ylabel=ylabel, **kw)
    if legend: ax.legend(**legend)
    fig.tight_layout(); fig.savefig(OUT / name, dpi=200); plt.close(fig)

def junction(ax):
    ax.axvline(0.5, color=GR, ls=':', lw=1.5)

f, a = new_fig()
a.semilogy(V, I, '-o', color=BLUE, label='Atlas', **M)
a.semilogy(V, I0 * np.expm1(V / VT), '--', color=GR, lw=2, label=f'n = 1 line, I0 = {I0:.2g} A')
save(f, a, '1_forward_IV_log.png', 'PN diode forward I-V', XV, 'Current (A)', legend={})

f, a = new_fig(); a.plot(V, I * 1e6, '-o', color=BLUE, **M)
save(f, a, '2_forward_IV_linear.png', 'PN diode forward I-V (linear)', XV, 'Current (µA)')

f, a = new_fig(); a.plot(Vm, n_id, '-o', color=ORG, **M); a.axhline(1, color=GR, ls='--', lw=1.5)
save(f, a, '3_ideality_factor.png', 'Ideality factor from neighbouring points', XV, 'Ideality factor n', ylim=(0.8, 3))

f, a = new_fig(); a.plot(-Vr, -Ir * 1e15, '-o', color=BLUE, **M)
save(f, a, '4_reverse_IV.png', 'PN diode reverse current', 'Reverse voltage (V)', 'Reverse current (fA)')

f, a = new_fig()
a.plot(y, Ec, color=BLUE, lw=2.5, label='Ec'); a.plot(y, Ev, color=ORG, lw=2.5, label='Ev')
a.axhline(0, color=GR, ls='--', lw=1.5, label='EF'); junction(a)
save(f, a, '5_band_diagram_0V.png', 'Energy bands at 0 V', XY, 'Energy (eV)', legend={'loc': 'upper right'})

f, a = new_fig(); a.plot(y, E / 1e3, color=BLUE, lw=2.5); junction(a)
save(f, a, '6_electric_field_0V.png', 'Electric field at 0 V', XY, 'Electric field (kV/cm)', xlim=(0.3, 1.0))

f, a = new_fig()
a.semilogy(y, ph, color=ORG, lw=2.5, label='Holes'); a.semilogy(y, ne, color=BLUE, lw=2.5, label='Electrons')
junction(a)
save(f, a, '7_carriers_0V.png', 'Carrier concentrations at 0 V', XY, 'Concentration (cm⁻³)', legend={'loc': 'center right'})

print(f'n fit 0.45 to 0.60 V: {1 / (slope * VT):.3f}, I0 = {I0:.3g} A')
