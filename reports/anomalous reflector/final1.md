# Photonics Design Assessment Summary — Anomalous Reflector Design 1

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | 1550 nm TM-polarization Reflective Anomalous Reflector (+1st order, deflection angle ≈75.6°) |
| Structure Type | 4-pillar asymmetric Si grating + SiO₂ spacer + DBR mirror (SiO₂/Si) |
| Material System | Si (n=3.4792) / SiO₂ (n=1.4440) |
| Period | 1600 nm |
| Optimization Rounds | 5 Rounds |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 5.08 | D (Fail) | 65.0 | Qualified | 6 | Random initial RCWA verification, +1st only 13.54% |
| 2 | 99.83 | A (Excellent) | 72.0 | Good | 4 | PSO (30×60) global optimization, +1st from 13.54%→99.82% |
| 3 | 99.83 | A (Excellent) | 79.0 | Good | 3 | Comprehensive process tolerance analysis |
| 4 | 99.83 | A (Excellent) | 86.0 | Excellent | 2 | Bandwidth response analysis, >95% bandwidth 25 nm |
| 5 | 99.83 | A (Excellent) | 93.0 | Excellent | 15 | Final performance verification and confirmation |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Rounds 2–5 (99.83 / 100, +1st efficiency 99.82%, stray orders fully suppressed)
- **Best Robustness Round**: Round 5 (93.0 / 100)
- **Overall Optimal Round**: Round 5 (FOM=99.83, RS=93.0)
- **Recommended Parameters**: w1=318.25 nm, w2=236.27 nm, w3=110.93 nm, w4=309.79 nm, h=521.41 nm, t_spacer=1160.01 nm, DBR=8 pairs Si/SiO₂, period=1600 nm
- **Recommendation Rationale**: FOM extremely high (99.83/100); +1st efficiency 99.82%, 0th order 0.025%, -1st order 0.035%, near theoretical limit; robustness improved from 65 to 93 over 5 rounds; complete validation chain
