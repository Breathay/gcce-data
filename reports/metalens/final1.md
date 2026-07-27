# Photonics Design Assessment Summary — Metalens Design 1 (a-Si Square Pillar)

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Transmissive Phase Metalens (focusing type) |
| Design Target | 715 nm TE polarization focusing, NA=0.99, focal length 42 μm, diameter 600 μm |
| Material System | a-Si square pillar (n=3.5) / SiO₂ substrate (n=1.455) |
| Optimization Rounds | 5 Rounds |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 98.44 | ⭐⭐⭐⭐⭐ Outstanding | 70 | ⭐⭐⭐⭐ Good | 11 | Global search: square pillar h=500 nm/P=500 nm, w=104~355 nm, FWHM=267 nm, Eff_abs=38.3%, Strehl=0.86 |
| 2 | 98.06 | ⭐⭐⭐⭐⭐ Outstanding | 58 | ⭐⭐⭐ Qualified | 7 | Local refinement: h=450/500/550 nm comparison, h=500 nm recommended |
| 3 | 80.63 | ⭐⭐⭐⭐ Excellent | 70 | ⭐⭐⭐⭐ Good | 8 | Robustness verification: weighted phase mapping failed, conventional scheme FWHM=264 nm, Eff_abs=18.2% |
| 4 | 98.83 | ⭐⭐⭐⭐⭐ Outstanding | 86 | ⭐⭐⭐⭐⭐ Excellent | 6 | Extreme exploration: circular pillar LUT mean_T=0.859 (+7.5% vs square), no focusing validation |
| 5 | 98.44 | ⭐⭐⭐⭐⭐ Outstanding | 70 | ⭐⭐⭐⭐ Good | 7 | Final confirmation: circular pillar validation failed, reverted to R1 square pillar |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 4 (98.83 / 100, LUT-quality estimate, no focusing validation)
- **Best Robustness Round**: Round 4 (86 / 100, zero-exclusion LUT)
- **Overall Optimal Round**: Round 1 (FOM=98.44, RS=70)
- **Recommended Parameters**: Square pillar, P=500 nm, h=500 nm, effective pillar width 104.2–355.1 nm, min gap 144.9 nm, aspect ratio 4.8:1, a-Si/SiO₂
- **Recommendation Rationale**: R1 is the only design with complete validation chain (LUT→phase mapping→1D Fresnel propagation); FOM=98.44 (Strehl 33.44/35, Efficiency 35/35, FWHM 30/30); FWHM=267.4 nm (0.72× diffraction limit 371.1 nm); absolute efficiency 38.30% (exceeds literature benchmark 37%); square pillar process mature, single-material single-lithography
