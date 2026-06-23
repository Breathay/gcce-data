# Photonics Design Assessment Summary — Anomalous Reflector Design 3

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Reflective Anomalous Deflector (+1st order, deflection angle 75.7°) |
| Structure Type | Q3D-SWS: Si grating pillars / SiO₂ spacer / Si-SiO₂ Bragg mirror |
| Optimization Rounds | 5 Rounds |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 82.91 | ⭐⭐⭐⭐ Good (B) | 74.2 | ⭐⭐⭐⭐ Good | 19 | PSO global search + SA fine-tuning, 6-pair Bragg mirror, η₊₁=97.43%, 0th-order suppression insufficient (1.10%), min gap 4.36 nm |
| 2 | 85.74 | ⭐⭐⭐⭐⭐ Excellent (A) | 74.2 | ⭐⭐⭐⭐ Good | 7 | Bragg pairs 6→8→10, total reflection 99.97%, η₊₁=97.98%, ceiling at ~98% under fixed-position constraint |
| 3 | 98.47 | ⭐⭐⭐⭐⭐ Excellent (A) | 93.0 | ⭐⭐⭐⭐⭐ Excellent | 20 | **Key breakthrough!** Released position DOF, η₊₁ leaped to 99.55%, stray orders greatly suppressed (0th 0.17%, -1st 0.18%) |
| 4 | 98.73 | ⭐⭐⭐⭐⭐ Excellent (A) | 87.1 | ⭐⭐⭐⭐ Good | 13 | Robustness verification, angle scan + MC 200 samples + SA fine-tuning, η₊₁=99.58%, MC mean 95.21% |
| 5 | 99.03 | ⭐⭐⭐⭐⭐ Excellent (A) | 87.1 | ⭐⭐⭐⭐ Good | 10 | Angle-aware weighted SA optimization, η₊₁=99.59%, 0th-order suppression first full score (20/20) |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 5 (99.03 / 100) — η₊₁=99.59%, 0th-order suppression full score
- **Best Robustness Round**: Round 3 (93.0 / 100) — MC measured data support, best overall tolerance
- **Overall Optimal Round**: Round 3 (FOM=98.47, RS=93.0)
- **Recommended Parameters**: Grating height 415.5 nm, spacer 510.0 nm, pillar widths [145.2, 182.1, 395.0, 205.3] nm, pillar positions [-622.8, -193.0, +161.9, +477.8] nm, Bragg mirror 8 pairs
- **Recommendation Rationale**: Round 3 achieved the decisive breakthrough from good to outstanding level; η₊₁=99.55% (only 0.04 pp lower than Round 5 maximum); RS is highest of all rounds (93.0 vs 87.1); Rounds 4–5 only improved FOM by 0.56 points while RS dropped ~5.9 points; Round 3 is the best balance of performance and robustness
