# -*- coding: utf-8 -*-
"""Metalens composite figure: LUT (a,b) + Layout (c) + Focal spot (d) + Height scan (e), 3x4 panel"""
import argparse
import os
import sys

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.axes_grid1 import make_axes_locatable

sys.path.append(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from colors import colors

plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['axes.unicode_minus'] = False

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_LUT = os.path.join(SCRIPT_DIR, 'final_LUT.npy')
DEFAULT_LUT_MONO = os.path.join(SCRIPT_DIR, 'final_LUT_mono.npy')
DEFAULT_WIDTH_MAP = os.path.join(SCRIPT_DIR, 'final_width_map.npy')
DEFAULT_FOCAL_SPOT = os.path.join(SCRIPT_DIR, 'Fig5h2_focal_spot.npz')
DEFAULT_HEIGHT_SCAN = os.path.join(SCRIPT_DIR, 'lut_height_scan_data_leaderB.npy')
DEFAULT_OUTPUT = os.path.join(SCRIPT_DIR, 'final_LUT.png')

R_LENS = 300000


def add_panel_label(ax, label, fontsize=30):
    ax.text(-0.14, 1.06, label, transform=ax.transAxes,
            fontsize=fontsize, fontweight='bold', va='bottom', ha='left')


def plot_lut_phase(ax, widths, phases, mono_w, mono_p):
    # Shift phase data into [-2π, 2π] range
    mid = (phases.max() + phases.min()) / 2
    shift = 2 * np.pi * np.round(mid / (2 * np.pi))
    phases = phases - shift
    mono_p = mono_p - shift
    ax.plot(widths, phases, 'o-', linewidth=3, markersize=6,
            label='All', color=colors[0])
    ax.plot(mono_w, mono_p, 'o-', linewidth=3, markersize=6,
            label='Monotonic', color=colors[1])
    ax.axhline(y=mono_p[0], color='gray', linestyle='--', alpha=0.5)
    ax.axhline(y=mono_p[0] - 2 * np.pi, color='gray', linestyle='--', alpha=0.5, label='2π')
    ax.set_xlabel('Width (nm)', fontsize=26)
    ax.set_ylabel('Phase (rad)', fontsize=26)
    ax.set_xticks([100, 200, 300])
    ax.set_yticks([-2 * np.pi, 0, 2 * np.pi])
    ax.set_yticklabels(['-2π', '0', '2π'], fontsize=22)
    ax.tick_params(direction='in', top=True, right=True, pad=8, labelsize=22)
    ax.legend(fontsize=20, frameon=False)


def plot_lut_transmission(ax, widths, transmissions, mono_w, mono_t):
    ax.plot(widths, transmissions, 'o-', linewidth=3, markersize=6,
            label='All', color=colors[0])
    ax.plot(mono_w, mono_t, 'o-', linewidth=3, markersize=6,
            label='Monotonic', color=colors[1])
    ax.axhline(y=0.7, color='gray', linestyle='--', alpha=0.5)
    ax.set_xlabel('Width (nm)', fontsize=26)
    ax.set_ylabel('Transmission', fontsize=26)
    ax.set_ylim(0, 1.05)
    ax.set_xticks([100, 200, 300])
    ax.set_yticks([0, 1])
    ax.set_yticklabels(['0', '1'], fontsize=22)
    ax.tick_params(direction='in', top=True, right=True, pad=8, labelsize=22)
    ax.legend(fontsize=20, frameon=False)


def plot_width_map(fig, ax, width_map_2d):
    im = ax.imshow(
        width_map_2d, cmap='viridis',
        extent=[-R_LENS / 1000, R_LENS / 1000, -R_LENS / 1000, R_LENS / 1000],
    )
    ax.set_xlabel(r'$x$ (μm)', fontsize=26)
    ax.set_ylabel(r'$y$ (μm)', fontsize=26)
    ax.set_xticks([-300, 0, 300])
    ax.set_yticks([-300, 0, 300])
    ax.tick_params(direction='in', top=True, right=True, labelsize=22, pad=12)
    divider = make_axes_locatable(ax)
    cax = divider.append_axes('right', size='5%', pad=0.08)
    cbar = fig.colorbar(im, cax=cax)
    cbar.set_label('Width (nm)', fontsize=24)
    cbar.ax.tick_params(labelsize=20)


def plot_focal_spot(fig, ax, focal_path):
    data = np.load(focal_path)
    Ic = data['Ic'] / data['Ic'].max()
    x_um = data['x_um']

    im = ax.imshow(
        Ic, cmap='hot',
        extent=[x_um[0], x_um[-1], x_um[0], x_um[-1]],
        origin='lower', vmin=0, vmax=1,
    )
    ax.set_xlabel(r'$x$ (μm)', fontsize=26)
    ax.set_ylabel(r'$y$ (μm)', fontsize=26)
    ax.set_xlim(-0.5, 0.5)
    ax.set_ylim(-0.5, 0.5)
    ax.set_xticks([-0.5, 0, 0.5])
    ax.set_yticks([-0.5, 0, 0.5])
    ax.tick_params(direction='in', top=True, right=True, labelsize=22, pad=12)
    divider = make_axes_locatable(ax)
    cax = divider.append_axes('right', size='5%', pad=0.08)
    cbar = fig.colorbar(im, cax=cax)
    cbar.set_ticks([0, 1])
    cbar.set_label('Normalized Intensity', fontsize=24)
    cbar.ax.tick_params(labelsize=20)


def plot_height_panel(ax, widths, phases, transmissions, H):
    # Shift phase data into [-2π, 2π] range
    mid = (phases.max() + phases.min()) / 2
    shift = 2 * np.pi * np.round(mid / (2 * np.pi))
    phases = phases - shift
    ax2 = ax.twinx()
    ax.plot(widths, phases, 'o-', linewidth=2.5, markersize=5,
            label='Phase', color=colors[0])
    ax2.plot(widths, transmissions, 'o-', linewidth=2.5, markersize=5,
             label='Trans.', color=colors[1])
    ax.set_xlabel('Width (nm)', fontsize=24)
    ax.set_ylabel('Phase (rad)', fontsize=24, color=colors[0])
    ax2.set_ylabel('Transmission', fontsize=24, color=colors[1])
    ax.set_title(f'$H$ = {H} nm', fontsize=24)
    ax.set_xticks([100, 200, 300])
    ax.set_yticks([-2 * np.pi, 0, 2 * np.pi])
    ax.set_yticklabels(['-2π', '0', '2π'], fontsize=20, color=colors[0])
    ax.tick_params(direction='in', top=True, right=False, pad=6, labelsize=20, colors=colors[0])
    ax2.tick_params(direction='in', labelsize=20, colors=colors[1])
    ax2.set_ylim(0, 1)
    ax2.set_yticks([0, 1])
    ax2.set_yticklabels(['0', '1'], fontsize=20, color=colors[1])


def main(
    lut_path=DEFAULT_LUT,
    lut_mono_path=DEFAULT_LUT_MONO,
    width_map_path=DEFAULT_WIDTH_MAP,
    focal_path=DEFAULT_FOCAL_SPOT,
    height_scan_path=DEFAULT_HEIGHT_SCAN,
    output_path=DEFAULT_OUTPUT,
):
    lut_full = np.load(lut_path)
    lut_mono = np.load(lut_mono_path)
    width_map_2d = np.load(width_map_path)
    height_data = np.load(height_scan_path, allow_pickle=True).item()

    widths = lut_full[:, 0]
    phases = lut_full[:, 1]
    transmissions = lut_full[:, 2]
    mono_w = lut_mono[:, 0]
    mono_p = lut_mono[:, 1]
    mono_t = lut_mono[:, 2]

    scan_widths = height_data['meta']['widths_nm']
    scans = height_data['scans']

    fig, axes = plt.subplots(3, 4, dpi=300, figsize=(28, 20))

    plot_lut_phase(axes[0, 0], widths, phases, mono_w, mono_p)
    add_panel_label(axes[0, 0], 'a')

    plot_lut_transmission(axes[0, 1], widths, transmissions, mono_w, mono_t)
    add_panel_label(axes[0, 1], 'b')

    plot_width_map(fig, axes[0, 2], width_map_2d)
    add_panel_label(axes[0, 2], 'c')

    plot_focal_spot(fig, axes[0, 3], focal_path)
    add_panel_label(axes[0, 3], 'd')

    for idx, scan in enumerate(scans):
        row = 1 + idx // 4
        col = idx % 4
        plot_height_panel(
            axes[row, col],
            scan_widths,
            scan['phases_unwrapped'],
            scan['transmissions'],
            scan['H_nm'],
        )
        if idx == 0:
            add_panel_label(axes[row, col], 'e', fontsize=28)

    plt.subplots_adjust(hspace=0.38, wspace=0.55)
    plt.savefig(output_path, dpi=300, bbox_inches='tight')
    plt.close()


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Plot metalens composite 3x4 figure')
    parser.add_argument('--lut', default=DEFAULT_LUT)
    parser.add_argument('--lut-mono', default=DEFAULT_LUT_MONO)
    parser.add_argument('--width-map', default=DEFAULT_WIDTH_MAP)
    parser.add_argument('--focal', default=DEFAULT_FOCAL_SPOT)
    parser.add_argument('--height-scan', default=DEFAULT_HEIGHT_SCAN)
    parser.add_argument('--output', default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    main(
        args.lut, args.lut_mono, args.width_map,
        args.focal, args.height_scan, args.output,
    )
