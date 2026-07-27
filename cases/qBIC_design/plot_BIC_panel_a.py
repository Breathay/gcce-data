# -*- coding: utf-8 -*-
"""BIC panel a standalone: PB phase and center wavelength vs rotation angle."""
import os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(SCRIPT_DIR, '..'))
from colors import colors

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['axes.unicode_minus'] = False

# ---- Load data ----
data_path = os.path.join(SCRIPT_DIR, 'panel_a_phase_wavelength',
                         'phi_lambda_dual_axis.csv')
theta, phi, two_theta, lam = [], [], [], []
with open(data_path, encoding='utf-8') as f:
    for line in f:
        if line.startswith('#'):
            continue
        parts = line.strip().split(',')
        if len(parts) < 4:
            continue
        theta.append(float(parts[0]))
        phi.append(float(parts[1]))
        two_theta.append(float(parts[2]))
        lam.append(float(parts[3]))

theta = np.array(theta)
phi = np.array(phi)
two_theta = np.array(two_theta)
lam = np.array(lam)

# ---- Figure: square-ish, slightly wider ----
fig, ax1 = plt.subplots(dpi=300, figsize=(7, 5.5))

# Left axis: PB phase
ax1.plot(theta, phi, 'o-', color=colors[0], markersize=10,
         linewidth=2.2, markeredgecolor='white', markeredgewidth=0.5,
         label='Simulated PB phase')
ax1.plot(theta, two_theta, '--', color='#333333', linewidth=1.8,
         label=r'$\varphi = 2\theta$ (ideal)')

ax1.set_xlabel(r'Rotation angle $\theta$ (°)', fontsize=28)
ax1.set_ylabel('PB phase (°)', fontsize=28, color=colors[0])
ax1.tick_params(axis='y', labelcolor=colors[0], labelsize=22, pad=10,
                direction='in', width=1.2, length=6)
ax1.tick_params(axis='x', labelsize=22, pad=10, direction='in',
                width=1.2, length=6)
ax1.set_xlim(-5, 185)
ax1.set_ylim(-20, 420)
ax1.set_xticks([0, 90, 180])
ax1.set_yticks([0, 180, 360])

# Right axis: center wavelength
ax2 = ax1.twinx()
ax2.plot(theta, lam, 's-', color=colors[1], markersize=11,
         linewidth=2.5, markeredgecolor='white', markeredgewidth=0.5,
         label='Center wavelength')
ax2.set_ylabel('Center wavelength (nm)', fontsize=28, color=colors[1])
ax2.tick_params(axis='y', labelcolor=colors[1], labelsize=22, pad=10,
                direction='in', width=1.2, length=6)
ax2.set_ylim(550, 558)
ax2.set_yticks([551, 554, 557])

# Legend
lines1, labels1 = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines1 + lines2, labels1 + labels2, fontsize=18, frameon=False,
           loc='upper left')

# Style spines
for ax in [ax1, ax2]:
    for sp in ax.spines.values():
        sp.set_linewidth(1.0)

fig.tight_layout()

out = os.path.join(SCRIPT_DIR, 'panel_a_standalone.png')
plt.savefig(out, dpi=300, bbox_inches='tight')
plt.close()
print(f'Done: {out}')
