# -*- coding: utf-8 -*-
"""Export all robustness analysis raw data to CSV files for user-generated plots"""

import numpy as np
import csv
import os
from TransferMatrix.TMM import NPC

c = 299792458
n_H = 2.35
n_L = 1.38
n_sub = 1.52
n_inc = 1.0

# Optimal 35-layer structure thicknesses
opt_thicknesses = np.array([
    140.21, 127.62, 71.77, 98.00, 184.81, 123.09,
    107.64, 82.05, 95.80, 84.45, 153.84, 56.19,
    64.93, 68.39, 229.22, 36.62, 73.51, 50.29,
    143.86, 108.78, 113.66, 170.55, 25.77, 97.05,
    73.78, 88.46, 24.89, 187.10, 97.60, 110.91,
    115.05, 176.89, 86.70, 120.21, 120.84
])

refractive_indices = np.array([
    n_H, n_L, n_H, n_L, n_H, n_L,
    n_H, n_L, n_H, n_L, n_H, n_L,
    n_H, n_L, n_H, n_L, n_H, n_L,
    n_H, n_L, n_H, n_L, n_H, n_L,
    n_H, n_L, n_H, n_L, n_H, n_L,
    n_H, n_L, n_H, n_L, n_H
])

output_dir = 'Leader_A/robust'
wavelengths_nm = np.arange(500, 700.1, 0.5)

def calc_spectrum(thicknesses, thetr=0.0, n_H_local=None, n_L_local=None, use_tm=False):
    nH = n_H_local if n_H_local is not None else n_H
    nL = n_L_local if n_L_local is not None else n_L
    ri = np.where(refractive_indices == n_H, nH, nL)
    layers = [[ri[i], thicknesses[i]*1e-9] for i in range(len(thicknesses))]
    T = []
    for wl_nm in wavelengths_nm:
        wl_m = wl_nm * 1e-9
        w = 2 * np.pi * c / wl_m
        pc = NPC(w, thetr, n_inc=n_inc, n_sub=n_sub)
        if use_tm:
            T.append(pc.GetT_TM(layers))
        else:
            T.append(pc.GetT_TE(layers))
    return np.array(T)

def find_passband_peaks(T):
    def find_peak_in_range(wl, T, r):
        m = (wl >= r[0]) & (wl <= r[1])
        pi = np.argmax(T[m])
        return wl[m][pi], T[m][pi]
    peaks = {}
    for name, r in [('554',(540,570)), ('604',(590,620)), ('633',(620,650))]:
        cw, pt = find_peak_in_range(wavelengths_nm, T, r)
        peaks[name] = {'center_wl': cw, 'peak_T': pt}
    return peaks

# Reference spectrum
T0 = calc_spectrum(opt_thicknesses)

