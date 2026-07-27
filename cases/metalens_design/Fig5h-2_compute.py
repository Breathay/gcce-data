# -*- coding: utf-8 -*-
"""Fig5h-2 focal spot calculation: center region 2D ASM + 16x zero-padding + cubic interpolation, save Ic for plotting"""
from pathlib import Path

import numpy as np
from scipy.interpolate import interp1d
from scipy.fft import fft2, fftfreq, ifft2
from scipy.ndimage import zoom

# ===== Design parameters =====
wl = 715
f = 42000
P = 420
R_center = 50000   # Center region radius nm (50 um)
pad = 16           # Focal plane pixel ~26.25 nm
crop_nm = 1500     # +/-1.5 um
interp_factor = 3
k0 = 2 * np.pi / wl

DATA_DIR = Path(__file__).resolve().parent
OUT_PATH = DATA_DIR / 'Fig5h2_focal_spot.npz'

# ===== Load data =====
LUT = np.load(DATA_DIR / 'final_LUT_mono.npy')
mono_w, mono_p, mono_t = LUT[:, 0], LUT[:, 1], LUT[:, 2]
fwd_p = interp1d(mono_w, mono_p, kind='linear', bounds_error=False, fill_value='extrapolate')
fwd_t = interp1d(mono_w, mono_t, kind='linear', bounds_error=False, fill_value='extrapolate')
width_map = np.load(DATA_DIR / 'final_width_map.npy')

# ===== Center region 2D near-field =====
N = int(2 * R_center / P) + 1
if N % 2 == 0:
    N += 1

c_full = width_map.shape[0] // 2
s = N // 2
w_center = width_map[c_full - s:c_full + s + 1, c_full - s:c_full + s + 1]
x = np.linspace(-R_center, R_center, N)
dx = x[1] - x[0]

p_2d = fwd_p(w_center)
t_2d = fwd_t(w_center)
p_2d[w_center <= 0] = 0
t_2d[w_center <= 0] = 0

X, Y = np.meshgrid(x, x)
w0 = R_center / 2
illum = np.exp(-(X ** 2 + Y ** 2) / (w0 ** 2))
nf = np.sqrt(t_2d) * illum * np.exp(1j * p_2d)

# ===== 2D ASM =====
Np = N * pad
nf_pad = np.zeros((Np, Np), dtype=complex)
cp = Np // 2
sp = N // 2
nf_pad[cp - sp:cp - sp + N, cp - sp:cp - sp + N] = nf

kx = 2 * np.pi * fftfreq(Np, dx)
KX, KY = np.meshgrid(kx, kx)
K_sq = KX ** 2 + KY ** 2
H = np.exp(1j * f * np.sqrt(k0 ** 2 - K_sq + 0j))
H[K_sq > k0 ** 2] = 0

Uf = ifft2(fft2(nf_pad) * H)
If = np.abs(Uf) ** 2

# ===== Crop and interpolate =====
dx_focal = dx / pad
crop_px = int(crop_nm / dx_focal)
xc = Np // 2
Ic_raw = If[xc - crop_px:xc + crop_px, xc - crop_px:xc + crop_px]
Ic = zoom(Ic_raw, interp_factor, order=3)

crop_um = crop_nm / 1000
x_um = np.linspace(-crop_um, crop_um, Ic.shape[0])

np.savez(OUT_PATH, Ic=Ic, x_um=x_um, crop_um=crop_um)
print(f'Saved: {OUT_PATH}')
print(f'  Ic: {Ic.shape[0]}x{Ic.shape[1]}, range +/-{crop_um:.1f} um')
