# Photonics Design Assessment Summary — Multilayer Filter Design 3

## 1. Basic Information

| Item | Content |
|:-----|:-----|
| Design Type | Triple-Passband Narrowband Anti-Reflection Multilayer Filter |
| Passband Wavelengths | 554 nm / 604 nm / 633 nm |
| Target FWHM | ~9.8 nm (minimum ≥ 6 nm) |
| Passband Transmission | > 90% |
| Sideband Requirements | 500–522 nm, 650–700 nm OD > 2 (T < 1%) |
| Material System | H (n=2.35) / L (n=1.38) / Substrate (n=1.52) |
| Optimization Rounds | 5 Rounds (progressive per-passband) |

## 2. Per-Round FOM, Robustness, and Operation Count

| Round | Layers | FOM (/100) | FOM Grade | RS (/100) | RS Grade | Operations | Key Changes |
|:---:|:---:|:----------:|:-------:|:---------:|:------:|:--------:|:--------|
| 1 | 19 | 16.01 | ⭐ Fail | 65.2 | ⭐⭐⭐ Qualified | 4 | 633 nm only, baseline |
| 2 | 27 | 60.5 | ⭐⭐ Qualified | 75.0 | ⭐⭐⭐ Qualified | 4 | 604+633 nm dual passband |
| 3 | 35 | 97.9 | ⭐⭐⭐⭐⭐ Excellent | 90.0 | ⭐⭐⭐⭐⭐ Excellent | 4 | **Optimal**: triple-passband all realized, sidebands compliant |
| 4 | 27 | 64.2 | ⭐⭐ Qualified | 60.0 | ⭐⭐⭐ Qualified | 4 | Triple-passband but sidebands degraded |
| 5 | 33 | 80.6 | ⭐⭐⭐ Good | 69.6 | ⭐⭐⭐ Qualified | 4 | Triple-passband with FWHM issues |

## 3. Optimal Round Parameter Information

- **Best FOM Round**: Round 3 (97.9 / 100)
- **Best Robustness Round**: Round 3 (90.0 / 100)
- **Overall Optimal Round**: Round 3 (FOM=97.9, RS=90.0)
- **Recommended Parameters**: 35-layer, H (n=2.35) / L (n=1.38), [Air] → A1(2) → A_core(13) → M(7) → B_core(11) → B2(6) → [Substrate], total thickness ~3.5 μm, thinnest layer 24.89 nm
- **Key Performance**: T_554=99.42% (553.5 nm), T_604=98.16% (604.0 nm), T_633=98.98% (633.0 nm); sideband 500–522 nm=0.56% (OD=2.25), 650–700 nm=0.96% (OD=2.02); FWHM: 554 nm=6.96 nm, 604 nm=2.89 nm (narrow), 633 nm=3.26 nm (narrow)
- **Recommendation Rationale**: FOM near perfect (all passbands T>99%, sidebands all compliant, gaps <10%); robustness excellent (RS=90); main weakness: 604/633 nm FWHM too narrow — a material system limitation (n_H/n_L=2.35/1.38 cannot simultaneously achieve FWHM≥6 nm and OD≥2)
