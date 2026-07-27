---
name: DOE beam splitter robustness evaluation from leader 2
description: Competitive evaluation of multi-level DOE beam splitters. Covers height-quantization sensitivity, per-order uniformity under etch error, index fidelity, and fabrication-aware phase-depth margins.
---
# DOE beam splitter robustness evaluation workflow

## Scenario
Robustness and competitive-evaluation phase for a multi-level DOE beam splitter candidate. After nominal total efficiency and channel uniformity are reported, verify that the far-field allocation survives height quantization error, refractive-index uncertainty, and etch-depth variation. Wavelength, channel count, quantization levels, and acceptance thresholds come from the user brief.

## Workflow
1. Index fidelity check: confirm n(λ) used in height-to-phase conversion against measured or deposition-calibrated data at the design wavelength. Recompute height profile if index mismatch exceeds the brief's tolerance.
2. Height perturbation ranking: identify whether RMS/PV uniformity or total efficiency is more sensitive to global etch-depth bias versus local height noise across quantization levels.
3. Bidirectional perturbation testing: apply a global depth offset (±δ_h) and, separately, level-wise perturbations within the quantization staircase. Re-evaluate per-order efficiency, RMS uniformity, and PV uniformity after each case.
4. Quantization margin audit: verify that intermediate phase levels retain sufficient depth separation after perturbation; flag designs where adjacent levels collapse under etch tolerance.
5. Cross-group critique: document whether the rival maximizes total efficiency with poor channel balance under perturbation, or over-smooths uniformity with low usable efficiency. File findings along fabrication sensitivity and physical consistency.

## Key experience
1. Global etch-depth bias shifts all channels coherently; local level error disproportionately affects high-spatial-frequency target patterns.
2. Uniformity metrics can improve nominally while individual channel ratios drift; audit per-order efficiencies, not only RMS/PV summaries.
3. GS phase solutions are seed-dependent; robustness evaluation must use the finalized quantized height map, not an intermediate continuous phase.
4. A design with slightly lower nominal efficiency but stable uniformity across ±δ_h is fabrication-superior for multi-order splitters.

## Notes
- Maintain consistent length units (meters) and angle units (radians) across all perturbed re-evaluations.
- Efficiency and uniformity acceptance thresholds come from the user brief; do not hard-code device-specific values.
