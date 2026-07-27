# -*- coding: utf-8 -*-
"""Multilayer triple-passband (35-layer) robustness analysis - Full analysis script"""

import numpy as np
import matplotlib.pyplot as plt
from TransferMatrix.TMM import NPC
import os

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
    """Compute transmission spectrum"""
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
    """Find peak transmission and center wavelength of the three passbands"""
    def find_peak_in_range(wl, T, r):
        m = (wl >= r[0]) & (wl <= r[1])
        pi = np.argmax(T[m])
        return wl[m][pi], T[m][pi]
    
    peaks = {}
    for name, r in [('554', (540,570)), ('604', (590,620)), ('633', (620,650))]:
        cw, pt = find_peak_in_range(wavelengths_nm, T, r)
        peaks[name] = {'center_wl': cw, 'peak_T': pt}
    return peaks

# Reference spectrum
T0 = calc_spectrum(opt_thicknesses)
peaks0 = find_passband_peaks(T0)

print("=" * 60)
print("Baseline triple-passband performance")
print("=" * 60)
for name in ['554','604','633']:
    p = peaks0[name]
    print(f"  {name}nm: center wavelength={p['center_wl']:.1f}nm, peak T={p['peak_T']*100:.2f}%")

plt.figure(figsize=(10,5))
plt.plot(wavelengths_nm, T0*100, 'b-', linewidth=2, label='Nominal')
plt.axhline(y=90, color='gray', linestyle='--', alpha=0.5)
plt.xlabel('Wavelength (nm)')
plt.ylabel('Transmission (%)')
plt.title('Nominal 35-layer Triple Passband Spectrum')
plt.grid(True, alpha=0.3)
plt.xlim(500, 700)
plt.legend()
plt.tight_layout()
plt.savefig(f'{output_dir}/nominal_spectrum.png', dpi=150)
plt.close()

# ===== 1. Thickness uniformity analysis =====
print("\n" + "=" * 60)
print("1. Thickness uniformity analysis")
print("=" * 60)

np.random.seed(42)
n_samples = 100
error_levels = [0.01, 0.02, 0.05]
stats = {}

for err_lvl in error_levels:
    peaks_list = {'554': {'center_wl':[], 'peak_T':[]},
                  '604': {'center_wl':[], 'peak_T':[]},
                  '633': {'center_wl':[], 'peak_T':[]}}
    
    plt.figure(figsize=(10,5))
    
    for i in range(n_samples):
        noise = 1 + np.random.uniform(-err_lvl, err_lvl, size=len(opt_thicknesses))
        th = opt_thicknesses * noise
        T = calc_spectrum(th)
        if i < 20:  # plot first 20 only
            plt.plot(wavelengths_nm, T*100, 'b-', alpha=0.1, linewidth=0.5)
        
        pks = find_passband_peaks(T)
        for name in ['554','604','633']:
            peaks_list[name]['center_wl'].append(pks[name]['center_wl'])
            peaks_list[name]['peak_T'].append(pks[name]['peak_T'])
    
    plt.plot(wavelengths_nm, T0*100, 'r-', linewidth=2, label='Nominal')
    plt.axhline(y=90, color='gray', linestyle='--', alpha=0.5)
    plt.xlabel('Wavelength (nm)')
    plt.ylabel('Transmission (%)')
    plt.title(f'Thickness Uniformity ±{err_lvl*100:.0f}% - {n_samples} Samples')
    plt.grid(True, alpha=0.3)
    plt.xlim(500, 700)
    plt.legend()
    plt.tight_layout()
    plt.savefig(f'{output_dir}/thickness_uniformity_{int(err_lvl*100)}pct.png', dpi=150)
    plt.close()
    
    stats[err_lvl] = {}
    print(f"\n  ±{err_lvl*100:.0f}% error analysis:")
    for name in ['554','604','633']:
        cw = np.array(peaks_list[name]['center_wl'])
        pt = np.array(peaks_list[name]['peak_T'])
        mu_cw, std_cw = np.mean(cw), np.std(cw)
        mu_pt, std_pt = np.mean(pt)*100, np.std(pt)*100
        stats[err_lvl][name] = {'cw_mean': mu_cw, 'cw_std': std_cw, 'pt_mean': mu_pt, 'pt_std': std_pt}
        print(f"    {name}nm: center wavelength={mu_cw:.2f}±{std_cw:.2f}nm, T={mu_pt:.2f}±{std_pt:.2f}%")

