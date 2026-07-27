# -*- coding: utf-8 -*-
"""
Bandwidth response analysis — TM-polarized reflection-type anomalous deflector at 1550 nm.
Wavelength scan: 1500 nm - 1600 nm, including Si and SiO2 material dispersion.
"""
import sys, os
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

plt.rcParams['font.family'] = 'Times New Roman'
plt.rcParams['axes.unicode_minus'] = False

EM_TOOLS_DIR = os.getenv("EM_TOOLS_DIR")
sys.path.append(EM_TOOLS_DIR)

from RCWA_lib.RCWA import RCWA
from RCWA_lib.RCWALayer import HomogeneousLayer, InHomogeneousLayer


# Optimal design parameters (fixed geometry)
w1_opt, w2_opt, w3_opt, w4_opt = 318.25491786, 236.27135631, 110.93280285, 309.79090702
h_opt = 521.41025821
t_opt = 1160.01076813

# DBR physical thickness (fixed, designed for 1550 nm)
d_Si_DBR = 111.38    # nm (lambda/4 at 1550 nm)
d_SiO2_DBR = 268.35  # nm
n_pairs_DBR = 8

# Period and pillar positions
P = 1600.0
centers = [-600.0, -200.0, 200.0, 600.0]
n_harmonics = 20

# Material dispersion data (for interpolation)
wl_data = np.array([1500, 1510, 1520, 1530, 1540, 1550, 1560, 1570, 1580, 1590, 1600])
n_Si_data = np.array([3.4835, 3.4829, 3.4823, 3.4817, 3.4810, 3.4792, 3.4785, 3.4778, 3.4770, 3.4762, 3.4753])
n_SiO2_data = np.array([1.4446, 1.4445, 1.4444, 1.4443, 1.4441, 1.4440, 1.4439, 1.4437, 1.4436, 1.4435, 1.4434])

def get_n_Si(wl):
    """Linear interpolation to obtain Si refractive index at a given wavelength."""
    return np.interp(wl, wl_data, n_Si_data)

def get_n_SiO2(wl):
    """Linear interpolation to obtain SiO2 refractive index at a given wavelength."""
    return np.interp(wl, wl_data, n_SiO2_data)

def run_rcwa(wl, w1, w2, w3, w4, h, t):
    """Run RCWA simulation and return diffraction efficiencies for each order."""
    n_Si_val = get_n_Si(wl)
    n_SiO2_val = get_n_SiO2(wl)
    n_air = 1.0
    
    # Recalculate DBR thickness as lambda/4 optical thickness (based on current wavelength)
    d_Si = wl / (4.0 * n_Si_val)
    d_SiO2 = wl / (4.0 * n_SiO2_val)
    
    widths = [w1, w2, w3, w4]
    
    C = HomogeneousLayer(n_air**2, 1, 0)
    pillar_params = []
    for w, cx in zip(widths, centers):
        pillar_params.append([n_Si_val**2, w, P, cx, 0])
    G = InHomogeneousLayer(h, n_air**2, pillar_params)
    Spacer = HomogeneousLayer(n_SiO2_val**2, 1, t)
    DBR_layers = []
    for _ in range(n_pairs_DBR):
        DBR_layers.append(HomogeneousLayer(n_Si_val**2, 1, d_Si))
        DBR_layers.append(HomogeneousLayer(n_SiO2_val**2, 1, d_SiO2))
    S = HomogeneousLayer(n_Si_val**2, 1, 0)
    
    m = RCWA(P, P, n_harmonics, 0)
    m.addLayer(C)
    m.addLayer(G)
    m.addLayer(Spacer)
    for layer in DBR_layers:
        m.addLayer(layer)
    m.addLayer(S)
    m.solve(wl, 0, 0)
    
    results = {}
    for ox in [-3, -2, -1, 0, 1, 2, 3]:
        Rps, Rpp, _, _ = m.Coeffs(ox, 0, False)
        results[ox] = abs(Rpp)**2 + abs(Rps)**2
    
    return results

