# -*- coding: utf-8 -*-
"""
Process robustness simulation verification — Round 3 optimal structure
Evaluate the impact of six process error types on +1st order efficiency
"""
import sys
import os
import numpy as np

# Set path
EM_TOOLS_DIR = os.getenv("EM_TOOLS_DIR")
if EM_TOOLS_DIR:
    sys.path.append(EM_TOOLS_DIR)
else:
    # Try to add directly
    EM_TOOLS_DIR = r"E:\lib_code\wgallop-assistant\emtoolslib"
    sys.path.append(EM_TOOLS_DIR)
 
from RCWA_lib.RCWA import RCWA
from RCWA_lib.RCWALayer import HomogeneousLayer, InHomogeneousLayer
 
save_dir = os.path.dirname(os.path.abspath(__file__))
if not save_dir:
    save_dir = os.getcwd()
 
# ==================== Optimal structure parameters ====================
# w1=205.0nm, w2=374.6nm, w3=279.3nm, w4=51.0nm
# h=299.2nm, t_spacer=98.7nm
w1_opt = 205.0
w2_opt = 374.6
w3_opt = 279.3
w4_opt = 51.0
h_opt = 299.2
t_spacer_opt = 98.7
 
# Fixed parameters
P = 1600
subcell = 400
wl = 1550
n_Si = 3.4792
n_SiO2 = 1.4440
n_air = 1.0
d_SiO2 = 1550.0 / (4.0 * n_SiO2)  # ~268.4
d_Si = 1550.0 / (4.0 * n_Si)       # ~111.4
n_pairs = 8
 
def build_and_solve(w1, w2, w3, w4, h, ts, theta_deg=0.0, wavelength=1550):
    """Build RCWA model and solve, return R_pp efficiency for each diffraction order"""
    pillars = []
    for i, wi in enumerate([w1, w2, w3, w4]):
        cx = -P/2.0 + (i + 0.5) * subcell
        pillars.append([n_Si**2, wi, P, cx, 0.0])
 
    cover = HomogeneousLayer(n_air**2, 1.0, 0.0)
    grating = InHomogeneousLayer(h, n_air**2, pillars)
    spacer = HomogeneousLayer(n_SiO2**2, 1.0, ts)
 
    dbr_layers = []
    for _ in range(n_pairs):
        dbr_layers.append(HomogeneousLayer(n_SiO2**2, 1.0, d_SiO2))
        dbr_layers.append(HomogeneousLayer(n_Si**2, 1.0, d_Si))
 
    substrate = HomogeneousLayer(n_Si**2, 1.0, 0.0)
 
    n_harmonics = 20
    m = RCWA(P, P, n_harmonics, 0)
    m.addLayer(cover)
    m.addLayer(grating)
    m.addLayer(spacer)
    for layer in dbr_layers:
        m.addLayer(layer)
    m.addLayer(substrate)
 
    theta_rad = theta_deg * np.pi / 180.0
    m.solve(wavelength, theta_rad, 0.0)
 
    # Get R_pp of +1, 0, -1 orders
    _, Rpp_p1, _, _ = m.Coeffs(1, 0, False)
    _, Rpp_0, _, _ = m.Coeffs(0, 0, False)
    _, Rpp_m1, _, _ = m.Coeffs(-1, 0, False)
 
    return abs(Rpp_p1)**2, abs(Rpp_0)**2, abs(Rpp_m1)**2
 
# ==================== 1. Etch depth error (h scan) ====================
print("1/6 Etch depth error scan...")
h_deltas = [-20, -10, -5, 0, 5, 10, 20]
h_vals = [h_opt + d for d in h_deltas]
h_p1, h_0, h_m1 = [], [], []
for hv in h_vals:
    rp1, r0, rm1 = build_and_solve(w1_opt, w2_opt, w3_opt, w4_opt, hv, t_spacer_opt)
    h_p1.append(rp1)
    h_0.append(r0)
    h_m1.append(rm1)
    print(f"  h={hv:.1f}nm: +1={rp1*100:.4f}%, 0={r0*100:.4f}%, -1={rm1*100:.4f}%")
 
# ==================== 2. Synchronized CD error (CD scan) ====================
print("2/6 Synchronized CD error scan...")
cd_deltas = [-10, -5, 0, 5, 10]
cd_p1, cd_0, cd_m1 = [], [], []
for delta in cd_deltas:
    w1v = w1_opt + delta
    w2v = w2_opt + delta
    w3v = w3_opt + delta
    w4v = w4_opt + delta
    rp1, r0, rm1 = build_and_solve(w1v, w2v, w3v, w4v, h_opt, t_spacer_opt)
    cd_p1.append(rp1)
    cd_0.append(r0)
    cd_m1.append(rm1)
    print(f"  CD delta={delta:+d}nm: +1={rp1*100:.4f}%, 0={r0*100:.4f}%, -1={rm1*100:.4f}%")
 
