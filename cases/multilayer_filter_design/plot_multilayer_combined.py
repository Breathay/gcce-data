# -*- coding: utf-8 -*-
"""Multilayer triple-passband combined robustness figure: a(nominal spectrum) | b(thickness ±2%) c(layer sensitivity) | d(angular) e(refractive index)"""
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
ROBUST_DIR = os.path.join(DATA_DIR, 'robust')


def add_panel_label(ax, label, fontsize=24):
    ax.annotate(label, xy=(0, 1.06), xycoords='axes fraction',
                xytext=(-80, 0), textcoords='offset points',
                fontsize=fontsize, fontweight='bold', va='bottom', ha='right')


# ===== Load data =====
# Panel a: nominal spectrum
spec = np.loadtxt(os.path.join(DATA_DIR, 'spectrum.txt'), skiprows=1)
wl_spec = spec[:, 0]
T_spec = spec[:, 1] * 100  # → %

# Panel b: thickness uniformity ±2% spectral overlay
# Format: sample_id, wavelength_nm, transmission_pct
raw_2pct = np.loadtxt(os.path.join(ROBUST_DIR, 'raw_thickness_uniformity_2pct.csv'),
                       delimiter=',', skiprows=1)
# Group by sample_id
sample_ids = np.unique(raw_2pct[:, 0]).astype(int)
# Assume each sample has the same number of wavelength points
n_pts = np.sum(raw_2pct[:, 0] == sample_ids[0])
wl_2pct = raw_2pct[:n_pts, 1]
T_2pct_all = raw_2pct[:, 2].reshape(len(sample_ids), n_pts)

# Also load nominal spectrum (for reference line in panel b)
nom_spec = np.loadtxt(os.path.join(ROBUST_DIR, 'raw_nominal_spectrum.csv'),
                       delimiter=',', skiprows=1)
wl_nom = nom_spec[:, 0]
T_nom = nom_spec[:, 1]

# Panel c: layer sensitivity
sens = np.loadtxt(os.path.join(ROBUST_DIR, 'raw_layer_sensitivity.csv'),
                   delimiter=',', skiprows=1,
                   dtype={'names': ('layer', 'mat', 'thk', 'delta',
                                    'T554', 'T604', 'T633', 'c554', 'c604', 'c633'),
                          'formats': ('i4', 'U2', 'f8', 'U4', 'f8', 'f8', 'f8', 'f8', 'f8', 'f8')})
# Compute per-layer max sensitivity = max(|T_nominal - T_perturbed|) among 3 passbands
# Nominal values from report: 554nm=99.40%, 604nm=98.09%, 633nm=99.01%
nom_T = np.array([99.40, 98.09, 99.01])
unique_layers = np.unique(sens['layer'])
layer_sens = []
for layer_no in unique_layers:
    mask = sens['layer'] == layer_no
    perturbed = np.column_stack([sens['T554'][mask], sens['T604'][mask], sens['T633'][mask]])
    delta_T = np.abs(perturbed - nom_T)
    max_delta = delta_T.max()
    mat = sens['mat'][mask][0]
    thk = sens['thk'][mask][0]
    layer_sens.append((layer_no, mat, thk, max_delta))
layer_sens = np.array(layer_sens, dtype=[('layer', 'i4'), ('mat', 'U2'),
                                          ('thk', 'f8'), ('sens', 'f8')])
# Sort by sensitivity in descending order
layer_sens = np.sort(layer_sens, order='sens')[::-1]

# Panel d: angular robustness
ang = np.loadtxt(os.path.join(ROBUST_DIR, 'raw_angle_robustness.csv'),
                  delimiter=',', skiprows=1)
wl_ang = ang[:, 0]
# columns: 0deg_TE, 0deg_TM, 2deg_TE, 2deg_TM, 5deg_TE, 5deg_TM, 10deg_TE, 10deg_TM
T_ang_TE = ang[:, [1, 3, 5, 7]]   # TE only
T_ang_TM = ang[:, [2, 4, 6, 8]]   # TM only

