# Photonics Design Assessment Summary — BIC-5

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | qBIC Metasurface (TiO₂/Si₃N₄ square-hole/circular-hole, GCCE dual-Leader multi-round optimization) |
| Optimization Rounds | 5 Rounds (Round 1–5) |
| Design Target | Q > 10⁴ (ultra-high-Q), TiO₂ square-hole, stable performance under ±2 nm perturbation |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Simulations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:-----:|:--------|
| 1 | 45.71 | ⭐ | 60.74 | ⭐⭐⭐ | 6 | Si₃N₄ square_hole exploration, Q=10794 |
| 2 | 55.36 | ⭐⭐ | 58.31 | ⭐⭐⭐ | 4 | TiO₂ + square-hole fusion validation, Q=5491 |
| 3 | 86.78 | ⭐⭐⭐⭐ | 84.15 | ⭐⭐⭐⭐ | 13 | dx scan (25–60 nm), Q=15069, scaling law verified |
| 4 | 82.19 | ⭐⭐⭐⭐ | 70.83 | ⭐⭐⭐⭐ | 4 | Fine dx scan (23–34 nm), dx=23, Q=18518 |
| 5 | 93.24 | ⭐⭐⭐⭐⭐ | 95.67 | ⭐⭐⭐⭐⭐ | 2 | Final validation dx=30, Q=12005, bidirectional perturbation, all Q>10⁴ |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 5 (93.24 / 100, ⭐⭐⭐⭐⭐)
- **Best Robustness Round**: Round 5 (95.67 / 100, ⭐⭐⭐⭐⭐)
- **Overall Optimal Round**: Round 5 (FOM=93.24, RS=95.67)
- **Recommended Parameters**: TiO₂ square_hole, a1=270 nm, a2=40 nm, dx=30 nm, h=150 nm, P=360 nm, Q=12005
- **Recommendation Rationale**: Q=12005 > 10⁴ target met; dx scan fully validates qBIC scaling law; complete bidirectional perturbation verification; RS among highest of all designs; Round 5 is the overall optimum
