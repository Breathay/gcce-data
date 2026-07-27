# -*- coding: utf-8 -*-
"""Plot combined robustness comparison of Leader A/B anomalous reflector designs."""
import argparse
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
DEFAULT_DATA_A = os.path.join(SCRIPT_DIR, 'robustness_data_leaderA.npy')
DEFAULT_DATA_B = os.path.join(SCRIPT_DIR, 'robustness_data_leaderB.npy')
DEFAULT_OUTPUT = os.path.join(SCRIPT_DIR, 'robustness_summary_combined.png')

PANELS = [
    ('h_scan', 'deltas_nm', r'$\Delta h$ (nm)', 0),
    ('cd_scan', 'deltas_nm', r'$\Delta w$ (nm)', 0),
    ('w2_scan', 'deltas_nm', r'$\Delta w_2$ (nm)', 0),
    ('tspacer_scan', 'deltas_nm', r'$\Delta t$ (nm)', 0),
    ('angle_scan', 'angles_deg', r'$\theta$ (deg)', 0),
    ('wavelength_scan', 'wavelengths_nm', 'Wavelength (nm)', 1550),
]


def plot_robustness_panel(ax, x, p1, z, m1, xlabel, ref_x=None, show_ylabel=True):
    ax.plot(x, p1, 'o-', linewidth=3, markersize=8, label='1 order', color=colors[0])
    ax.plot(x, z, 'o-', linewidth=3, markersize=8, label='0 order', color=colors[1])
    ax.plot(x, m1, 'o-', linewidth=3, markersize=8, label='-1 order', color=colors[2])
    if ref_x is not None:
        ax.axvline(x=ref_x, color='gray', linestyle=':', alpha=0.5)
    ax.set_xlabel(xlabel, fontsize=20)
    if show_ylabel:
        ax.set_ylabel('Reflectance', fontsize=20)
    ax.set_ylim(0, 1)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
    ax.tick_params(direction='in', top=True, right=True, pad=8, labelsize=18)
    ax.legend(fontsize=14, frameon=False)


def add_panel_label(ax, label, fontsize=24):
    ax.text(-0.28, 1.06, label, transform=ax.transAxes,
            fontsize=fontsize, fontweight='bold', va='bottom', ha='left')


def plot_leader_block(axes, data, label=None):
    for idx, (scan_key, x_key, xlabel, ref_x) in enumerate(PANELS):
        row = idx // 3
        col = idx % 3
        scan = data[scan_key]
        plot_robustness_panel(
            axes[row, col],
            scan[x_key],
            scan['R_plus1'],
            scan['R_0'],
            scan['R_minus1'],
            xlabel,
            ref_x=ref_x,
            show_ylabel=(col == 0),
        )
    if label is not None:
        add_panel_label(axes[0, 0], label)


def main(data_path_a=DEFAULT_DATA_A, data_path_b=DEFAULT_DATA_B, output_path=DEFAULT_OUTPUT):
    data_a = np.load(data_path_a, allow_pickle=True).item()
    data_b = np.load(data_path_b, allow_pickle=True).item()

    fig = plt.figure(dpi=300, figsize=(18, 20))
    subfigs = fig.subfigures(2, 1, hspace=0.0)

    for subfig, data, label, title in zip(
        subfigs, [data_a, data_b], ['a', 'b'], ['Leader A', 'Leader B']
    ):
        axes = subfig.subplots(2, 3)
        subfig.subplots_adjust(top=0.955, hspace=0.42, wspace=0.32)
        plot_leader_block(axes, data, label=label)
        subfig.suptitle(title, fontsize=24, fontweight='bold', y=0.995)

    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Combined summary figure saved to {output_path}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Plot Leader A/B anomalous reflector robustness combined comparison figure')
    parser.add_argument('--data-a', default=DEFAULT_DATA_A, help='Path to robustness_data_leaderA.npy')
    parser.add_argument('--data-b', default=DEFAULT_DATA_B, help='Path to robustness_data_leaderB.npy')
    parser.add_argument('--output', default=DEFAULT_OUTPUT, help='Output figure path')
    args = parser.parse_args()
    main(args.data_a, args.data_b, args.output)
