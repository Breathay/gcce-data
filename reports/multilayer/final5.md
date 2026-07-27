# Photonics Design Assessment Summary — Multilayer Filter Design 5

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Multilayer Multi-Passband Narrowband Filter (target passbands: 554/604/633 nm) |
| Optimization Rounds | 5 Rounds (all completed) |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 84.10 | ⭐⭐⭐ Qualified | 63.12 | ⭐⭐⭐ Qualified | 10 | Single passband 633 nm baseline, sideband OD not met, FWHM insufficient |
| 2 | 97.11 | ⭐⭐⭐⭐⭐ Excellent | 95.00 | ⭐⭐⭐⭐⭐ Excellent | 12 | Dual passband 604+633 nm, sideband OD>2.49 (best), FWHM narrow |
| 3 | 97.97 | ⭐⭐⭐⭐⭐ Excellent* | 92.45 | ⭐⭐⭐⭐⭐ Excellent | 12 | Triple passband realized but FWHM too wide, passbands fully merged |
| 4 | 70.43 | ⭐⭐⭐ Qualified | 70.17 | ⭐⭐⭐⭐ Good | 12 | Passbands successfully separated + FWHM moderate, but sideband OD degraded to 1.43 |
| 5 | 99.31 | ⭐⭐⭐⭐⭐ Excellent* | 85.44 | ⭐⭐⭐⭐⭐ Excellent | 12 | Sideband OD recovered best (2.67), but 604/633 merged, FWHM narrow |

*Rounds 3 and 5 achieve high FOM formula scores but have fundamental "passbands not separated" issues.

## 3. Optimal Round Parameter Information

- **Best FOM (formula)**: Round 5 (99.31 / 100)
- **Best Robustness**: Round 2 (95.00 / 100)
- **Best Practical Design**: Round 4 — only round achieving triple passband separation + FWHM close to target
- **Overall Optimal Round**: Round 4 (FOM=70.43, RS=70.17, 33 layers)
- **Recommended Parameters**: 33-layer triple passband separated design
- **Key Performance (Round 4)**: All 3 passbands separated (604–633 gap 5.51%), FWHM=7.20 nm (close to target), sideband OD=1.43–1.55 (needs improvement)
- **Recommendation Rationale**: The target specifications (triple passband separation + FWHM=9.8 nm + sideband OD>2) cannot be simultaneously satisfied under the FP-cavity multilayer design framework — a fundamental contradiction triangle: Sideband OD>2 ↔ Passband Separation ↔ FWHM≥6 nm
