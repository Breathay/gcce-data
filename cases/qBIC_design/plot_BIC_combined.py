# -*- coding: utf-8 -*-
"""Combined BIC figure: a(PB phase + wavelength) | b(a2 spectra) c(a2-Q) | d(dx spectra) e(dx-Q)"""
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from colors import colors

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['axes.unicode_minus'] = False

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = SCRIPT_DIR


def add_panel_label(ax, label, fontsize=24):
    ax.annotate(label, xy=(0, 1.06), xycoords='axes fraction',
                xytext=(-80, 0), textcoords='offset points',
                fontsize=fontsize, fontweight='bold', va='bottom', ha='right')


# ===== Load data =====
# Panel a: PB phase and center wavelength vs rotation angle
path_a = os.path.join(DATA_DIR, 'panel_a_phase_wavelength',
                      'phi_lambda_dual_axis.csv')
data_a = np.loadtxt(path_a, delimiter=',', skiprows=1)
theta_a = data_a[:, 0]          # deg
phase_a = data_a[:, 1]          # deg, simulated PB phase
two_theta_a = data_a[:, 2]      # deg, 2θ ideal geometric phase
lambda_a = data_a[:, 3]         # nm

# Panel b: a2 robustness - spectral overlay
path_b = os.path.join(DATA_DIR, 'panel_b_a2_robustness_spectra', 'spectra_overlay_plot.csv')
data_b = np.loadtxt(path_b, delimiter=',', skiprows=1)
wl_b = data_b[:, 0]
T_b = data_b[:, 1:]             # 5 columns: Δa2 = -2, -1, 0, +1, +2 nm

# Panel c: a2 robustness - Q factor
path_c = os.path.join(DATA_DIR, 'panel_c_a2_robustness_Q', 'Q_vs_delta_a2_plot.csv')
data_c = np.loadtxt(path_c, delimiter=',', skiprows=1)
delta_a2 = data_c[:, 0]         # nm
Q_a2 = data_c[:, 2]             # Q factor

# Panel d: dx robustness - spectral overlay
path_d = os.path.join(DATA_DIR, 'panel_d_dx_robustness_spectra', 'spectra_overlay_plot.csv')
data_d = np.loadtxt(path_d, delimiter=',', skiprows=1)
wl_d = data_d[:, 0]
T_d = data_d[:, 1:]             # 5 columns: Δdx = -2, -1, 0, +1, +2 nm

# Panel e: dx robustness - Q factor
path_e = os.path.join(DATA_DIR, 'panel_e_dx_robustness_Q', 'Q_vs_delta_dx_plot.csv')
data_e = np.loadtxt(path_e, delimiter=',', skiprows=1)
delta_dx = data_e[:, 0]         # nm
Q_dx = data_e[:, 2]             # Q factor

# ===== Create figure =====
fig = plt.figure(dpi=300, figsize=(14, 14))

# Layout: panel a spans full top row, b/c second row, d/e third row
ax_a = plt.subplot2grid((3, 2), (0, 0), colspan=2)
ax_b = plt.subplot2grid((3, 2), (1, 0))
ax_c = plt.subplot2grid((3, 2), (1, 1))
ax_d = plt.subplot2grid((3, 2), (2, 0))
ax_e = plt.subplot2grid((3, 2), (2, 1))

# ===== Panel a: PB phase + center wavelength dual-axis =====
ax_a2 = ax_a.twinx()

# Ideal 2θ reference line
theta_ideal = np.linspace(0, 180, 100)
ax_a.plot(theta_ideal, 2 * theta_ideal, '--', color='gray',
          linewidth=1.2, alpha=0.5)

# Simulated PB phase
line_phase, = ax_a.plot(theta_a, phase_a, 'o-', color=colors[0],
                         linewidth=2.5, markersize=8, label='PB Phase (sim.)')
# Center wavelength
line_wl, = ax_a2.plot(theta_a, lambda_a, 's-', color=colors[1],
                       linewidth=2.5, markersize=8, label='λ_peak')

ax_a.set_xlabel('Rotation angle $θ$ (deg)', fontsize=20)
ax_a.set_ylabel('Phase (deg)', fontsize=20, color=colors[0])
ax_a2.set_ylabel('Wavelength (nm)', fontsize=20, color=colors[1])
ax_a.tick_params(axis='y', labelcolor=colors[0])
ax_a2.tick_params(axis='y', labelcolor=colors[1])