# ==================== Main scan ====================
save_dir = os.path.dirname(os.path.abspath(__file__))
wavelengths = np.linspace(1500, 1600, 200)

print("=" * 70)
print("Bandwidth response analysis: 1500 nm - 1600 nm wavelength scan")
print("=" * 70)
print(f"{'WL(nm)':<12} {'n_Si':<10} {'n_SiO2':<10} {'eta_+1':<14} {'eta_0':<14} {'eta_-1':<14} {'eta_+2':<14} {'eta_-2':<14}")
print("-" * 70)

results = {'+1': [], '0': [], '-1': [], '+2': [], '-2': [], 'total': []}
n_si_list = []
n_sio2_list = []

for wl in wavelengths:
    res = run_rcwa(wl, w1_opt, w2_opt, w3_opt, w4_opt, h_opt, t_opt)
    n_si = get_n_Si(wl)
    n_sio2 = get_n_SiO2(wl)
    n_si_list.append(n_si)
    n_sio2_list.append(n_sio2)
    
    results['+1'].append(res[1])
    results['0'].append(res[0])
    results['-1'].append(res[-1])
    results['+2'].append(res[2])
    results['-2'].append(res[-2])
    results['total'].append(sum(res[ox] for ox in [-3, -2, -1, 0, 1, 2, 3]))
    
    print(f"{wl:<8.0f}    {n_si:<10.4f} {n_sio2:<10.4f} "
          f"{res[1]*100:<10.4f}%  {res[0]*100:<10.4f}%  {res[-1]*100:<10.4f}%  "
          f"{res[2]*100:<10.4f}%  {res[-2]*100:<10.4f}%")

print("-" * 70)

# ==================== Save CSV ====================
csv_path = os.path.join(save_dir, "bandwidth_scan.csv")
with open(csv_path, "w", encoding="utf-8") as f:
    f.write("wavelength_nm,n_Si,n_SiO2,eta_+1,eta_0,eta_-1,eta_+2,eta_-2,eta_total\n")
    for i, wl in enumerate(wavelengths):
        f.write(f"{wl:.5f},{n_si_list[i]:.6f},{n_sio2_list[i]:.6f},"
                f"{results['+1'][i]:.8f},{results['0'][i]:.8f},{results['-1'][i]:.8f},"
                f"{results['+2'][i]:.8f},{results['-2'][i]:.8f},{results['total'][i]:.8f}\n")
print(f"Data saved: {csv_path}")

# ==================== Bandwidth analysis ====================
print("\n" + "=" * 70)
print("Bandwidth Analysis Report")
print("=" * 70)

eta_p1_arr = np.array(results['+1'])

# Bandwidth with efficiency > 90%
mask_90 = eta_p1_arr >= 0.90
if np.any(mask_90):
    wl_90_start = wavelengths[mask_90][0]
    wl_90_end = wavelengths[mask_90][-1]
    bw_90 = wl_90_end - wl_90_start
    print(f"  Eff > 90%: {wl_90_start:.0f} - {wl_90_end:.0f} nm (bandwidth {bw_90:.0f} nm)")
else:
    print("  Eff > 90%: no wavelengths meet the criterion")

# Bandwidth with efficiency > 95%
mask_95 = eta_p1_arr >= 0.95
if np.any(mask_95):
    wl_95_start = wavelengths[mask_95][0]
    wl_95_end = wavelengths[mask_95][-1]
    bw_95 = wl_95_end - wl_95_start
    print(f"  Eff > 95%: {wl_95_start:.0f} - {wl_95_end:.0f} nm (bandwidth {bw_95:.0f} nm)")
else:
    print("  Eff > 95%: no wavelengths meet the criterion")

# Bandwidth with efficiency > 98%
mask_98 = eta_p1_arr >= 0.98
if np.any(mask_98):
    wl_98_start = wavelengths[mask_98][0]
    wl_98_end = wavelengths[mask_98][-1]
    bw_98 = wl_98_end - wl_98_start
    print(f"  Eff > 98%: {wl_98_start:.0f} - {wl_98_end:.0f} nm (bandwidth {bw_98:.0f} nm)")
