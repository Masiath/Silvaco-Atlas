"""Draw the report graphs from the CSV files in ../data.
Run from any folder:  python make_figures.py"""
from pathlib import Path
import numpy as np
import matplotlib; matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'figures' / 'plots'; OUT.mkdir(parents=True, exist_ok=True)
load = lambda f: np.loadtxt(ROOT / 'data' / f, delimiter=',', skiprows=1).T

V, old, new = load('schottky_forward_iv.csv')
Vm, n_old, n_new = load('schottky_ideality_factor.csv')
y, pot, Ec, Ev, E, Nd, ne = load('schottky_equilibrium_profile.csv')

VT = 0.025852                          # kT/q at 300 K, V
AREA, A_STAR, PHI = 2e-8, 110.0, 0.80  # cm^2, A/cm^2/K^2 (assumed), eV
ideal = AREA * A_STAR * 300**2 * np.exp(-PHI / VT) * np.expm1(V / VT)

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

f, a = new_fig(); a.plot(V, new*1e6, '-o', color=BLUE, **M)
save(f, a, '1_forward_IV_linear.png', 'Schottky diode forward I-V (with surf.rec)', XV, 'Current magnitude (µA)')

f, a = new_fig()
a.plot(V, old*1e6, '-s', color=ORG, label='Without surf.rec', **M)
a.plot(V, new*1e6, '-o', color=BLUE, label='With surf.rec', **M)
save(f, a, '2_surfrec_comparison_linear.png', 'Effect of surf.rec on forward I-V', XV, 'Current magnitude (µA)', dict(loc='upper left'))

f, a = new_fig()
a.semilogy(V, old, '-s', color=ORG, label='Atlas, without surf.rec', **M)
a.semilogy(V, new, '-o', color=BLUE, label='Atlas, with surf.rec', **M)
a.semilogy(V, ideal, '--', color=GR, lw=2, label='Ideal theory, 0.80 eV, no resistance')
save(f, a, '3_forward_IV_log.png', 'Forward I-V on a log scale', XV, 'Current magnitude (A)', dict(loc='lower right', fontsize=13), ylim=(1e-14, 1e-1))

f, a = new_fig()
a.plot(Vm, n_old, '-s', color=ORG, label='Without surf.rec', **M)
a.plot(Vm, n_new, '-o', color=BLUE, label='With surf.rec', **M)
save(f, a, '4_ideality_factor.png', 'Calculated local ideality factor', XV, 'Ideality factor, n', dict(loc='upper left'), ylim=(0, 17))

f, a = new_fig()
a.plot(y, Ec, color=BLUE, lw=2, label='$E_C$'); a.plot(y, Ev, color=ORG, lw=2, label='$E_V$')
a.axhline(0, color=INK2, ls='--', lw=1.2, label='$E_F$')
save(f, a, '5_band_diagram_0V.png', 'Atlas band diagram at 0 V', XY, 'Energy (eV)', dict(loc='center right', bbox_to_anchor=(1.0, 0.40)), xlim=(0, 0.5))

f, a = new_fig(); a.plot(y, E/1e3, '-o', color=BLUE, **M)
save(f, a, '6_electric_field_0V.png', 'Atlas electric field at 0 V', XY, 'Electric field magnitude (kV/cm)', xlim=(-0.005, 0.5))

f, a = new_fig()
a.plot([0, 1.7, 1.7, 2.0], [5e16, 5e16, 1e20, 1e20], color=GR, ls='--', lw=2, label='Defined in the deck')
a.semilogy(y, Nd, 'o', color=BLUE, ms=8, mec='white', label='Atlas mesh points')
save(f, a, '7_doping_profile.png', 'Donor doping: deck and mesh points', XY, 'Donor doping (cm$^{-3}$)', dict(loc='upper left'), ylim=(1e16, 5e20))

f, a = new_fig(); a.semilogy(y, ne, '-o', color=BLUE, **M)
save(f, a, '8_electron_concentration_0V.png', 'Atlas electron concentration at 0 V', XY, 'Electron concentration (cm$^{-3}$)')
print('Saved 8 graphs to', OUT)
