---
name: metalens design from leader 1
description: Transmissive or reflective metalens design via unit-cell RCWA lookup table, hyperbolic phase mapping, and angular-spectrum focusing validation. Covers LUT quality gates and diffraction-limited verification.
---
# Metalens design workflow

## Scenario
Transmissive or reflective metalens approaching diffraction-limited focusing. Discrete high-index nanopillars on a low-index substrate approximate a continuous hyperbolic phase profile under the local periodic approximation (LPA). Wavelength, focal length, NA, materials, and period are taken from the user brief.

## Workflow
1. Parameter specification: fix design wavelength, focal length, NA (or diameter), pillar material, substrate index, subwavelength period P (often ~0.5–0.8 λ₀), and pillar height h (target ≥ 2π phase coverage).
2. LUT construction: RCWA-scan pillar width over a fabrication-safe range (leave minimum gap and linewidth margins). Extract transmission phase and amplitude. Verify ≥ 2π phase span and minimum transmission above the acceptance threshold.
3. Hyperbolic phase mapping: compute φ(r) = −(2π/λ)(√(r² + f²) − f), wrap modulo 2π, and interpolate pillar width from the LUT. Enforce process minimum linewidth and gap constraints from the brief or fab rules.
4. Focusing validation: propagate the constructed near-field aperture via angular-spectrum method. Report FWHM, Strehl ratio, and focusing efficiency (power within a multiple of FWHM / total incident power).
5. Iterative correction: if Strehl or efficiency fails the brief, first increase pillar height or switch to higher-index material; then verify RCWA harmonic convergence (double harmonics, confirm phase shift is negligible).

## Key experience
1. LUT quality gates the entire design. Insufficient phase coverage or low transmission in part of the width range cannot be recovered by phase mapping alone.
2. LPA breaks down at the lens edge where pillar width changes rapidly. Monitor edge-ring performance separately from the paraxial region.
3. TE and TM require separate LUTs unless a square cross-section with verified polarization-insensitive response is used.
4. LUT-based design is preferred over direct full-device PSO because meta-atom optimization decouples from aperture-scale propagation.

## Notes
- Save LUT array, phase map, width map, and focal-plane intensity in a dedicated round folder. Use English axis labels for publication figures.
- Diffraction-limit comparison, Strehl, and efficiency targets come from the user brief, not from a fixed NA or wavelength.
