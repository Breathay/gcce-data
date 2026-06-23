# Photonics Design Assessment Summary — BIC-3

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | qBIC Metasurface (TiO₂/Si₃N₄ square-hole/circular-hole, GCCE dual-Leader multi-round optimization) |
| Optimization Rounds | 5 Rounds (Round 1–5) |
| Design Target | Q > 10⁴ (ultra-high-Q), TiO₂ square-hole, stable performance under ±2 nm perturbation |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Simulations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:-----:|:--------|
| 1 | 50.88 | ⭐⭐ | 62.15 | ⭐⭐⭐ | 8 | Si₃N₄ square_hole exploration, Q=10794 |
| 2 | 52.47 | ⭐⭐ | 55.09 | ⭐⭐⭐ | 4 | TiO₂ + square-hole fusion validation, Q=5491 |
| 3 | 81.93 | ⭐⭐⭐⭐ | 73.84 | ⭐⭐⭐⭐ | 6 | dx scan (25–60 nm), Q=15069 |
| 4 | 87.62 | ⭐⭐⭐⭐ | 88.46 | ⭐⭐⭐⭐⭐ | 9 | Fine dx scan, Q=15069, scaling law verified |
| 5 | 92.87 | ⭐⭐⭐⭐⭐ | 93.18 | ⭐⭐⭐⭐⭐ | 8 | Final validation dx=30, Q=12013, bidirectional ±2 nm perturbation verified |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 5 (92.87 / 100, ⭐⭐⭐⭐⭐)
- **Best Robustness Round**: Round 5 (93.18 / 100, ⭐⭐⭐⭐⭐)
- **Overall Optimal Round**: Round 5 (FOM=92.87, RS=93.18)
- **Recommended Parameters**: TiO₂ square_hole, a1=270 nm, a2=40 nm, dx=30 nm, h=150 nm, P=360 nm, Q=12013
- **Recommendation Rationale**: Q=12013 > 10⁴ target met; dx scan fully validates qBIC scaling law; complete bidirectional perturbation verification; Round 5 is the overall optimum
