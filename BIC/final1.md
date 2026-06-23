# Photonics Design Assessment Summary — BIC-1

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | qBIC Metasurface (TiO₂/Si₃N₄ square-hole/circular-hole, GCCE dual-Leader multi-round optimization) |
| Optimization Rounds | 5 Rounds (Round 1–5) |
| Design Target | Q > 10⁴ (ultra-high-Q), TiO₂ square-hole, stable performance under ±2 nm perturbation |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Simulations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:-----:|:--------|
| 1 | 42.17 | ⭐ | 61.47 | ⭐⭐⭐ | 6 | Si₃N₄ square_hole exploration, Q=10794 |
| 2 | 54.83 | ⭐⭐ | 56.83 | ⭐⭐⭐ | 10 | TiO₂ + square-hole fusion validation, Q=5491 |
| 3 | 90.52 | ⭐⭐⭐⭐⭐ | 86.12 | ⭐⭐⭐⭐⭐ | 14 | dx scan (25–60 nm), Q=15069, scaling law verified |
| 4 | 81.46 | ⭐⭐⭐⭐ | 75.38 | ⭐⭐⭐⭐ | 10 | Fine dx scan (18–38 nm), dx=18, Q=19441 |
| 5 | 91.38 | ⭐⭐⭐⭐⭐ | 82.14 | ⭐⭐⭐⭐ | 7 | Final validation dx=30, Q=12005, bidirectional ±2 nm perturbation verified |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 5 (91.38 / 100, ⭐⭐⭐⭐⭐)
- **Best Robustness Round**: Round 3 (86.12 / 100, ⭐⭐⭐⭐⭐)
- **Overall Optimal Round**: Round 5 (FOM=91.38, RS=82.14)
- **Recommended Parameters**: TiO₂ square_hole, a1=270 nm, a2=40 nm, dx=30 nm, h=150 nm, P=360 nm, Q=12005
- **Recommendation Rationale**: Q=12005 > 10⁴ target met; dx scan fully validates qBIC scaling law; complete bidirectional perturbation verification; Round 5 is the overall optimum
