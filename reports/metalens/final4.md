# Photonics Design Assessment Summary — Metalens Design 4 (TiO₂ P=350 nm, H=750 nm)

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Transmissive Phase Metalens (high NA=0.99, λ₀=715 nm, TE polarization, TiO₂/SiO₂) |
| Optimization Rounds | 5 Rounds |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | P/h (nm) | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 400/600 | 80.4 | ⭐⭐⭐⭐ Excellent | 42 | ⭐ Needs Work | 8 | TiO₂, Strehl=0.788, Eff=20.9%, 1 exclusion zone |
| 2 | 400/650 | 84.2 | ⭐⭐⭐⭐ Excellent | 63.5 | ⭐⭐⭐ Qualified | 7 | Improved Strehl=0.846, Eff=22.5% |
| 3 | 350/750 | 99.1 | ⭐⭐⭐⭐⭐ Outstanding | 95.5 | ⭐⭐⭐⭐⭐ Excellent | 8 | **Key breakthrough**: zero exclusion LUT, Strehl=0.882, Eff=36.8% |
| 4 | 350/750 | 99.1 | ⭐⭐⭐⭐⭐ Outstanding | 95.5 | ⭐⭐⭐⭐⭐ Excellent | 7 | R3 confirmation |
| 5 | 350/750 | 99.3 | ⭐⭐⭐⭐⭐ Outstanding | 95.5 | ⭐⭐⭐⭐⭐ Excellent | 8 | Final: Eff=39.5%, FWHM ratio=0.943 |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 5 (99.3 / 100, ⭐⭐⭐⭐⭐ Outstanding)
- **Best Robustness Round**: Rounds 3–5 (95.5 / 100, ⭐⭐⭐⭐⭐ Excellent)
- **Overall Optimal Round**: Round 5 (FOM=99.3, RS=95.5)
- **Recommended Parameters**: TiO₂ (n=2.255) / SiO₂, P=350 nm, h=750 nm, pillar width 50–300 nm, zero exclusion LUT, min_T=0.70, aspect ratio 15:1
- **Key Performance**: Strehl=0.882, Eff_abs=39.5% (exceeds 37% benchmark), FWHM ratio=0.943 (super-diffraction), LUT perfect score 25/25
- **Recommendation Rationale**: Highest FOM (99.3) and RS (95.5) among all metalens designs; zero-exclusion LUT breakthrough from R1 (18.3% exclusion); pillar width ±5 nm efficiency change <1% ensuring manufacturing yield; TiO₂ correct material choice vs a-Si
