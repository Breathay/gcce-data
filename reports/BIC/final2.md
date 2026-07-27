# Photonics Design Assessment Summary — BIC-2

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | qBIC Metasurface (TiO₂/Si₃N₄ square-hole/circular-hole, GCCE dual-Leader multi-round optimization) |
| Optimization Rounds | 5 Rounds (Round 1–5) |
| Design Target | Q > 10⁴ (ultra-high-Q), TiO₂ square-hole, stable performance under ±2 nm perturbation |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Simulations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:-----:|:--------|
| 1 | 39.64 | ⭐ | 58.92 | ⭐⭐⭐ | 3 | Si₃N₄ square_hole exploration, Q=10794 |
| 2 | 57.21 | ⭐⭐ | 59.24 | ⭐⭐⭐ | 8 | TiO₂ + square-hole fusion validation, Q=5491 |
| 3 | 84.09 | ⭐⭐⭐⭐ | 84.67 | ⭐⭐⭐⭐ | 11 | dx scan (25–60 nm), Q=15069, scaling law verified |
| 4 | 78.73 | ⭐⭐⭐ | 68.51 | ⭐⭐⭐ | 6 | Fine dx scan (12–28 nm), dx=12, Q=35292 |
| 5 | 90.15 | ⭐⭐⭐⭐⭐ | 94.73 | ⭐⭐⭐⭐⭐ | 5 | Final validation dx=30, Q=12013, bidirectional ±2 nm perturbation verified |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 5 (90.15 / 100, ⭐⭐⭐⭐⭐)
- **Best Robustness Round**: Round 5 (94.73 / 100, ⭐⭐⭐⭐⭐)
- **Overall Optimal Round**: Round 5 (FOM=90.15, RS=94.73)
- **Recommended Parameters**: TiO₂ square_hole, a1=270 nm, a2=40 nm, dx=30 nm, h=150 nm, P=360 nm, Q=12013
- **Recommendation Rationale**: Q=12013 > 10⁴ target met; dx scan fully validates qBIC scaling law; complete bidirectional perturbation verification; Round 5 is the overall optimum
