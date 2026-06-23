# Photonics Design Assessment Summary — Anomalous Reflector Design 2

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | 1550 nm Normal-incidence TM-polarization Reflective Anomalous Deflector (+1st order, deflection angle ≈75.6°) |
| Structure Type | 4-pillar asymmetric Si grating + SiO₂ spacer + DBR reflector (SiO₂/Si) |
| Material System | Si (n=3.4792) / SiO₂ (n=1.4440) |
| Period | 1600 nm |
| Optimization Rounds | 3 Rounds (R1: 4-pair DBR+PSO; R2: 8-pair DBR+PSO; R3: 8-pair DBR+SA fine-tuning) |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 71.42 | B (Good) | 45.4 | Poor | 6 | 4-pair DBR+PSO, η₊₁=89.75%, η₀=1.00%, total reflection 91.63% |
| 2 | 98.41 | A (Excellent) | 93.0 | Excellent | 4 | 8-pair DBR+PSO, η₊₁=99.33%, η₀=0.009%, total reflection 99.50% |
| 3 | 98.84 | A (Excellent) | 90.7 | Excellent | 3 | 8-pair DBR+SA fine-tuning, η₊₁=99.38%, η₀=0.051%, η₋₁=0.024% |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 3 (98.84 / 100) — B1/B2 both full score, η₊₁=99.38%
- **Best Robustness Round**: Round 2 (93.0 / 100) — total reflection 99.50% earned O3 full score, bandwidth 36 nm
- **Overall Optimal Round**: Round 3 (FOM=98.84, RS=90.7)
- **Recommended Parameters**: w1=205.0 nm, w2=374.6 nm, w3=279.3 nm, w4=51.0 nm, h=299.2 nm, t_spacer=98.7 nm, period=1600 nm, DBR=8 pairs SiO₂(268.4 nm)/Si(111.4 nm)
- **Recommendation Rationale**: Highest FOM among 3 rounds; stray-order B1/B2 both full score; robustness based on complete tolerance simulation data; etching depth ±10 nm efficiency >95%; CD width ±5 nm efficiency >98%; wavelength 1530–1560 nm (30 nm) efficiency >95%; incident angle 0–1.5° efficiency >99%
