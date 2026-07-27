# Photonics Design Assessment Summary — Multilayer Filter Design 4

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Multilayer Multi-Passband Narrowband Filter (triple passband 554/604/633 nm) |
| Material System | H=TiO₂ (n=2.35) / L=SiO₂ (n=1.38) / Sub=glass (n=1.52) |
| Working Condition | Normal incidence, TE polarization, no dispersion |
| Optimization Rounds | 5 Rounds |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | -7.59 | ⭐ Fail | 53.7 | ⭐⭐ Poor | — | Single passband 633 nm baseline, sideband OD not met |
| 2 | 38.48 | ⭐ Fail | 62.4 | ⭐⭐⭐ Qualified | — | Dual FP cavity series, 604+633 nm, 604 nm T only 38% |
| 3 | 52.19 | ⭐ Fail | 60.8 | ⭐⭐⭐ Qualified | — | DBR system scan + SA, 604 nm T only 52% |
| 4 | 99.09 | ⭐⭐⭐⭐⭐ Excellent | 90.0 | ⭐⭐⭐⭐⭐ Excellent | — | **Optimal**: Reference C + PSO 13 groups, all 3 passbands T>99% |
| 5 | -897.72 | ⭐ Fail | 54.4 | ⭐⭐ Poor | — | FWHM broadening caused sideband collapse, OD=0.00 |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 4 (99.09 / 100, ⭐⭐⭐⭐⭐ Excellent)
- **Best Robustness Round**: Round 4 (90.0 / 100, ⭐⭐⭐⭐⭐ Excellent)
- **Overall Optimal Round**: Round 4 (FOM=99.09, RS=90.0)
- **Recommended Parameters**: 35-layer H/L alternating, [Air] → A1(2 pairs) → A_core(7 pairs) → M(5 matching) → B_core(5.5 pairs) → B2(2 pairs) → [Substrate], total thickness ~3.28 μm, thinnest 31.85 nm
- **Key Performance**: T_554=99.28%, T_604=99.09%, T_633=99.62%; FWHM: 554 nm=14.49 nm ✅, 604 nm=3.15 nm ⚠️, 633 nm=1.71 nm ⚠️; sideband 500–522 nm OD=2.17 ✅, 650–700 nm OD=3.09 ✅
- **Recommendation Rationale**: FOM near perfect (all passbands T>99%, all sidebands compliant, gaps <10%); RS outstanding (90.0); main weakness: 604/633 nm FWHM too narrow — a fundamental trade-off with this material system