else:
    print("  Eff > 98%: no wavelengths meet the criterion")

# Central wavelength +/-30 nm (1520-1580 nm)
mask_cwl = (wavelengths >= 1520) & (wavelengths <= 1580)
cwl_eff = eta_p1_arr[mask_cwl]
cwl_wls = wavelengths[mask_cwl]
if len(cwl_eff) > 0:
    print(f"\n  Performance over central wavelength +/-30 nm (1520-1580 nm):")
    print(f"    Min efficiency: {np.min(cwl_eff)*100:.2f}% @ {cwl_wls[np.argmin(cwl_eff)]:.0f} nm")
    print(f"    Max efficiency: {np.max(cwl_eff)*100:.2f}% @ {cwl_wls[np.argmax(cwl_eff)]:.0f} nm")
    print(f"    Mean efficiency: {np.mean(cwl_eff)*100:.2f}%")

# Identify energy redistribution when efficiency drops
print(f"\n  Physical mechanism of efficiency drop:")
for i, wl in enumerate(wavelengths):
    if results['+1'][i] < 0.90:
        # Determine the dominant parasitic diffraction order
        losses = {k: results[k][i] for k in ['0', '-1', '+2', '-2']}
        main_loss = max(losses, key=losses.get)
        print(f"    @ {wl:.0f}nm: +1st={results['+1'][i]*100:.1f}%, "
              f"main energy goes to {main_loss} order ({results[main_loss][i]*100:.1f}%)")
        break  # Only analyze the first point that falls below threshold

# Verify nominal performance at 1550 nm
idx_1550 = np.where(wavelengths == 1550)[0]
if len(idx_1550) > 0:
    print(f"\n  Nominal performance at 1550 nm: +1st={results['+1'][idx_1550[0]]*100:.4f}%")
    print(f"    0th={results['0'][idx_1550[0]]*100:.4f}%, -1st={results['-1'][idx_1550[0]]*100:.4f}%")

# ==================== Plotting ====================
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10), gridspec_kw={'height_ratios': [3, 1]})

# Upper subplot: diffraction efficiency
ax1.plot(wavelengths, np.array(results['+1'])*100, 'o-', color='#E74C3C', linewidth=2, markersize=5, label='+1 order')
ax1.plot(wavelengths, np.array(results['0'])*100, 's--', color='#2E86C1', linewidth=2, markersize=5, label='0 order')
ax1.plot(wavelengths, np.array(results['-1'])*100, 'd--', color='#27AE60', linewidth=2, markersize=5, label='-1 order')
ax1.plot(wavelengths, np.array(results['+2'])*100, '^:', color='#F39C12', linewidth=1.5, markersize=4, label='+2 order')
ax1.plot(wavelengths, np.array(results['-2'])*100, 'v:', color='#8E44AD', linewidth=1.5, markersize=4, label='-2 order')
ax1.plot(wavelengths, np.array(results['total'])*100, '-', color='gray', linewidth=1, alpha=0.5, label='Total reflected')

# Mark threshold lines
ax1.axhline(y=95, color='gray', linestyle=':', alpha=0.7, linewidth=1)
ax1.text(1500, 96, '95%', fontsize=9, color='gray')
ax1.axhline(y=90, color='gray', linestyle=':', alpha=0.5, linewidth=1)
ax1.text(1500, 91, '90%', fontsize=9, color='gray')

# Mark 1550 nm
ax1.axvline(x=1550, color='black', linestyle='-', alpha=0.3, linewidth=1)
ax1.text(1552, 5, '1550nm', fontsize=9, rotation=90, color='black', alpha=0.5)

# Highlight bandwidth region
if np.any(mask_95):
    ax1.axvspan(wl_95_start, wl_95_end, alpha=0.08, color='green', label=f'95% band ({bw_95}nm)')

