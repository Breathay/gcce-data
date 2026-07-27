# Photonics Design Assessment Summary — BIC-4

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | qBIC Metasurface (TiO₂/Si₃N₄ square-hole/circular-hole, GCCE dual-Leader multi-round optimization) |
| Optimization Rounds | 5 Rounds (Round 1–5) |
| Design Target | Q > 10⁴ (ultra-high-Q), TiO₂ square-hole, stable performance under ±2 nm perturbation |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Simulations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:-----:|:--------|
| 1 | 55.34 | ⭐⭐ | 59.38 | ⭐⭐⭐ | 8 | Si₃N₄ square_hole exploration, Q=10794 |
| 2 | 59.12 | ⭐⭐ | 57.62 | ⭐⭐⭐ | 6 | TiO₂ + square-hole fusion validation, Q=5491 |
| 3 | 87.21 | ⭐⭐⭐⭐ | 86.91 | ⭐⭐⭐⭐⭐ | 14 | dx scan (25–60 nm), Q=15069, scaling law verified |
| 4 | 79.54 | ⭐⭐⭐ | 73.27 | ⭐⭐⭐⭐ | 4 | Fine dx scan, dx=27, Q=14165 |
| 5 | 91.02 | ⭐⭐⭐⭐⭐ | 92.54 | ⭐⭐⭐⭐⭐ | 10 | Final validation dx=30, Q=12013, bidirectional ±2 nm perturbation verified |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 5 (91.02 / 100, ⭐⭐⭐⭐⭐)
- **Best Robustness Round**: Round 5 (92.54 / 100, ⭐⭐⭐⭐⭐)
- **Overall Optimal Round**: Round 5 (FOM=91.02, RS=92.54)
- **Recommended Parameters**: TiO₂ square_hole, a1=270 nm, a2=40 nm, dx=30 nm, h=150 nm, P=360 nm, Q=12013
- **Recommendation Rationale**: Q=12013 > 10⁴ target met; dx scan fully validates qBIC scaling law; complete bidirectional perturbation verification; Round 5 is the overall optimum
