# Photonics Design Assessment Summary — Anomalous Reflector Design 4

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Reflective Perfect Anomalous Deflector (Q3D-SWS, 1550 nm TM normal incidence) |
| Material System | Si (n=3.4792, k=0) / SiO₂ (n=1.444, k=0) |
| Structure | Si grating layer (4-pillar Q3D-SWS) + SiO₂ spacer + Si/SiO₂ Bragg mirror 5 pairs |
| Total Period | 1600 nm (4 sub-periods × 400 nm) |
| Deflection Angle | ≈75.6° (+1st order) |
| Optimization Rounds | 5 Rounds |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 99.27 | ⭐⭐⭐⭐⭐ Excellent | 93.0 | ⭐⭐⭐⭐⭐ Excellent | 5 | PSO global search, peak efficiency 99.57% |
| 2 | 99.27 | ⭐⭐⭐⭐⭐ Excellent | 93.0 | ⭐⭐⭐⭐⭐ Excellent | 5 | Systematic tolerance analysis, pillar 3 identified as most sensitive |
| 3 | 99.24 | ⭐⭐⭐⭐⭐ Excellent | 93.0 | ⭐⭐⭐⭐⭐ Excellent | 6 | Robust optimization improved broadband min efficiency +1.28% |
| 4 | 99.14 | ⭐⭐⭐⭐⭐ Excellent | 85.4 | ⭐⭐⭐⭐ Good | 8 | Position DOF optimization, MC yield highest 95% but process infeasible |
| 5 | 99.27 | ⭐⭐⭐⭐⭐ Excellent | 93.0 | ⭐⭐⭐⭐⭐ Excellent | 2 | Angle tolerance excellent 3dB >10°, Round 1 design recommended |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Rounds 1/2/5 (99.27 / 100, tied first)
- **Best Robustness Round**: Rounds 1/2/3/5 (93.0 / 100, tied)
- **Best Broadband Performance Round**: Round 3 (broadband min efficiency 93.52%, highest of all rounds)
- **Overall Optimal Round**: Round 1 (FOM=99.27, RS=93.0)
- **Recommended Parameters**: Pillar widths [182.2, 327.3, 258.0, 139.1] nm, grating height 360 nm, spacer 299.8 nm, DBR Si/SiO₂ [129.7/286.1] nm × 5 pairs
- **Recommendation Rationale**: Overall optimum: peak efficiency 99.57% (near theoretical limit), broadband average 97.39%, broadband minimum 92.24%, CD_min=72.7 nm (>50 nm process limit), angle 3 dB bandwidth >10°; best balance between performance and manufacturability