ax1.set_xlabel('Wavelength (nm)')
ax1.set_ylabel('Diffraction efficiency (%)')
ax1.set_title('Bandwidth Response: TM-polarized Anomalous Reflector at 1550nm design')
ax1.legend(loc='upper left', ncol=2, fontsize=9)
ax1.set_xlim(1495, 1605)
ax1.set_ylim(-2, 104)
ax1.grid(True, alpha=0.3)

# Lower subplot: material refractive index dispersion
ax2_1 = ax2
ax2_2 = ax2.twinx()
ax2_1.plot(wavelengths, n_si_list, 'o-', color='#E74C3C', linewidth=2, markersize=4, label='n_Si')
ax2_2.plot(wavelengths, n_sio2_list, 's-', color='#2E86C1', linewidth=2, markersize=4, label='n_SiO₂')
ax2_1.set_xlabel('Wavelength (nm)')
ax2_1.set_ylabel('Refractive index of Si', color='#E74C3C')
ax2_2.set_ylabel('Refractive index of SiO₂', color='#2E86C1')
ax2_1.set_title('Material Dispersion Used in Simulation')
lines1, labels1 = ax2_1.get_legend_handles_labels()
lines2, labels2 = ax2_2.get_legend_handles_labels()
ax2_1.legend(lines1 + lines2, labels1 + labels2, loc='upper left', fontsize=9)
ax2_1.set_xlim(1495, 1605)
ax2_1.grid(True, alpha=0.3)

fig.tight_layout()
fig.savefig(os.path.join(save_dir, "bandwidth_response.png"), dpi=150)
plt.close(fig)
print(f"Figure saved: bandwidth_response.png")

# ==================== Fine scan near 1550 nm ====================
print("\n" + "=" * 70)
print("Fine scan: 1530 nm - 1570 nm (2 nm step)")
print("=" * 70)

fine_wls = np.arange(1530, 1575, 2)
fine_results = {'+1': [], '0': [], '-1': []}

for wl in fine_wls:
    res = run_rcwa(wl, w1_opt, w2_opt, w3_opt, w4_opt, h_opt, t_opt)
    fine_results['+1'].append(res[1])
    fine_results['0'].append(res[0])
    fine_results['-1'].append(res[-1])

# Save fine scan data
csv_fine_path = os.path.join(save_dir, "bandwidth_fine_scan.csv")
with open(csv_fine_path, "w", encoding="utf-8") as f:
    f.write("wavelength_nm,eta_+1,eta_0,eta_-1\n")
    for i, wl in enumerate(fine_wls):
        f.write(f"{wl:.0f},{fine_results['+1'][i]:.8f},{fine_results['0'][i]:.8f},{fine_results['-1'][i]:.8f}\n")
print(f"Fine scan data saved: {csv_fine_path}")

# Fine scan plotting
fig, ax = plt.subplots(figsize=(10, 5))
ax.plot(fine_wls, np.array(fine_results['+1'])*100, 'o-', color='#E74C3C', linewidth=2, markersize=6, label='+1 order')
ax.plot(fine_wls, np.array(fine_results['0'])*100, 's--', color='#2E86C1', linewidth=2, markersize=6, label='0 order')
ax.plot(fine_wls, np.array(fine_results['-1'])*100, 'd--', color='#27AE60', linewidth=2, markersize=6, label='-1 order')
ax.axhline(y=95, color='gray', linestyle=':', alpha=0.7, label='95%')
ax.axvline(x=1550, color='black', linestyle='-', alpha=0.3)
ax.set_xlabel('Wavelength (nm)')
ax.set_ylabel('Diffraction efficiency (%)')
ax.set_title('Fine Bandwidth Scan near 1550nm')
ax.legend(loc='best')
ax.grid(True, alpha=0.3)
fig.tight_layout()
fig.savefig(os.path.join(save_dir, "bandwidth_fine_scan.png"), dpi=150)
plt.close(fig)
print(f"Fine scan figure saved: bandwidth_fine_scan.png")

print("\n" + "=" * 70)
print("Bandwidth response analysis complete")
print("=" * 70)
