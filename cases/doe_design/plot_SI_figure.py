# -*- coding: utf-8 -*-
"""DOE 64-channel beam splitter SI figure (2x2):
a (critical tolerances) | b (GS parameter convergence)
c (seed robustness)      | d (64-channel efficiency convergence)"""
import csv, os, sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from colors import colors

plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['axes.unicode_minus'] = False

HERE = os.path.dirname(os.path.abspath(__file__))


def add_panel_label(ax, label, fontsize=24):
    ax.annotate(label, xy=(0, 1.06), xycoords='axes fraction',
                xytext=(-80, 0), textcoords='offset points',
                fontsize=fontsize, fontweight='bold', va='bottom', ha='right')


def read_csv(filename):
    path = os.path.join(HERE, filename)
    rows = []
    with open(path, encoding='utf-8-sig') as f:
        for r in csv.DictReader(f):
            rows.append(r)
    return rows


# ===== Load data =====
tol   = read_csv('tolerance_tests.csv')
seed  = read_csv('seed_robustness.csv')
runs  = read_csv('all_gs_runs.csv')
spots = read_csv('spot_efficiency_evolution.csv')

# ===== Data preparation =====
# (a) Tolerance — retain only items with practical impact (N_level +/- 1, lambda +/- 0.2 nm)
keep_tol = [0, 1, 8, 9]  # indices: N=15, N=17, lambda-0.2, lambda+0.2
tol_deff_sel = [float(tol[i]['delta_eff']) for i in keep_tol]
tol_dpv_sel  = [float(tol[i]['delta_pv']) for i in keep_tol]
tol_lbl_sel  = ['$N_{level}$ -1\n(15 levels)', '$N_{level}$ +1\n(17 levels)',
                r'$\lambda$ -0.2 nm', r'$\lambda$ +0.2 nm']

# (b) GS parameter scan — unified colormap showing optimisation convergence
c_all    = np.array([float(r['c']) for r in runs])
loop_all = np.array([float(r['loop']) for r in runs])
fom_all  = np.array([float(r['fom']) for r in runs])
rnd_all  = np.array([int(r['round']) for r in runs])

# Colour by FOM (higher FOM → greener)
from matplotlib.colors import Normalize
fom_norm = Normalize(vmin=fom_all.min(), vmax=fom_all.max())

# (c) Seed robustness
seeds    = [r['seed'] for r in seed]
eff_seed = np.array([float(r['total_efficiency_percent']) for r in seed])
rms_seed = np.array([float(r['rms_uniformity_percent']) for r in seed])
pv_seed  = np.array([float(r['pv_uniformity_percent']) for r in seed])

# (d) 64-channel — initial / intermediate / final
ch = np.arange(1, 65)
sp_initial    = np.array([float(r['R1_baseline_pct']) for r in spots])
sp_intermediate = np.array([float(r['R3_best_pct']) for r in spots])
sp_final      = np.array([float(r['R5_best_pct']) for r in spots])
ideal = 100.0 / 64

# ===== Create figure =====
fig = plt.figure(dpi=300, figsize=(16, 12))
ax_a = plt.subplot2grid((2, 2), (0, 0))
ax_b = plt.subplot2grid((2, 2), (0, 1))
ax_c = plt.subplot2grid((2, 2), (1, 0))
ax_d = plt.subplot2grid((2, 2), (1, 1))

# ---- (a) Critical tolerance analysis (4 items) ----
x_a = np.arange(4); w_a = 0.3
ax_a.bar(x_a - w_a/2, tol_deff_sel, w_a, label='Delta Efficiency',
         color=colors[0], edgecolor='white', alpha=0.85)
ax_a.bar(x_a + w_a/2, tol_dpv_sel, w_a, label='Delta PV uniformity',
         color=colors[1], edgecolor='white', alpha=0.85)
ax_a.axhline(y=0, color='#333333', lw=1)

for i, (de, dp) in enumerate(zip(tol_deff_sel, tol_dpv_sel)):
    for val, x_off in [(de, -w_a/2), (dp, +w_a/2)]:
        va = 'bottom' if val >= 0 else 'top'; off = 0.04 if val >= 0 else -0.06
        ax_a.text(x_a[i] + x_off, val + off, f'{val:+.2f}',
                  ha='center', va=va, fontsize=12, fontweight='bold')