ax_a.set_xticks([0, 30, 60, 90, 120, 150, 180])
ax_a.set_xlim(-5, 185)
ax_a.set_ylim(-20, 400)
ax_a2.set_ylim(552.4, 554.6)

ax_a.tick_params(direction='in', top=True, right=False, pad=8, labelsize=18)
ax_a2.tick_params(direction='in', pad=8, labelsize=18)

# Combined legend
lines = [line_phase, line_wl]
labels = [l.get_label() for l in lines]
ax_a.legend(lines, labels, fontsize=16, frameon=False, loc='upper left')

add_panel_label(ax_a, 'a')

# ===== Panel b: a2 robustness spectral overlay =====
delta_vals = [-2, -1, 0, +1, +2]
# Diverging colors: Δ<0 blue, Δ=0 black, Δ>0 red
spec_colors_b = [colors[1], colors[3], '#333333', colors[2], colors[0]]
for i in range(5):
    ax_b.plot(wl_b, T_b[:, i], color=spec_colors_b[i], linewidth=1.5,
              label=rf'$\Delta a_2$ = {delta_vals[i]:+d} nm')

ax_b.set_xlabel('Wavelength (nm)', fontsize=20)
ax_b.set_ylabel('Response (a.u.)', fontsize=20)
ax_b.set_xlim(552.2, 553.2)
ax_b.set_ylim(-0.005, 0.28)
ax_b.set_xticks([552.2, 552.6, 553.0])
ax_b.set_yticks([0, 0.1, 0.2])
ax_b.tick_params(direction='in', top=True, right=True, pad=8, labelsize=18)
ax_b.legend(fontsize=13, frameon=False)

add_panel_label(ax_b, 'b')

# ===== Panel c: a2 robustness Q =====
ax_c.plot(delta_a2, Q_a2, 'o-', color=colors[0], linewidth=2.5, markersize=10)
ax_c.set_xlabel(r'$\Delta a_2$ (nm)', fontsize=20)
ax_c.set_ylabel('$Q$ factor', fontsize=20)
ax_c.set_xticks([-2, -1, 0, 1, 2])
ax_c.set_yscale('log')
ax_c.set_ylim(1e3, 1e5)
ax_c.set_yticks([1e3, 1e4, 1e5])
ax_c.set_yticklabels([r"$10^3$", r"$10^4$", r"$10^5$"])
ax_c.tick_params(direction='in', top=True, right=True, pad=8, labelsize=18)

add_panel_label(ax_c, 'c')

# ===== Panel d: dx robustness spectral overlay =====
spec_colors_d = [colors[1], colors[3], '#333333', colors[2], colors[0]]
for i in range(5):
    ax_d.plot(wl_d, T_d[:, i], color=spec_colors_d[i], linewidth=1.5,
              label=rf'$\Delta d$ = {delta_vals[i]:+d} nm')

ax_d.set_xlabel('Wavelength (nm)', fontsize=20)
ax_d.set_ylabel('Response (a.u.)', fontsize=20)
ax_d.set_xlim(552.2, 553.2)
ax_d.set_ylim(-0.005, 0.28)
ax_d.set_xticks([552.2, 552.6, 553.0])
ax_d.set_yticks([0, 0.1, 0.2])
ax_d.tick_params(direction='in', top=True, right=True, pad=8, labelsize=18)
ax_d.legend(fontsize=13, frameon=False)

add_panel_label(ax_d, 'd')

# ===== Panel e: dx robustness Q =====
ax_e.plot(delta_dx, Q_dx, 's-', color=colors[1], linewidth=2.5, markersize=10)
ax_e.set_xlabel(r'$\Delta d$ (nm)', fontsize=20)
ax_e.set_ylabel('$Q$ factor', fontsize=20)
ax_e.set_xticks([-2, -1, 0, 1, 2])
ax_e.set_yscale('log')
ax_e.set_ylim(1e3, 1e5)
ax_e.set_yticks([1e3, 1e4, 1e5])
ax_e.set_yticklabels([r"$10^3$", r"$10^4$", r"$10^5$"])
ax_e.tick_params(direction='in', top=True, right=True, pad=8, labelsize=18)

add_panel_label(ax_e, 'e')

plt.subplots_adjust(hspace=0.45, wspace=0.45)
plt.savefig(os.path.join(DATA_DIR, 'BIC_combined.png'), dpi=300, bbox_inches='tight')
plt.close()
print("Saved: BIC_combined.png")
