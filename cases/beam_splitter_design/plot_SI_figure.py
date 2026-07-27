# -*- coding: utf-8 -*-
"""
SI Figure — 1550nm Reflective 4-Channel Beam Splitter
======================================================
a: Final design channel efficiency (TE/TM/unpolarized grouped bars)
b: h x s cavity scan FOM heatmap
c: h/w/s single-parameter tolerance — FOM retention curves
d: Sensitivity ranking + manufacturing tolerance recommendations

Output: SI_figure.png  (300 DPI)
"""

import csv, json, os, sys
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np

# ---- Shared SI color palette ----
SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(SCRIPT_DIR, '..'))
from colors import colors

plt.rcParams['font.family'] = 'Arial'
plt.rcParams['axes.unicode_minus'] = False

# ---- SI convention: panel label helper ----
def add_panel_label(ax, label, fontsize=24):
    ax.annotate(label, xy=(0, 1.06), xycoords='axes fraction',
                xytext=(-80, 0), textcoords='offset points',
                fontsize=fontsize, fontweight='bold', va='bottom', ha='right')

# ---- Axis style helper ----
def style_ax(ax, labelsize=16, pad=8):
    ax.tick_params(direction='in', top=True, right=True, pad=pad, labelsize=labelsize)
    for sp in ax.spines.values():
        sp.set_linewidth(0.8)

# ---- Color assignments ----
C_TE    = colors[1]   # blue
C_TM    = colors[0]   # red
C_UNPOL = '#333333'   # dark gray
C_H     = colors[0]   # red  — most sensitive
C_W     = colors[1]   # blue
C_S     = '#5BAF7C'   # green — most robust
C_GRAY  = '#888888'
C_DARK  = '#333333'

# ============================================================
# Load data
# ============================================================
with open(os.path.join(SCRIPT_DIR, '01_final_design.json'), encoding='utf-8') as f:
    design = json.load(f)
with open(os.path.join(SCRIPT_DIR, '04_robustness_summary.json'), encoding='utf-8') as f:
    robust = json.load(f)

