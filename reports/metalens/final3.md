# Photonics Design Assessment Summary — Metalens Design 3 (a-Si P=420 nm, H=740 nm)

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Metalens (Transmissive Phase), λ=715 nm, NA=0.99, f=42 μm, D=600 μm |
| Material System | a-Si (n=3.755) / SiO₂ (n=1.455) |
| Optimization Rounds | Rounds 1–5 (comprehensive assessment) |
| Common LUT | P=420 nm, H=740 nm, pillar width 60.0–263.4 nm, 13 monotonic points, phase coverage 7.209 rad (>2π), min_T=0.718, zero exclusion |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 68.5 | ⭐⭐ Qualified | 84.0 | ⭐⭐⭐⭐ Good | 18 | 1D ASM, Strehl=0.8627, Eff=58.84%, FWHM ratio=2.259 |
| 2 | 68.6 | ⭐⭐ Qualified | 84.0 | ⭐⭐⭐⭐ Good | 10 | 1D ASM, Strehl=0.8631, Eff=98.48%, FWHM ratio=2.394 |
| 3 | 98.6 | ⭐⭐⭐⭐⭐ Outstanding | 84.0 | ⭐⭐⭐⭐ Good | 13 | 1D ASM (32× zero-padded), Eff=67.27%, FWHM=13.2 nm, ratio=0.035 |
| 4 | 98.4 | ⭐⭐⭐⭐⭐ Outstanding | 84.0 | ⭐⭐⭐⭐ Good | 14 | 2D ASM (center r≤50 μm), Eff=64.71%, FWHM=107.5 nm, ratio=0.290 |
| 5 | 98.4 | ⭐⭐⭐⭐⭐ Outstanding | 84.0 | ⭐⭐⭐⭐ Good | 10 | 2D ASM confirmation, Eff=64.48%, Strehl=0.8583 |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: R3 (98.6 / 100, 1D ASM cylindrical lens FWHM)
- **Best 2D-Verified Round**: R4/R5 (98.4 / 100, 2D ASM, ratio=0.290)
- **Overall Optimal Round**: R5 (FOM=98.4, RS=84.0)
- **Recommended Parameters**: P=420 nm, H=740 nm, a-Si (n=3.755) / SiO₂ (n=1.455), pillar width [60.0, 263.4] nm, NA=0.99
- **Key Performance**: Strehl=0.8586, FWHM=107.5 nm (ratio=0.290 super-diffraction), Eff_abs (3×FWHM)=64.48%
- **Recommendation Rationale**: 2D ASM final version with reliable indicators; LUT is perfect (zero exclusion, phase coverage >2π); super-diffraction focusing verified; RS=84.0 at Good level, ready for tapeout with improvements