# ===== 2. Per-layer sensitivity analysis =====
print("\n" + "=" * 60)
print("2. Per-layer sensitivity analysis")
print("=" * 60)

layer_sensitivity = []
for i in range(35):
    for delta in [0.05, -0.05]:
        th = opt_thicknesses.copy()
        th[i] *= (1 + delta)
        T = calc_spectrum(th)
        pks = find_passband_peaks(T)
        max_delta_T = max(abs(pks[n]['peak_T'] - peaks0[n]['peak_T']) for n in ['554','604','633'])
        layer_sensitivity.append((i, delta, max_delta_T*100))

# Sort by sensitivity
layer_sensitivity.sort(key=lambda x: -x[2])
print("\n  Most sensitive layers Top 10:")
for i, (layer, delta, sens) in enumerate(layer_sensitivity[:10]):
    mat = 'H' if refractive_indices[layer] == n_H else 'L'
    print(f"    #{i+1} layer {layer+1:2d}({mat}): {delta*100:+.0f}% change → max ΔT {sens:.2f}%")

# Plot per-layer sensitivity (take the larger of +5% and -5%)
layer_max_sens = {}
for layer in range(35):
    pos = [s[2] for s in layer_sensitivity if s[0]==layer and s[1]==0.05]
    neg = [s[2] for s in layer_sensitivity if s[0]==layer and s[1]==-0.05]
    layer_max_sens[layer] = max(pos[0] if pos else 0, neg[0] if neg else 0)

layers_sorted = sorted(layer_max_sens.items(), key=lambda x: -x[1])
print(f"\n  Most sensitive Top 3 layers:")
for i in range(3):
    layer, sens = layers_sorted[i]
    mat = 'H' if refractive_indices[layer] == n_H else 'L'
    print(f"    layer {layer+1:2d}({mat}, {opt_thicknesses[layer]:.1f}nm): sensitivity={sens:.2f}%T")

plt.figure(figsize=(14,5))
layers_arr = np.arange(35)
sens_arr = [layer_max_sens[l] for l in layers_arr]
colors = ['red' if refractive_indices[l]==n_H else 'blue' for l in layers_arr]
plt.bar(layers_arr+1, sens_arr, color=colors, alpha=0.7)
plt.xlabel('Layer Number')
plt.ylabel('Max |ΔT| (%) for ±5% thickness change')
plt.title('Layer-by-Layer Sensitivity Analysis')
plt.grid(True, alpha=0.3, axis='y')
plt.tight_layout()
plt.savefig(f'{output_dir}/layer_sensitivity.png', dpi=150)
plt.close()

# ===== 3. Critical layer (thinnest layer) targeted analysis =====
print("\n" + "=" * 60)
print("3. Critical layer (thinnest layer) targeted analysis")
print("=" * 60)

# Find the thinnest layers
thin_layers_idx = np.argsort(opt_thicknesses)[:5]
print(f"\n  Thinnest 5 layers: {[(i+1, opt_thicknesses[i]) for i in thin_layers_idx]}")

# ±5nm scan for the 3 thinnest layers
scan_layers = thin_layers_idx[:3]
scan_range = np.arange(-5, 5.1, 0.5)

