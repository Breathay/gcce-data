---
name: beam splitter robustness evaluation from leader 2
description: Competitive evaluation of 2D arbitrary-energy beam splitters. Covers per-channel perturbation sensitivity, polarization balance under error, and fabrication-aware duty-cycle margins.
---
# Beam splitter robustness evaluation workflow

## Scenario
Robustness and competitive-evaluation phase for a 2D arbitrary-energy beam splitter candidate. After nominal channel efficiencies match the target allocation, verify that per-channel ratios and total efficiency survive geometric perturbations and polarization-specific fabrication errors. Wavelength, channel targets, period, and polarization set come from the user brief.

## Workflow
1. Channel sensitivity ranking: from the nominal supercell, compute ∂η/∂p for each duty-cycle (or width) parameter and each required TE/TM channel. Identify parameters that control multiple channels versus isolated channels.
2. Bidirectional perturbation testing: apply independent ±δ perturbations to the most sensitive geometric variables. Verify every channel remains within the brief's tolerance band and that no unintended channel gains power at the expense of others.
3. Polarization balance audit: compare TE and TM robustness separately. Flag designs where one polarization is fabrication-ready but the other collapses under the same δ.
4. Period and height margin check: perturb supercell period and grating height within process limits; confirm diffraction order assignment does not change and channel mapping remains valid.
5. Cross-group critique: document whether the rival over-fits target ratios at a single wavelength while channel balance degrades under perturbation, or over-smooths channels with poor nominal efficiency. File findings along fabrication sensitivity and physical consistency.

## Key experience
1. High-dimensional duty-cycle spaces hide correlated failure modes: perturbing one sub-unit can shift power into a channel the brief does not monitor unless all specified orders are re-evaluated.
2. Cross-shaped sub-units often trade off TE and TM sensitivity differently; polarization-averaged robustness scores can mask a single-polarization failure.
3. Multilayer phase errors propagate unevenly across channels; re-verify the multilayer baseline if grating-only perturbation results are inconsistent.
4. A design with marginally lower nominal channel error but flat sensitivity across all channels is preferable for fabrication.

## Notes
- Use identical 2D RCWA harmonic settings for nominal and perturbed runs. Save per-channel efficiency tables for cross-group comparison.
- Acceptance bands for channel error and total efficiency come from the user brief.