hs_rows = []
with open(os.path.join(SCRIPT_DIR, '03_hs_cavity_scan.csv'), encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        hs_rows.append(r)

tol_rows = []
with open(os.path.join(SCRIPT_DIR, '04_robustness_tolerance.csv'), encoding='utf-8-sig') as f:
    for r in csv.DictReader(f):
        tol_rows.append(r)

# ============================================================
# Prepare data
# ============================================================
perf = design['performance_nn9']
ch_labels = ['(+1,0)', '(-1,0)', '(0,+1)', '(0,-1)']
te_vals = [perf['TE_channels'][k] * 100 for k in ch_labels]
tm_vals = [perf['TM_channels'][k] * 100 for k in ch_labels]
up_vals = [perf['unpolarized_channels'][k] * 100 for k in ch_labels]

# h x s cavity scan grid — convert to percentage for unified scale
h_vals = sorted(set(float(r['h_nm']) for r in hs_rows))
s_vals = sorted(set(float(r['s_nm']) for r in hs_rows))
eff_grid = np.zeros((len(h_vals), len(s_vals)))
for r in hs_rows:
    hi = h_vals.index(float(r['h_nm']))
    si = s_vals.index(float(r['s_nm']))
    eff_grid[hi, si] = float(r['FOM_avg']) * 100  # unified % scale

# Tolerance data grouped by parameter
tol_params = {'h': [], 'w': [], 's': []}
for r in tol_rows:
    p = r['parameter']
    tol_params[p].append((float(r['value_nm']), float(r['retention_pct'])))
for p in tol_params:
    tol_params[p].sort(key=lambda x: x[0])

# ============================================================
# Figure — 4-panel 2x2 layout (SI convention)
# ============================================================
fig = plt.figure(dpi=300, figsize=(14, 12))
ax_a = plt.subplot2grid((2, 2), (0, 0))
ax_b = plt.subplot2grid((2, 2), (0, 1))
ax_c = plt.subplot2grid((2, 2), (1, 0))
ax_d = plt.subplot2grid((2, 2), (1, 1))

# ---- (a) Final design channel efficiency ----
x = np.arange(4)
w = 0.25
ax_a.bar(x - w, te_vals, w, color=C_TE, edgecolor='white', label='TE')
ax_a.bar(x,      tm_vals, w, color=C_TM, edgecolor='white', label='TM')
ax_a.bar(x + w,  up_vals, w, color=C_UNPOL, edgecolor='white', alpha=0.85,
         label='Non-pol.')
ax_a.set_xticks(x)
ax_a.set_xticklabels(ch_labels, fontsize=16)
ax_a.set_ylabel('Efficiency (%)', fontsize=20)
ax_a.set_ylim(23.8, 24.9)
ax_a.legend(fontsize=13, frameon=False, loc='upper center',
            bbox_to_anchor=(0.5, 0.99), ncol=3)
style_ax(ax_a)
add_panel_label(ax_a, 'a')

# ---- (b) h x s cavity scan heatmap ----
im = ax_b.pcolormesh(s_vals, h_vals, eff_grid, cmap='bwr',
                     shading='auto', vmin=86, vmax=99)
cbar = plt.colorbar(im, ax=ax_b, shrink=0.85)
cbar.set_label('Efficiency (%)', fontsize=16)
cbar.ax.tick_params(labelsize=13)

# Mark optimal point (h=391, s=110) — annotation placed inside plot area
ax_b.plot(110, 391, 'o', color=C_DARK, markersize=10,
          markeredgecolor='white', markeredgewidth=1.5, zorder=10)
ax_b.annotate('Optimal\n($h$=391, $s$=110)', xy=(110, 391),
              xytext=(95, 412), fontsize=11, fontweight='bold',
              color=C_DARK,
              arrowprops=dict(arrowstyle='->', color=C_DARK, lw=1.8),
              bbox=dict(boxstyle='round', facecolor='white', alpha=0.85))

ax_b.set_xlabel('Spacer $s$ (nm)', fontsize=20)
ax_b.set_ylabel('Pillar height $h$ (nm)', fontsize=20)
style_ax(ax_b)
add_panel_label(ax_b, 'b')

# ---- (c) h/w/s tolerance retention curves ----
for p, col, mk, lbl in [('h', C_H, 'o', 'Pillar height $h$'),
                          ('w', C_W, 's', 'Pillar width $w$'),
                          ('s', C_S, '^', 'Spacer $s$')]:
    vs = np.array([v[0] for v in tol_params[p]])
    ret = np.array([v[1] for v in tol_params[p]])
    nominal = vs[ret == 100][0]
    dv = vs - nominal
    ax_c.plot(dv, ret, marker=mk, color=col, linewidth=2.2, markersize=9,
              markeredgecolor='white', markeredgewidth=0.5, label=lbl)

ax_c.axhline(y=100, color=C_GRAY, lw=1.2, alpha=0.5)
ax_c.axhline(y=90, color=C_GRAY, ls='--', lw=1, alpha=0.4)
ax_c.axvline(x=0, color=C_GRAY, ls=':', lw=0.8, alpha=0.3)
ax_c.text(0, 85, '90% retention', fontsize=12, color='#555555',
         ha='center', va='center')

ax_c.set_xlabel('Deviation from nominal (nm)', fontsize=20)
ax_c.set_ylabel('Efficiency (%)', fontsize=20)
ax_c.legend(fontsize=13, frameon=False, loc='lower left')
ax_c.set_ylim(68, 103)
style_ax(ax_c)
add_panel_label(ax_c, 'c')

# ---- (d) Sensitivity ranking + manufacturing summary ----
sens = robust['min_retention']
params = ['h', 'w', 's']
ret_vals = [sens['h_pct'], sens['w_pct'], sens['s_pct']]
bar_colors = [C_H, C_W, C_S]

bars = ax_d.bar(params, ret_vals, color=bar_colors, edgecolor='white',
                linewidth=0.8, width=0.5)
ax_d.axhline(y=100, color=C_GRAY, lw=1.2, alpha=0.5)
ax_d.axhline(y=90, color=C_GRAY, ls='--', lw=1, alpha=0.4)

for bar, val in zip(bars, ret_vals):
    ax_d.text(bar.get_x() + bar.get_width() / 2.,
              bar.get_height() + 0.7,
              f'{val:.1f}%', ha='center', va='bottom',
              fontsize=13, fontweight='bold')

# Tolerance recommendation text box — anchored top-right to avoid bars
tol_rec = robust['manufacturing_tolerance_recommendation']
ax_d.text(0.02, 0.95,
          f"Sensitivity: ${robust['sensitivity_ranking']}$",
          transform=ax_d.transAxes, fontsize=12, ha='left', va='top',
          bbox=dict(boxstyle='round', facecolor='#F5F5F5', alpha=0.92,
                    edgecolor='#CCCCCC'))

ax_d.set_ylabel('Efficiency (%)', fontsize=20)
ax_d.set_ylim(65, 103)
ax_d.set_xticks(range(len(params)))
ax_d.set_xticklabels(['Pillar height $h$', 'Pillar width $w$', 'Spacer $s$'],
                     fontsize=16)
style_ax(ax_d)
add_panel_label(ax_d, 'd')

# ============================================================
# Final layout & save (SI convention)
# ============================================================
plt.subplots_adjust(hspace=0.42, wspace=0.42)

out = os.path.join(SCRIPT_DIR, 'SI_figure.png')
plt.savefig(out, dpi=300, bbox_inches='tight')
plt.close()
print(f'Done: {out}')
