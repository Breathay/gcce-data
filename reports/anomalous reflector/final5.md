# Photonics Design Assessment Summary — Anomalous Reflector Design 5

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Reflective Anomalous Deflector (Q3D-SWS structure) |
| Design Target | 1550 nm normal-incidence TM-polarization +1st-order anomalous deflection (efficiency near 100%) |
| Material System | Si (n=3.479) / SiO₂ (n=1.444) |
| Period Structure | Total period 1600 nm (4 × 400 nm sub-periods), bottom 5-pair DBR mirror |
| Deflection Angle | sinθᵣ = λ/Λ, θᵣ ≈ 75.5° (+1st order) |
| Optimization Rounds | 5 Rounds |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 34.4 | ⭐ D (Fail) | 17.5 | Fail | 10 | Initial PSO+DBR baseline, 0th 8.18%/-1st 3.76% exceeded limits, aspect ratio 11.4 infeasible |
| 2 | 91.0 | ⭐⭐⭐⭐ A (Excellent) | 54.0 | Poor | 10 | **Decisive breakthrough**: introduced SiO₂ spacer, +1st from 84.45%→97.55% |
| 3 | 94.3 | ⭐⭐⭐⭐⭐ A (Excellent) | 71.5 | Good | 11 | DBR layer thickness tunable, +1st 98.57%, aspect ratio reduced to 5.0, min linewidth 184.5 nm |
| 4 | 81.8 | ⭐⭐⭐⭐ B (Good) | 71.5 | Good | 12 | Convergence verification (orders=11): Nx≥13 converged, -1st 1.44% slightly over limit |
| 5 | 94.1 | ⭐⭐⭐⭐⭐ A (Excellent) | 89.0 | Excellent | 15 | 16-dim DBR independent optimization, +1st 98.53% (Nx=23), aspect ratio 4.9, best process window |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 3 (η₊₁=98.57%, FOM=94.3)
- **Best Robustness Round**: Round 5 (RS=89.0, Excellent)
- **Overall Optimal Round**: Round 5 (FOM=94.1, RS=89.0)
- **Recommended Parameters**: w₁=258.1 nm, w₂=238.4 nm, w₃=288.8 nm, w₄=186.1 nm, grating height 920 nm (Si), SiO₂ spacer 993.2 nm, DBR 5 pairs Si/SiO₂ (independent layer thicknesses), min linewidth 186.1 nm, aspect ratio 4.9:1
- **Recommendation Rationale**: Highest combined FOM+RS — only design achieving both FOM Excellent and RS Excellent; most relaxed process window (aspect ratio 4.9 lowest of 5 rounds, min linewidth 186.1 nm largest of 5 rounds, margin 3.72× process limit); rigorous numerical convergence (Nx=23 verified); 16-dim DBR independent optimization enables per-layer process deviation compensation; η₊₁=98.53%, 0th=0.19%, -1st=0.46%, total reflection 99.17%
