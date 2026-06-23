# Photonics Design Assessment Summary — Metalens Design 5 (TiO₂ h=780 nm, P=350 nm)

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Transmissive Phase Metalens, λ=715 nm, NA=0.99, f=42 μm, D=600 μm, TE-only |
| Material System | TiO₂ (n=2.255) + SiO₂ substrate |
| Optimization Rounds | 5 Rounds |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 20.6 | ⭐ Needs Work | 32.0 | ⭐ Needs Work | 19 | a-Si h=500, P=400: focusing failed, min_T=0.85% |
| 2 | 11.8 | ⭐ Needs Work | 27.5 | ⭐ Needs Work | 16 | a-Si h=700, P=400: worse focusing, T<50% area 42.9% |
| 3 | 88.9 | ⭐⭐⭐⭐ Excellent | 63.0 | ⭐⭐⭐ Qualified | 18 | TiO₂ h=1000, P=350: Eff=29.4%, but AR=20:1 risky |
| 4 | 96.9 | ⭐⭐⭐⭐⭐ Outstanding | 92.5 | ⭐⭐⭐⭐⭐ Excellent | 15 | **Optimum**: TiO₂ h=780, P=350: Eff=35.8%, AR=15.6, zero exclusion |
| 5 | 96.9 | ⭐⭐⭐⭐⭐ Outstanding | 92.5 | ⭐⭐⭐⭐⭐ Excellent | 15 | Same as #4, supplementary verification of h=750 nm |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Rounds 4/5 (96.9 / 100, ⭐⭐⭐⭐⭐ Outstanding)
- **Best Robustness Round**: Rounds 4/5 (92.5 / 100, ⭐⭐⭐⭐⭐ Excellent)
- **Overall Optimal Round**: Round 4/5 (FOM=96.9, RS=92.5)
- **Recommended Parameters**: TiO₂ (n=2.255) + SiO₂, h=780 nm, P=350 nm, pillar width 50–300 nm (50 uniformly sampled points), zero exclusion LUT, aspect ratio 15.6:1, min feature 50 nm
- **Key Performance**: Strehl=0.85, Eff_abs=35.8% (94.9% of literature benchmark 37%), FWHM=88 nm (Airy limit 371 nm, super-diffraction), mean_T=95.5%, min_T=65.9%, phase coverage 6.645 rad (>2π)
- **Recommendation Rationale**: Zero-exclusion LUT breakthrough from R1 (18.3% exclusion); TiO₂ vs a-Si: 2 orders of magnitude better transmission at 715 nm; pillar width extremely low sensitivity ensures manufacturing yield; AR=15.6:1 within advanced TiO₂ RIE process window
