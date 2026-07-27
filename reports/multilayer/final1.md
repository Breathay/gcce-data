# Photonics Design Assessment Summary — Multilayer Filter Design 1

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Multilayer Triple-Passband Narrowband Filter (554/604/633 nm) |
| Optimization Rounds | 5 Rounds |
| Material System | H (n=2.35) / L (n=1.38) / Substrate (n=1.52) |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 0.00 | ⭐ Incomplete | 71.7 | ⭐⭐⭐ Qualified | 13 | Global search baseline, only 633 nm single passband completed |
| 2 | 0.00 | ⭐ Incomplete | 66.3 | ⭐⭐⭐ Qualified | 14 | Dual-cavity series, 604+633 nm dual passband, 554 nm missing |
| 3 | 85.63 | ⭐⭐⭐⭐ Good | 87.6 | ⭐⭐⭐⭐ Good | 14 | Triple-passband integration breakthrough, but 650–700 nm sideband 2.42% exceeded |
| 4 | 92.08 | ⭐⭐⭐⭐⭐ Excellent | 73.8 | ⭐⭐⭐ Qualified | 12 | Sideband suppression improved (1.49%), but thinnest layer 20 nm too thin |
| 5 | 93.43 | ⭐⭐⭐⭐⭐ Excellent | 90.0 | ⭐⭐⭐⭐⭐ Excellent | 13 | Final round: all targets met! Highest FOM + best robustness |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 5 (93.43 / 100)
- **Best Robustness Round**: Round 5 (90.0 / 100)
- **Overall Optimal Round**: Round 5 (FOM=93.43, RS=90.0)
- **Recommended Parameters**: 37-layer, H (n=2.35) / L (n=1.38), [Air] → A1(2) → A_core(13) → M(7) → B_core(11) → B2(4) → [Substrate], total thickness ~4.70 μm, thinnest layer 40.71 nm
- **Key Performance**: T_554=95.19%, T_604=93.43%, T_633=99.17%; sideband 500–522 nm=0.16% (OD=2.80), 650–700 nm=0.46% (OD=2.34); FWHM: 554 nm=6.9 nm, 604 nm=15.1 nm, 633 nm=10.9 nm
- **Recommendation Rationale**: Only round simultaneously satisfying: all 3 passbands realized, sidebands all compliant, thinnest layer ≥40 nm, FWHM all ≥6 nm