# ============================================================
# 1. Nominal transmission spectrum data
# ============================================================
with open(f'{output_dir}/raw_nominal_spectrum.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['wavelength_nm', 'transmission_pct'])
    for i, wl in enumerate(wavelengths_nm):
        writer.writerow([f'{wl:.1f}', f'{T0[i]*100:.4f}'])

# ============================================================
# 2. Thickness uniformity - full data for all 100 samples
# ============================================================
np.random.seed(42)
n_samples = 100
error_levels = [0.01, 0.02, 0.05]

for err_lvl in error_levels:
    with open(f'{output_dir}/raw_thickness_uniformity_{int(err_lvl*100)}pct.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['sample_id', 'wavelength_nm', 'transmission_pct'])
        for i in range(n_samples):
            noise = 1 + np.random.uniform(-err_lvl, err_lvl, size=len(opt_thicknesses))
            th = opt_thicknesses * noise
            T = calc_spectrum(th)
            for j, wl in enumerate(wavelengths_nm):
                writer.writerow([i+1, f'{wl:.1f}', f'{T[j]*100:.4f}'])

# ============================================================
# 3. Thickness uniformity - summary statistics (peak data per sample)
# ============================================================
np.random.seed(42)
for err_lvl in error_levels:
    with open(f'{output_dir}/raw_thickness_stats_{int(err_lvl*100)}pct.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['sample_id', '554_center_nm', '554_T_pct', '604_center_nm', '604_T_pct', '633_center_nm', '633_T_pct'])
        for i in range(n_samples):
            noise = 1 + np.random.uniform(-err_lvl, err_lvl, size=len(opt_thicknesses))
            th = opt_thicknesses * noise
            T = calc_spectrum(th)
            pks = find_passband_peaks(T)
            writer.writerow([i+1,
                f'{pks["554"]["center_wl"]:.2f}', f'{pks["554"]["peak_T"]*100:.2f}',
                f'{pks["604"]["center_wl"]:.2f}', f'{pks["604"]["peak_T"]*100:.2f}',
                f'{pks["633"]["center_wl"]:.2f}', f'{pks["633"]["peak_T"]*100:.2f}'
            ])

# ============================================================
# 4. Per-layer sensitivity - ±5% data per layer
# ============================================================
with open(f'{output_dir}/raw_layer_sensitivity.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['layer_no', 'material', 'nominal_thickness_nm', 'delta',
                     '554_T_pct', '604_T_pct', '633_T_pct',
                     '554_center_nm', '604_center_nm', '633_center_nm'])
    for i in range(35):
        mat = 'H' if refractive_indices[i] == n_H else 'L'
        for delta in [0.05, -0.05]:
            th = opt_thicknesses.copy()
            th[i] *= (1 + delta)
            T = calc_spectrum(th)
            pks = find_passband_peaks(T)
            writer.writerow([i+1, mat, f'{opt_thicknesses[i]:.1f}', f'{delta*100:+.0f}%',
                f'{pks["554"]["peak_T"]*100:.2f}', f'{pks["604"]["peak_T"]*100:.2f}', f'{pks["633"]["peak_T"]*100:.2f}',
                f'{pks["554"]["center_wl"]:.1f}', f'{pks["604"]["center_wl"]:.1f}', f'{pks["633"]["center_wl"]:.1f}'
            ])

# ============================================================
# 5. Critical layer scan - thickness scan of the 3 thinnest layers
# ============================================================
thin_layers_idx = np.argsort(opt_thicknesses)[:3]
scan_range = np.arange(-5, 5.1, 0.5)

for layer in thin_layers_idx:
    mat = 'H' if refractive_indices[layer] == n_H else 'L'
    with open(f'{output_dir}/raw_critical_layer_{layer+1}_{mat}_{opt_thicknesses[layer]:.0f}nm.csv', 'w', newline='') as f:
        writer = csv.writer(f)
        writer.writerow(['thickness_delta_nm', '554_T_pct', '604_T_pct', '633_T_pct',
                         '554_center_nm', '604_center_nm', '633_center_nm'])
        for delta in scan_range:
            th = opt_thicknesses.copy()
            th[layer] += delta
            if th[layer] < 1: continue
            T = calc_spectrum(th)
            pks = find_passband_peaks(T)
            writer.writerow([f'{delta:.1f}',
                f'{pks["554"]["peak_T"]*100:.2f}', f'{pks["604"]["peak_T"]*100:.2f}', f'{pks["633"]["peak_T"]*100:.2f}',
                f'{pks["554"]["center_wl"]:.1f}', f'{pks["604"]["center_wl"]:.1f}', f'{pks["633"]["center_wl"]:.1f}'
            ])

# ============================================================
# 6. Angular robustness - full spectra for each angle + polarization
# ============================================================
angles = [0, 2, 5, 10]
with open(f'{output_dir}/raw_angle_robustness.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    header = ['wavelength_nm']
    for angle in angles:
        header.append(f'{angle}deg_TE_T_pct')
        header.append(f'{angle}deg_TM_T_pct')
    writer.writerow(header)
    
    data_by_wl = {i: [f'{wl:.1f}'] for i, wl in enumerate(wavelengths_nm)}
    for angle in angles:
        theta_rad = np.deg2rad(angle)
        T_te = calc_spectrum(opt_thicknesses, thetr=theta_rad, use_tm=False)
        T_tm = calc_spectrum(opt_thicknesses, thetr=theta_rad, use_tm=True)
        for i in range(len(wavelengths_nm)):
            data_by_wl[i].append(f'{T_te[i]*100:.4f}')
            data_by_wl[i].append(f'{T_tm[i]*100:.4f}')
    
    for i in range(len(wavelengths_nm)):
        writer.writerow(data_by_wl[i])

# ============================================================
# 7. Refractive index error - full spectra for each index combination
# ============================================================
n_H_variations = [2.33, 2.35, 2.37]
n_L_variations = [1.36, 1.38, 1.40]
cases = [('nH=2.33,nL=1.36', 2.33, 1.36), ('nH=2.37,nL=1.40', 2.37, 1.40),
         ('nH=2.33,nL=1.40', 2.33, 1.40), ('nH=2.37,nL=1.36', 2.37, 1.36)]

with open(f'{output_dir}/raw_refractive_index_robustness.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    header = ['wavelength_nm', 'nominal_T_pct']
    for label, _, _ in cases:
        header.append(f'{label}_T_pct')
    writer.writerow(header)
    
    all_T = {}
    for label, nHv, nLv in cases:
        all_T[label] = calc_spectrum(opt_thicknesses, n_H_local=nHv, n_L_local=nLv)
    
    for i, wl in enumerate(wavelengths_nm):
        row = [f'{wl:.1f}', f'{T0[i]*100:.4f}']
        for label, _, _ in cases:
            row.append(f'{all_T[label][i]*100:.4f}')
        writer.writerow(row)

# ============================================================
# 8. Refractive index error - peak statistics
# ============================================================
with open(f'{output_dir}/raw_refractive_index_peak_stats.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['case', '554_T_pct', '604_T_pct', '633_T_pct',
                     '554_center_nm', '604_center_nm', '633_center_nm'])
    
    # Baseline
    pks0 = find_passband_peaks(T0)
    writer.writerow(['nominal_nH=2.35_nL=1.38',
        f'{pks0["554"]["peak_T"]*100:.2f}', f'{pks0["604"]["peak_T"]*100:.2f}', f'{pks0["633"]["peak_T"]*100:.2f}',
        f'{pks0["554"]["center_wl"]:.1f}', f'{pks0["604"]["center_wl"]:.1f}', f'{pks0["633"]["center_wl"]:.1f}'
    ])
    
    for label, nHv, nLv in cases:
        T = calc_spectrum(opt_thicknesses, n_H_local=nHv, n_L_local=nLv)
        pks = find_passband_peaks(T)
        writer.writerow([label,
            f'{pks["554"]["peak_T"]*100:.2f}', f'{pks["604"]["peak_T"]*100:.2f}', f'{pks["633"]["peak_T"]*100:.2f}',
            f'{pks["554"]["center_wl"]:.1f}', f'{pks["604"]["center_wl"]:.1f}', f'{pks["633"]["center_wl"]:.1f}'
        ])

# ============================================================
# 9. Structure parameter summary
# ============================================================
with open(f'{output_dir}/raw_structure_parameters.csv', 'w', newline='') as f:
    writer = csv.writer(f)
    writer.writerow(['layer_no', 'material', 'refractive_index', 'thickness_nm'])
    for i in range(35):
        mat = 'H' if refractive_indices[i] == n_H else 'L'
        writer.writerow([i+1, mat, f'{refractive_indices[i]:.2f}', f'{opt_thicknesses[i]:.2f}'])

print("All raw data exported to Leader_A/robust/ directory:")
print("  1. raw_nominal_spectrum.csv - Nominal transmission spectrum")
print("  2. raw_thickness_uniformity_1pct/2pct/5pct.csv - Thickness uniformity full data (100 samples × wavelength)")
print("  3. raw_thickness_stats_1pct/2pct/5pct.csv - Thickness uniformity peak statistics per sample")
print("  4. raw_layer_sensitivity.csv - Per-layer sensitivity data")
print("  5. raw_critical_layer_*.csv - Thinnest layer scan data")
print("  6. raw_angle_robustness.csv - Angular robustness data")
print("  7. raw_refractive_index_robustness.csv - Refractive index error full spectra")
print("  8. raw_refractive_index_peak_stats.csv - Refractive index error peak statistics")
print("  9. raw_structure_parameters.csv - Structure parameter summary")