ax_a.set_xticks(x_a)
ax_a.set_xticklabels(tol_lbl_sel, fontsize=11, rotation=20, ha='right')
ax_a.set_ylabel('Performance change (pp)', fontsize=18)
ax_a.set_ylim(-1.3, 1.0)
ax_a.legend(fontsize=14, frameon=False, loc='upper center')
ax_a.tick_params(direction='in', top=True, right=True, pad=6, labelsize=14)
add_panel_label(ax_a, 'a')

# ---- (b) GS parameter convergence — FOM-coloured scatter ----
sc = ax_b.scatter(c_all, loop_all, c=fom_all, cmap='RdYlGn', norm=fom_norm,
                  s=100, edgecolors='white', linewidth=0.5, zorder=5)

best_i = np.argmax(fom_all)
ax_b.scatter(c_all[best_i], loop_all[best_i], s=300, c='none',
             edgecolors=colors[0], linewidth=2.5, marker='o', zorder=10)
ax_b.annotate(f'Optimal: $c$={c_all[best_i]:.2f}, loop={int(loop_all[best_i])}\n'
              f'FOM = {fom_all[best_i]:.1f}',
              xy=(c_all[best_i], loop_all[best_i]),
              xytext=(0.22, 270), fontsize=11, color=colors[0], fontweight='bold',
              arrowprops=dict(arrowstyle='->', color=colors[0], lw=1.5), ha='center')

ax_b.set_xlabel('Weight exponent $c$', fontsize=18)
ax_b.set_ylabel('GS iterations (loop)', fontsize=18)
ax_b.tick_params(direction='in', top=True, right=True, pad=6, labelsize=13)

cbar = fig.colorbar(sc, ax=ax_b, pad=0.02)
cbar.set_label('FOM', fontsize=14)
cbar.ax.tick_params(labelsize=12)
add_panel_label(ax_b, 'b')

# ---- (c) Seed robustness ----
x_s = np.arange(8); w_s = 0.22
ax_c.bar(x_s - w_s, eff_seed, w_s, color=colors[0], alpha=0.85, edgecolor='white', label='Efficiency')
ax_c.bar(x_s,        rms_seed, w_s, color=colors[1], alpha=0.85, edgecolor='white', label='RMS')
ax_c.bar(x_s + w_s,  pv_seed,  w_s, color='#CCCCCC', alpha=0.85, edgecolor='white', label='PV')

ax_c.axhline(y=eff_seed.mean(), color=colors[0], ls='--', lw=1.2, alpha=0.5)
ax_c.axhline(y=rms_seed.mean(), color=colors[1], ls='--', lw=1.2, alpha=0.5)
ax_c.axhline(y=pv_seed.mean(),  color='gray', ls='--', lw=1.2, alpha=0.5)

ax_c.set_xticks(x_s)
ax_c.set_xticklabels([str(s) for s in seeds], fontsize=13, rotation=30, ha='right')
ax_c.set_xlabel('Random seed', fontsize=18)
ax_c.set_ylabel('Performance (%)', fontsize=18)
ax_c.set_ylim(80, 105)
ax_c.legend(fontsize=14, frameon=False, loc='upper center', ncol=3)
ax_c.tick_params(direction='in', top=True, right=True, pad=6, labelsize=13)
add_panel_label(ax_c, 'c')

# ---- (d) 64-channel efficiency convergence ----
ax_d.fill_between(ch, sp_initial, sp_final, alpha=0.05, color='gray')
ax_d.plot(ch, sp_initial, '-', color='#CCCCCC', linewidth=1.5,
          label='Initial')
ax_d.plot(ch, sp_intermediate, '-', color=colors[1], linewidth=1.3,
          label='Intermediate')
ax_d.plot(ch, sp_final, '-', color=colors[0], linewidth=1.2,
          label='Final')
ax_d.axhline(y=ideal, color='#333333', ls='--', lw=1.2, alpha=0.5)
ax_d.text(62, ideal + 0.08, f'{ideal:.2f}%', fontsize=14, color='gray', ha='right')

ax_d.set_xlabel('Channel index', fontsize=18)
ax_d.set_ylabel('Efficiency per channel (%)', fontsize=18)
ax_d.set_xlim(0, 65)
ax_d.legend(fontsize=13, frameon=False, loc='upper right')
ax_d.tick_params(direction='in', top=True, right=True, pad=6, labelsize=13)
add_panel_label(ax_d, 'd')

plt.subplots_adjust(hspace=0.38, wspace=0.38)
out = os.path.join(HERE, 'SI_figure.png')
plt.savefig(out, dpi=300, bbox_inches='tight')
plt.close()
print(f"Saved: {out}")
