---
name: multilayer filter robustness evaluation from leader 2
description: Competitive evaluation of multi-passband thin-film filters. Covers refractive-index fidelity, layer-thickness perturbation, stopband stability, and fabrication-aware spectral acceptance.
---
# Multilayer filter robustness evaluation workflow

## Scenario
Robustness and competitive-evaluation phase for a multi-passband multilayer filter candidate. After nominal spectral targets are met, audit whether passband transmission, FWHM, and stopband rejection survive deposition tolerances, index uncertainty, and inter-band coupling under perturbation. All wavelengths, passband set, and acceptance thresholds come from the user brief.

## Workflow
1. Index fidelity check: compare handbook or database refractive indices with wafer-level calibration data at every passband center and adjacent stopband edge. Flag mismatches that could shift passband edges or degrade OD.
2. Thickness sensitivity ranking: from the nominal stack, rank layers by ∂T/∂d at each passband and critical stopband. Prioritize bidirectional ±δ thickness perturbations on the top few sensitive layers, with δ from the deposition process.
3. Spectral perturbation sweep: re-simulate with perturbed thicknesses and, if needed, perturbed n(λ). Verify each passband remains above the brief's T threshold and inter-band gaps remain below the leakage limit.
4. Process-window selection: if any perturbation direction fails, move the nominal operating point toward a more conservative region (slightly wider FWHM or lower peak T) rather than accepting a brittle optimum.
5. Cross-group critique: document whether the rival design over-optimizes nominal peak T at the expense of sideband OD, or over-widens bands at the expense of inter-band isolation. File findings along fabrication sensitivity and physical consistency.

## Key experience
1. Ultra-thin layers in HLH couplers are often the first failure mode under thickness error; they dominate inter-band leakage more than outer DBR pairs.
2. FWHM and OD respond asymmetrically to perturbation. A design that barely meets OD at nominal may collapse under ±δ on a single coupling layer.
3. Index error shifts passband centers collectively; thickness error shifts them differentially. Distinguish the two before blaming optimization inadequacy.
4. A slightly lower nominal peak T with flat sensitivity across all passbands often outperforms a higher nominal T with sharp spectral cliffs.

## Notes
- Use the same TMM incidence angle and wavelength sampling grid for nominal and all perturbed runs.
- Minimum layer thickness and total stack height must satisfy fab rules from the brief; reject candidates that rely on sub-threshold layers.