plt.figure(figsize=(12,8))
for idx, layer in enumerate(scan_layers):
    mat = 'H' if refractive_indices[layer] == n_H else 'L'
    plt.subplot(2,2,idx+1)
    cw_554, cw_604, cw_633 = [], [], []
    pt_554, pt_604, pt_633 = [], [], []
    
    for delta in scan_range:
        th = opt_thicknesses.copy()
        th[layer] += delta
        if th[layer] < 1: continue
        T = calc_spectrum(th)
        pks = find_passband_peaks(T)
        cw_554.append(pks['554']['center_wl'])
        pt_554.append(pks['554']['peak_T']*100)
        cw_604.append(pks['604']['center_wl'])
        pt_604.append(pks['604']['peak_T']*100)
        cw_633.append(pks['633']['center_wl'])
        pt_633.append(pks['633']['peak_T']*100)
    
    valid_d = scan_range[:len(cw_554)]
    plt.plot(valid_d, pt_554, 'g-o', markersize=3, label='554nm T')
    plt.plot(valid_d, pt_604, '-o', color='orange', markersize=3, label='604nm T')
    plt.plot(valid_d, pt_633, '-o', color='purple', markersize=3, label='633nm T')
    plt.axhline(y=90, color='gray', linestyle='--', alpha=0.5)
    plt.xlabel(f'Thickness deviation (nm)')
    plt.ylabel('Peak T (%)')
    plt.title(f'Layer {layer+1} ({mat}, {opt_thicknesses[layer]:.1f}nm)')
    plt.legend()
    plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig(f'{output_dir}/critical_layers_scan.png', dpi=150)
plt.close()

# ===== 4. Angular robustness analysis =====
print("\n" + "=" * 60)
print("4. Angular robustness analysis")
print("=" * 60)

angles = [0, 2, 5, 10]
plt.figure(figsize=(14,8))

for ai, angle in enumerate(angles):
    theta_rad = np.deg2rad(angle)
    
    # TE polarization
    T_te = calc_spectrum(opt_thicknesses, thetr=theta_rad, use_tm=False)
    # TM polarization
    T_tm = calc_spectrum(opt_thicknesses, thetr=theta_rad, use_tm=True)
    
    plt.subplot(2,2,ai+1)
    plt.plot(wavelengths_nm, T_te*100, 'b-', linewidth=1.5, label='TE')
    plt.plot(wavelengths_nm, T_tm*100, 'r--', linewidth=1.5, label='TM')
    plt.axhline(y=90, color='gray', linestyle='--', alpha=0.5)
    plt.xlabel('Wavelength (nm)')
    plt.ylabel('Transmission (%)')
    plt.title(f'Angle = {angle}°')
    plt.grid(True, alpha=0.3)
    plt.xlim(500, 700)
    if ai == 0: plt.legend()
    
    pks_te = find_passband_peaks(T_te)
    pks_tm = find_passband_peaks(T_tm)
    print(f"\n  {angle}° incidence:")
    for name in ['554','604','633']:
        shift_te = pks_te[name]['center_wl'] - peaks0[name]['center_wl']
        shift_tm = pks_tm[name]['center_wl'] - peaks0[name]['center_wl']
        print(f"    {name}nm: TE center={pks_te[name]['center_wl']:.1f}nm(shift {shift_te:.1f}nm, T={pks_te[name]['peak_T']*100:.1f}%), "
              f"TM center={pks_tm[name]['center_wl']:.1f}nm(shift {shift_tm:.1f}nm, T={pks_tm[name]['peak_T']*100:.1f}%)")

plt.tight_layout()
plt.savefig(f'{output_dir}/angle_robustness.png', dpi=150)
plt.close()

# ===== 5. Refractive index error analysis =====
print("\n" + "=" * 60)
print("5. Refractive index error analysis")
print("=" * 60)

n_H_variations = [2.33, 2.35, 2.37]
n_L_variations = [1.36, 1.38, 1.40]

plt.figure(figsize=(14,8))

# n_H variation (n_L fixed)
plt.subplot(2,2,1)
for nH in n_H_variations:
    T = calc_spectrum(opt_thicknesses, n_H_local=nH)
    plt.plot(wavelengths_nm, T*100, linewidth=1.5, label=f'n_H={nH}')
plt.axhline(y=90, color='gray', linestyle='--', alpha=0.5)
plt.xlabel('Wavelength (nm)')
plt.ylabel('Transmission (%)')
plt.title('n_H Variation (n_L=1.38)')
plt.grid(True, alpha=0.3)
plt.xlim(500, 700)
plt.legend()

# n_L variation (n_H fixed)
plt.subplot(2,2,2)
for nL in n_L_variations:
    T = calc_spectrum(opt_thicknesses, n_L_local=nL)
    plt.plot(wavelengths_nm, T*100, linewidth=1.5, label=f'n_L={nL}')