# Panel e: refractive index robustness → replaced by thinnest critical layer thickness scan
n_data = np.loadtxt(os.path.join(ROBUST_DIR, 'raw_refractive_index_robustness.csv'),
                     delimiter=',', skiprows=1)
wl_n = n_data[:, 0]
T_n_cases = n_data[:, 1:]  # 5 columns
n_labels = ['nominal\nnH=2.35,nL=1.38',
            'nH=2.33,nL=1.36',
            'nH=2.37,nL=1.40',
            'nH=2.33,nL=1.40',
            'nH=2.37,nL=1.36']

# Panel e: thinnest critical layer L27 (H, 24.89nm) thickness scan ±5nm
crit = np.loadtxt(os.path.join(ROBUST_DIR, 'raw_critical_layer_27_H_25nm.csv'),
                   delimiter=',', skiprows=1)
delta_thk = crit[:, 0]   # nm
T_crit_554 = crit[:, 1]  # %
T_crit_604 = crit[:, 2]
T_crit_633 = crit[:, 3]

# ===== Create figure =====
fig = plt.figure(dpi=300, figsize=(16, 16))

# Layout: panel a spans top row, panels b/c in second row, d/e in third row
ax_a = plt.subplot2grid((3, 2), (0, 0), colspan=2)
ax_b = plt.subplot2grid((3, 2), (1, 0))
ax_c = plt.subplot2grid((3, 2), (1, 1))
ax_d = plt.subplot2grid((3, 2), (2, 0))
ax_e = plt.subplot2grid((3, 2), (2, 1))

target_wls = [554.0, 604.0, 633.0]
bw = 3  # passband half-width (nm)

# ===== Panel a: nominal spectrum =====
ax_a.plot(wl_spec, T_spec, color=colors[0], linewidth=1.8)
# target passband
for tw in target_wls:
    ax_a.axvspan(tw - bw, tw + bw, alpha=0.12, color=colors[1])
# sideband region
ax_a.axvspan(500, 522, alpha=0.08, color='green')
ax_a.axvspan(650, 680, alpha=0.08, color='green')
# target line
ax_a.axhline(y=90, color=colors[4], linestyle='--', linewidth=1, alpha=0.5)
# limit line
ax_a.axhline(y=0.001, color=colors[4], linestyle=':', linewidth=1, alpha=0.5)

ax_a.set_xlabel('Wavelength (nm)', fontsize=22)
ax_a.set_ylabel('Transmission (%)', fontsize=22)
ax_a.set_xlim(490, 680)
ax_a.set_ylim(-2, 105)
ax_a.set_xticks([500, 550, 600, 650])
ax_a.set_yticks([0, 25, 50, 75, 100])
ax_a.tick_params(direction='in', top=True, right=True, pad=8, labelsize=18)

add_panel_label(ax_a, 'a')

# ===== Panel b: thickness uniformity ±2% Monte Carlo =====
# Draw all MC samples in light gray
n_show = min(100, len(sample_ids))
for i in range(n_show):
    ax_b.plot(wl_2pct, T_2pct_all[i, :], color='gray', linewidth=0.3, alpha=0.5)
# nominal reference line
ax_b.plot(wl_nom, T_nom, color=colors[0], linewidth=1.8, label='Reference')
ax_b.set_xlabel('Wavelength (nm)', fontsize=20)
ax_b.set_ylabel('Transmission (%)', fontsize=20)
ax_b.set_xlim(520, 660)
ax_b.set_ylim(-2, 105)
ax_b.set_xticks([540, 580, 620, 660])
ax_b.set_yticks([0, 50, 100])
ax_b.tick_params(direction='in', top=True, right=True, pad=8, labelsize=16)
ax_b.legend(fontsize=14, frameon=False, loc='upper center',
           bbox_to_anchor=(0.4, 1.02))
# mark passband positions
for tw in target_wls:
    ax_b.axvline(x=tw, color=colors[1], linestyle='--', linewidth=0.8, alpha=0.5)

add_panel_label(ax_b, 'b')

