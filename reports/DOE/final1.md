# Photonics Design Assessment Summary — DOE Design 1

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | 64-Channel 1D DOE Beam Splitter (GS phase retrieval, dual-Leader multi-round optimization) |
| Optimization Rounds | 5 Rounds (Round 1–5) |
| Design Target | Total efficiency > 96%, RMS uniformity > 99%, PV uniformity > 98% |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Simulations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:-----:|:--------|
| 1 | 57.9 | ⭐⭐ Qualified | 43.0 | ⭐ | 10 | Baseline exploration, c=0.03, loop=30, PV≈67% |
| 2 | 86.9 | ⭐⭐⭐⭐ Excellent | 60.0 | ⭐⭐⭐ | 9 | c increased, uniformity greatly improved, PV≈91% |
| 3 | 97.0 | ⭐⭐⭐⭐⭐ Outstanding | 65.0 | ⭐⭐⭐ | 7 | Multi-parameter combination, RMS exceeded 99.4% |
| 4 | 97.0 | ⭐⭐⭐⭐⭐ Outstanding | 90.0 | ⭐⭐⭐⭐⭐ | 6 | Robustness verification, parameter fine-tuning, PV≈98.0% |
| 5 | 97.5 | ⭐⭐⭐⭐⭐ Outstanding | 95.0 | ⭐⭐⭐⭐⭐ | 4 | Final sprint, c=0.24, loop=250, overall optimum |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 5 (97.5 / 100, ⭐⭐⭐⭐⭐ Outstanding)
- **Best Robustness Round**: Round 5 (95.0 / 100, ⭐⭐⭐⭐⭐)
- **Overall Optimal Round**: Round 5 (FOM=97.5, RS=95.0)
- **Recommended Parameters**: c=0.24, loop=250, Eff=95.94%, RMS=99.40%, PV=98.70%
- **Recommendation Rationale**: Best combined FOM and RS; beam-splitting performance and robustness both optimal