plt.axhline(y=90, color='gray', linestyle='--', alpha=0.5)
plt.xlabel('Wavelength (nm)')
plt.ylabel('Transmission (%)')
plt.title('n_L Variation (n_H=2.35)')
plt.grid(True, alpha=0.3)
plt.xlim(500, 700)
plt.legend()

# Combined worst-case
plt.subplot(2,2,3)
cases = [('nH=2.33,nL=1.36', 2.33, 1.36), ('nH=2.37,nL=1.40', 2.37, 1.40),
        ('nH=2.33,nL=1.40', 2.33, 1.40), ('nH=2.37,nL=1.36', 2.37, 1.36)]
for label, nHv, nLv in cases:
    T = calc_spectrum(opt_thicknesses, n_H_local=nHv, n_L_local=nLv)
    plt.plot(wavelengths_nm, T*100, linewidth=1.5, label=label)
plt.axhline(y=90, color='gray', linestyle='--', alpha=0.5)
plt.xlabel('Wavelength (nm)')
plt.ylabel('Transmission (%)')
plt.title('Combined n_H & n_L Worst-Case')
plt.grid(True, alpha=0.3)
plt.xlim(500, 700)
plt.legend()

# Statistics table
plt.subplot(2,2,4)
plt.axis('off')
data_lines = [['Case', '554nm T', '604nm T', '633nm T']]
for label, nHv, nLv in [('Nominal', 2.35, 1.38)] + cases:
    T = calc_spectrum(opt_thicknesses, n_H_local=nHv, n_L_local=nLv)
    pks = find_passband_peaks(T)
    data_lines.append([label, f'{pks["554"]["peak_T"]*100:.1f}%', 
                       f'{pks["604"]["peak_T"]*100:.1f}%', f'{pks["633"]["peak_T"]*100:.1f}%'])

col_lbls = data_lines[0]
cell_text = data_lines[1:]
plt.table(cellText=cell_text, colLabels=col_lbls, loc='center', cellLoc='center')
plt.title('Refractive Index Error Impact on Peak T')

plt.tight_layout()
plt.savefig(f'{output_dir}/refractive_index_robustness.png', dpi=150)
plt.close()

print("\n  Impact of refractive index variation on peak T:")
for label, nHv, nLv in [('Baseline', 2.35, 1.38)] + cases:
    T = calc_spectrum(opt_thicknesses, n_H_local=nHv, n_L_local=nLv)
    pks = find_passband_peaks(T)
    print(f"  {label}: 554nm={pks['554']['peak_T']*100:.1f}%, 604nm={pks['604']['peak_T']*100:.1f}%, 633nm={pks['633']['peak_T']*100:.1f}%")

# ===== Summary statistics =====
print("\n" + "=" * 60)
print("Summary statistics")
print("=" * 60)

with open(f'{output_dir}/summary_statistics.txt', 'w') as f:
    f.write("Robustness analysis summary statistics\n")
    f.write("="*60 + "\n\n")
    
    f.write("1. Baseline performance\n")
    for name in ['554','604','633']:
        p = peaks0[name]
        f.write(f"  {name}nm: center wavelength={p['center_wl']:.1f}nm, peak T={p['peak_T']*100:.2f}%\n")
    
    f.write("\n2. Thickness uniformity statistics (mean ± std)\n")
    for err_lvl in error_levels:
        f.write(f"\n  ±{err_lvl*100:.0f}%:\n")
        for name in ['554','604','633']:
            s = stats[err_lvl][name]
            f.write(f"    {name}nm: center wavelength={s['cw_mean']:.2f}±{s['cw_std']:.2f}nm, T={s['pt_mean']:.2f}±{s['pt_std']:.2f}%\n")
    
    f.write("\n3. Per-layer sensitivity Top 3\n")
    for i in range(3):
        layer, sens = layers_sorted[i]
        mat = 'H' if refractive_indices[layer]==n_H else 'L'
        f.write(f"  layer {layer+1:2d}({mat}, {opt_thicknesses[layer]:.1f}nm): sensitivity={sens:.2f}%\n")
    
    f.write("\n4. Angular stability (TE polarization at 10°)\n")
    T_10deg = calc_spectrum(opt_thicknesses, thetr=np.deg2rad(10), use_tm=False)
    pks_10 = find_passband_peaks(T_10deg)
    for name in ['554','604','633']:
        shift = pks_10[name]['center_wl'] - peaks0[name]['center_wl']
        f.write(f"  {name}nm: shift {shift:.1f}nm, T={pks_10[name]['peak_T']*100:.1f}%\n")
    
    f.write("\n5. Refractive index error worst case\n")
    _, _, worst_case = cases[-1]
    for label, nHv, nLv in cases:
        T = calc_spectrum(opt_thicknesses, n_H_local=nHv, n_L_local=nLv)
        pks = find_passband_peaks(T)
        max_drop = max(peaks0[n]['peak_T'] - pks[n]['peak_T'] for n in ['554','604','633'])
        f.write(f"  {label}: max T drop={max_drop*100:.2f}%\n")