# ===== Panel c: layer sensitivity Top 15 =====
top_n = 15
top_layers = layer_sens[:top_n]
y_pos = np.arange(top_n)
sens_vals = top_layers['sens']
colors_bar = []
for m in top_layers['mat']:
    colors_bar.append(colors[0] if m == 'H' else colors[1])

ax_c.barh(y_pos, sens_vals, color=colors_bar, edgecolor='white', height=0.7)
# label with layer number and material
tick_labels = [f"$L${int(l)} (${m}$)" for l, m in zip(top_layers['layer'], top_layers['mat'])]
ax_c.set_yticks(y_pos)
ax_c.set_yticklabels(tick_labels, fontsize=13)
ax_c.set_xlabel(r'Max $|\Delta T|$ (%)', fontsize=20)
ax_c.set_ylim(-0.8, top_n - 0.2)
ax_c.invert_yaxis()
ax_c.tick_params(direction='in', top=True, right=True, pad=8, labelsize=16)

# color legend
from matplotlib.patches import Patch
legend_elements = [Patch(facecolor=colors[0], label='$H$ ($n$=2.35)'),
                   Patch(facecolor=colors[1], label='$L$ ($n$=1.38)')]
ax_c.legend(handles=legend_elements, fontsize=14, frameon=False, loc='lower right')

add_panel_label(ax_c, 'c')

# ===== Panel d: angular robustness (TE) =====
ang_labels = ['0°', '2°', '5°', '10°']
ang_colors = ['#333333', colors[3], colors[1], colors[0]]
for i in range(4):
    ax_d.plot(wl_ang, T_ang_TE[:, i], color=ang_colors[i], linewidth=1.5,
              label=f'{ang_labels[i]} TE')

ax_d.set_xlabel('Wavelength (nm)', fontsize=20)
ax_d.set_ylabel('Transmission (%)', fontsize=20)
ax_d.set_xlim(520, 660)
ax_d.set_ylim(-2, 105)
ax_d.set_xticks([540, 580, 620, 660])
ax_d.set_yticks([0, 50, 100])
ax_d.tick_params(direction='in', top=True, right=True, pad=8, labelsize=16)
ax_d.legend(fontsize=13, frameon=False, loc='upper center',
           bbox_to_anchor=(0.4, 1.02))

add_panel_label(ax_d, 'd')

# ===== Panel e: thinnest critical layer L27 (H, 24.89nm) thickness scan =====
ax_e.plot(delta_thk, T_crit_554, 'o-', color=colors[0], linewidth=2, markersize=5,
          label='554 nm')
ax_e.plot(delta_thk, T_crit_604, 's-', color=colors[1], linewidth=2, markersize=5,
          label='604 nm')
ax_e.plot(delta_thk, T_crit_633, '^-', color='#333333', linewidth=2, markersize=5,
          label='633 nm')
# nominal thickness line
ax_e.axvline(x=0, color='gray', linestyle='--', linewidth=1, alpha=0.5)
# nominal T reference
ax_e.axhline(y=99.40, color=colors[0], linestyle=':', linewidth=0.8, alpha=0.4)
ax_e.axhline(y=98.09, color=colors[1], linestyle=':', linewidth=0.8, alpha=0.4)
ax_e.axhline(y=99.01, color='#333333', linestyle=':', linewidth=0.8, alpha=0.4)

ax_e.set_xlabel('Thickness error (nm)', fontsize=20)
ax_e.set_ylabel('Peak $T$ (%)', fontsize=20)
ax_e.set_xticks([-5, -2.5, 0, 2.5, 5])
ax_e.set_ylim(93, 101)
ax_e.tick_params(direction='in', top=True, right=True, pad=8, labelsize=16)
ax_e.legend(fontsize=13, frameon=False, loc='lower left')
# title labels layer info
ax_e.set_title('Layer 27 (H, 24.89 nm)', fontsize=16, pad=8)

add_panel_label(ax_e, 'e')

plt.subplots_adjust(hspace=0.42, wspace=0.42)
output_path = os.path.join(ROBUST_DIR, 'multilayer_robustness_combined.png')
plt.savefig(output_path, dpi=300, bbox_inches='tight')
plt.close()
print("Saved:", output_path)
