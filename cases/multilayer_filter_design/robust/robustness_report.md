# Multilayer triple-passband (35-layer) robustness analysis report

## Analysis subject
- Structure: 35-layer triple-passband (554/604/633 nm) optimal design
- Nominal performance: 554 nm (99.40%), 604 nm (98.09%), 633 nm (99.01%) peak T
- Materials: H (n=2.35), L (n=1.38), substrate (n=1.52), air (n=1.0)

## 1. Thickness uniformity analysis

### Statistical results (100 random samples, mean ± std)

| Error level | Passband | Center wavelength (nm) | Peak T (%) |
|:--------:|:----:|:-----------:|:--------:|
| ±1% | 554 nm | 553.78±1.22 | 99.43±0.47 |
| ±1% | 604 nm | 604.22±0.96 | 98.32±1.08 |
| ±1% | 633 nm | 633.06±1.10 | 98.03±1.15 |
| **±2%** | 554 nm | **553.29±2.20** | **98.10±2.15** |
| **±2%** | 604 nm | **603.84±1.71** | **97.60±2.01** |
| **±2%** | 633 nm | **632.70±2.08** | **97.31±2.47** |
| ±5% | 554 nm | 552.93±5.70 | 90.39±11.24 |
| ±5% | 604 nm | 603.26±4.33 | 93.84±6.13 |
| ±5% | 633 nm | 632.97±5.31 | 91.64±8.75 |

**Analysis**:
- ±1% error: center wavelength drift ~1 nm, T drop ~1% (stable performance)
- ±2% error: center wavelength drift ~2 nm, T drop ~2% (acceptable range)
- ±5% error: center drift ~5 nm, T fluctuation ~10% (significant degradation)

## 2. Per-layer sensitivity analysis

### Top 3 most sensitive layers

| Rank | Layer No. | Material | Thickness (nm) | Max ΔT from ±5% change |
|:---:|:----:|:----:|:--------:|:-----------------:|
| 1 | **Layer 11** | H | 153.84 | **11.72%** |
| 2 | Layer 21 | H | 113.66 | 8.68% |
| 3 | Layer 19 | H | 143.86 | 7.45% |

**Analysis**: The most sensitive layers are all H-material thick layers (>100 nm), located in the core regions of A_core and B_core. These layers have the greatest influence on FP cavity resonance conditions.

## 3. Critical layer (thinnest layer) targeted analysis

Thinnest 5 layers: Layer 27 (24.89 nm), Layer 23 (25.77 nm), Layer 16 (36.62 nm), Layer 18 (50.29 nm), Layer 12 (56.19 nm)

Scan of Layer 27 (thickness 24.89 nm, H) ±5 nm:
- Thickness variation has minor impact on the 554 nm and 633 nm passbands (ΔT < 3%)
- Larger impact on the 604 nm passband (ΔT ~5%)
- Center wavelength drift < 1 nm

## 4. Angular robustness analysis

| Angle | Pol. | 554 nm shift | 604 nm shift | 633 nm shift | 554 nm T | 604 nm T | 633 nm T |
|:---:|:----:|:---------:|:---------:|:---------:|:-------:|:-------:|:-------:|
| 0° | TE/TM | 0 nm | 0 nm | 0 nm | 99.4% | 98.1% | 99.0% |
| 2° | TE | 0 nm | 0 nm | 0 nm | 99.7% | 99.2% | 98.1% |
| 5° | TE | -0.5 nm | -0.5 nm | -0.5 nm | 99.7% | 99.3% | 97.1% |
| 5° | TM | -0.5 nm | -0.5 nm | -0.5 nm | 99.7% | 99.3% | 97.3% |
| 10° | TE | -2.0 nm | -2.5 nm | -3.0 nm | 100.0% | 97.7% | 96.6% |
| 10° | TM | -2.0 nm | -2.5 nm | -2.5 nm | 100.0% | 99.1% | 97.4% |

**Analysis**:
- Within 5°: all passband drifts ≤ 0.5 nm, peak T maintained > 97% (excellent angular stability)
- At 10°: drift 2-3 nm, T still > 96% (acceptable)
- TE/TM polarization difference within 10° is very small

## 5. Refractive index error analysis

| Case | 554 nm T | 604 nm T | 633 nm T | Max T drop |
|:----|:-------:|:-------:|:-------:|:---------:|
| Baseline (nH=2.35, nL=1.38) | 99.4% | 98.1% | 99.0% | - |
| nH=2.33, nL=1.36 | 99.8% | 98.9% | 98.9% | 0.1% |
| nH=2.37, nL=1.40 | 99.7% | 96.9% | 99.1% | 1.2% |
| nH=2.33, nL=1.40 | 98.7% | 97.8% | 99.0% | 0.7% |
| nH=2.37, nL=1.36 | 99.9% | 96.3% | 97.8% | **1.8%** |

**Analysis**: Under ±0.02 refractive index variation, the max T drop is only 1.8%, indicating that refractive index errors have minimal impact on performance.

## 6. Robustness score

| Scoring item | Max | Score | Description |
|:--------|:---:|:----:|:-----|
| Thickness error | 40 | **3.8** | ±2% error causes center drift ~2 nm (slightly exceeds ≤±1 nm standard) |
| Sensitivity | 25 | **0.0** | Most sensitive layer (Layer 11) with 5% change causes T change 11.72% > 5% |
| Angular stability | 20 | **20.0** | Passband drift ≤ 0.5 nm within 5° (≤ ±2 nm) |
| Refractive index stability | 15 | **15.0** | T drop < 3% under ±0.02 refractive index change |
| **Total score** | **100** | **38.8** | Insufficient sensitivity is the main deduction |

## 7. Improvement recommendations

1. **Reduce core layer sensitivity**: Optimize the thicknesses of Layer 11, Layer 21, and Layer 19 (the 3 most sensitive H layers) to move them away from the resonance critical point
2. **Increase symmetry**: The current structure is asymmetric, and the core HL layers are sensitive to errors; adding symmetric DBR pairs could improve robustness
3. **Angular stability requires no improvement**: This is already the strongest aspect (nearly zero drift within 5°)

## 8. File paths

| File | Path |
|:----|:-----|
| Robustness report | `Leader_A/robust/robustness_report.md` |
| Statistics data | `Leader_A/robust/summary_statistics.txt` |
| ±1% spectral overlay | `Leader_A/robust/thickness_uniformity_1pct.png` |
| ±2% spectral overlay | `Leader_A/robust/thickness_uniformity_2pct.png` |
| ±5% spectral overlay | `Leader_A/robust/thickness_uniformity_5pct.png` |
| Per-layer sensitivity | `Leader_A/robust/layer_sensitivity.png` |
| Thinnest layer scan | `Leader_A/robust/critical_layers_scan.png` |
| Angular robustness | `Leader_A/robust/angle_robustness.png` |
| Refractive index error | `Leader_A/robust/refractive_index_robustness.png` |
| Nominal spectrum | `Leader_A/robust/nominal_spectrum.png` |