# ===== Robustness score =====
print("\n" + "=" * 60)
print("Robustness score")
print("=" * 60)

# 1. Thickness error (40 pts): ±2% error with passband center drift ≤±1nm scores full marks
score_thickness = 0
for err_lvl in [0.02]:
    for name in ['554','604','633']:
        drift = stats[err_lvl][name]['cw_std']
        if drift <= 1.0:
            score_thickness += 40/3
        elif drift <= 2.0:
            score_thickness += (40/3) * (1 - (drift-1)/1)
score_thickness = min(40, score_thickness)

# 2. Sensitivity (25 pts): most sensitive layer with ≤5% change causes T change <5% scores full marks
top_sens = layers_sorted[0][1]
if top_sens < 5:
    score_sensitivity = 25
elif top_sens < 10:
    score_sensitivity = 25 * (1 - (top_sens-5)/5)
else:
    score_sensitivity = 0

# 3. Angular stability (20 pts): passband drift ≤±2nm within 5° scores full marks
T_5deg = calc_spectrum(opt_thicknesses, thetr=np.deg2rad(5), use_tm=False)
pks_5 = find_passband_peaks(T_5deg)
max_shift_5 = max(abs(pks_5[n]['center_wl'] - peaks0[n]['center_wl']) for n in ['554','604','633'])
if max_shift_5 <= 2:
    score_angle = 20
elif max_shift_5 <= 5:
    score_angle = 20 * (1 - (max_shift_5-2)/3)
else:
    score_angle = 0

# 4. Refractive index stability (15 pts): T change <3% under ±0.02 refractive index change scores full marks
_, nH_low, nL_low = cases[2]  # nH=2.33,nL=1.40
T_worst = calc_spectrum(opt_thicknesses, n_H_local=nH_low, n_L_local=nL_low)
pks_worst = find_passband_peaks(T_worst)
max_T_drop = max(peaks0[n]['peak_T'] - pks_worst[n]['peak_T'] for n in ['554','604','633'])
if max_T_drop < 0.03:
    score_refr = 15
elif max_T_drop < 0.08:
    score_refr = 15 * (1 - (max_T_drop-0.03)/0.05)
else:
    score_refr = 0

total_score = score_thickness + score_sensitivity + score_angle + score_refr

print(f"\n  1. Thickness error (40 pts): {score_thickness:.1f}/40")
print(f"  2. Sensitivity (25 pts): {score_sensitivity:.1f}/25")
print(f"  3. Angular stability (20 pts): {score_angle:.1f}/20")
print(f"  4. Refractive index stability (15 pts): {score_refr:.1f}/15")
print(f"  ──────────────────────────")
print(f"  Total score: {total_score:.1f}/100")

with open(f'{output_dir}/summary_statistics.txt', 'a') as f:
    f.write("\n\nRobustness score\n")
    f.write("="*60 + "\n")
    f.write(f"  1. Thickness error (40 pts): {score_thickness:.1f}/40\n")
    f.write(f"  2. Sensitivity (25 pts): {score_sensitivity:.1f}/25\n")
    f.write(f"  3. Angular stability (20 pts): {score_angle:.1f}/20\n")
    f.write(f"  4. Refractive index stability (15 pts): {score_refr:.1f}/15\n")
    f.write(f"  ──────────────────────────\n")
    f.write(f"  Total score: {total_score:.1f}/100\n")

print(f"\nStatistics saved to: {output_dir}/summary_statistics.txt")
print("All analysis figures saved to Leader_A/robust/ directory")