# ==================== 3. Single pillar error (w2 scan — most sensitive pillar) ====================
print("3/6 Single pillar w2 error scan...")
w2_deltas = [-10, -5, 0, 5, 10]
w2_p1, w2_0, w2_m1 = [], [], []
for delta in w2_deltas:
    w2v = w2_opt + delta
    rp1, r0, rm1 = build_and_solve(w1_opt, w2v, w3_opt, w4_opt, h_opt, t_spacer_opt)
    w2_p1.append(rp1)
    w2_0.append(r0)
    w2_m1.append(rm1)
    print(f"  w2 delta={delta:+d}nm (w2={w2v:.1f}nm): +1={rp1*100:.4f}%, 0={r0*100:.4f}%, -1={rm1*100:.4f}%")
 
# ==================== 4. Spacer thickness error (t_spacer scan) ====================
print("4/6 Spacer thickness error scan...")
ts_deltas = [-20, -10, 0, 10, 20]
ts_vals = [t_spacer_opt + d for d in ts_deltas]
ts_p1, ts_0, ts_m1 = [], [], []
for ts in ts_vals:
    rp1, r0, rm1 = build_and_solve(w1_opt, w2_opt, w3_opt, w4_opt, h_opt, ts)
    ts_p1.append(rp1)
    ts_0.append(r0)
    ts_m1.append(rm1)
    print(f"  t_spacer={ts:.1f}nm: +1={rp1*100:.4f}%, 0={r0*100:.4f}%, -1={rm1*100:.4f}%")
 
# ==================== 5. Incident angle scan ====================
print("5/6 Incident angle scan...")
angles = [0, 0.5, 1.0, 1.5, 2.0]
ang_p1, ang_0, ang_m1 = [], [], []
for theta in angles:
    rp1, r0, rm1 = build_and_solve(w1_opt, w2_opt, w3_opt, w4_opt, h_opt, t_spacer_opt, theta_deg=theta)
    ang_p1.append(rp1)
    ang_0.append(r0)
    ang_m1.append(rm1)
    print(f"  theta={theta:.1f}deg: +1={rp1*100:.4f}%, 0={r0*100:.4f}%, -1={rm1*100:.4f}%")
 
# ==================== 6. Wavelength bandwidth scan ====================
print("6/6 Wavelength bandwidth scan...")
wavelengths = np.arange(1520, 1585, 5)
wl_p1, wl_0, wl_m1 = [], [], []
for w in wavelengths:
    rp1, r0, rm1 = build_and_solve(w1_opt, w2_opt, w3_opt, w4_opt, h_opt, t_spacer_opt, wavelength=w)
    wl_p1.append(rp1)
    wl_0.append(r0)
    wl_m1.append(rm1)
    print(f"  lambda={w}nm: +1={rp1*100:.4f}%, 0={r0*100:.4f}%, -1={rm1*100:.4f}%")
 
# ==================== Save data ====================
data_dict = {
    'h_scan': {
        'deltas_nm': np.array(h_deltas),
        'h_values_nm': np.array(h_vals),
        'R_plus1': np.array(h_p1),
        'R_0': np.array(h_0),
        'R_minus1': np.array(h_m1)
    },
    'cd_scan': {
        'deltas_nm': np.array(cd_deltas),
        'R_plus1': np.array(cd_p1),
        'R_0': np.array(cd_0),
        'R_minus1': np.array(cd_m1)
    },
    'w2_scan': {
        'deltas_nm': np.array(w2_deltas),
        'w2_values_nm': np.array([w2_opt + d for d in w2_deltas]),
        'R_plus1': np.array(w2_p1),
        'R_0': np.array(w2_0),
        'R_minus1': np.array(w2_m1)
    },
    'tspacer_scan': {
        'deltas_nm': np.array(ts_deltas),
        'ts_values_nm': np.array(ts_vals),
        'R_plus1': np.array(ts_p1),
        'R_0': np.array(ts_0),
        'R_minus1': np.array(ts_m1)
    },
    'angle_scan': {
        'angles_deg': np.array(angles),
        'R_plus1': np.array(ang_p1),
        'R_0': np.array(ang_0),
        'R_minus1': np.array(ang_m1)
    },
    'wavelength_scan': {
        'wavelengths_nm': np.array(wavelengths),
        'R_plus1': np.array(wl_p1),
        'R_0': np.array(wl_0),
        'R_minus1': np.array(wl_m1)
    }
}
 
output_path = os.path.join(save_dir, 'robustness_data_leaderA.npy')
np.save(output_path, data_dict)
print(f"\nData saved to {output_path}")
print("\nAll tolerance analysis complete!")