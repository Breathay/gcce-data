# -*- coding: utf-8 -*-
"""Plot Leader B anomalous reflector robustness summary from robustness_data_leaderB.npy."""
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
DEFAULT_DATA = os.path.join(SCRIPT_DIR, 'robustness_data_leaderB.npy')
DEFAULT_OUTPUT = os.path.join(SCRIPT_DIR, 'robustness_summary_leaderB.png')


def plot_robustness_panel(ax, x, p1, z, m1, xlabel, ref_x=None):
    ax.plot(x, p1, 'o-', linewidth=3, markersize=8, label='1 order', color=colors[0])
    ax.plot(x, z, 'o-', linewidth=3, markersize=8, label='0 order', color=colors[1])
    ax.plot(x, m1, 'o-', linewidth=3, markersize=8, label='-1 order', color=colors[2])
    if ref_x is not None:
        ax.axvline(x=ref_x, color='gray', linestyle=':', alpha=0.5)
    ax.set_xlabel(xlabel, fontsize=20)
    ax.set_ylabel('Reflectance', fontsize=20)
    ax.set_ylim(0, 1)
    ax.set_yticks([0, 0.25, 0.5, 0.75, 1])
    ax.tick_params(direction='in', top=True, right=True, pad=8, labelsize=18)
    ax.legend(fontsize=16, frameon=False)


def main(data_path=DEFAULT_DATA, output_path=DEFAULT_OUTPUT):
    data = np.load(data_path, allow_pickle=True).item()

    fig, axes = plt.subplots(2, 3, dpi=300, figsize=(18, 10))

    plot_robustness_panel(
        axes[0, 0],
        data['h_scan']['deltas_nm'],
        data['h_scan']['R_plus1'],
        data['h_scan']['R_0'],
        data['h_scan']['R_minus1'],
        r'$\Delta h$ (nm)',
        ref_x=0,
    )
    plot_robustness_panel(
        axes[0, 1],
        data['cd_scan']['deltas_nm'],
        data['cd_scan']['R_plus1'],
        data['cd_scan']['R_0'],
        data['cd_scan']['R_minus1'],
        r'$\Delta w$ (nm)',
        ref_x=0,
    )
    plot_robustness_panel(
        axes[0, 2],
        data['w2_scan']['deltas_nm'],
        data['w2_scan']['R_plus1'],
        data['w2_scan']['R_0'],
        data['w2_scan']['R_minus1'],
        r'$\Delta w_2$ (nm)',
        ref_x=0,
    )
    plot_robustness_panel(
        axes[1, 0],
        data['tspacer_scan']['deltas_nm'],
        data['tspacer_scan']['R_plus1'],
        data['tspacer_scan']['R_0'],
        data['tspacer_scan']['R_minus1'],
        r'$\Delta t$ (nm)',
        ref_x=0,
    )
    plot_robustness_panel(
        axes[1, 1],
        data['angle_scan']['angles_deg'],
        data['angle_scan']['R_plus1'],
        data['angle_scan']['R_0'],
        data['angle_scan']['R_minus1'],
        r'$\theta$ (deg)',
        ref_x=0,
    )
    plot_robustness_panel(
        axes[1, 2],
        data['wavelength_scan']['wavelengths_nm'],
        data['wavelength_scan']['R_plus1'],
        data['wavelength_scan']['R_0'],
        data['wavelength_scan']['R_minus1'],
        'Wavelength (nm)',
        ref_x=1550,
    )

    fig.suptitle('Leader B', fontsize=24, fontweight='bold')
    plt.tight_layout(rect=[0, 0, 1, 0.96])
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()
    print(f"Summary figure saved to {output_path}")


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Plot Leader B anomalous reflector robustness summary figure')
    parser.add_argument(
        '--data',
        default=DEFAULT_DATA,
        help='Path to robustness_data_leaderB.npy',
    )
    parser.add_argument(
        '--output',
        default=DEFAULT_OUTPUT,
        help='Output figure path',
    )
    args = parser.parse_args()
    main(args.data, args.output)
