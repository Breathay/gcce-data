---
name: perfect anomalous reflector robustness evaluation from leader 2
description: Competitive evaluation of Q3D-SWS reflective anomalous deflectors. Covers order-efficiency perturbation, angular and spectral tolerance, energy-flow consistency, and fabrication-aware feature sizing.
---
# Perfect anomalous reflector robustness evaluation workflow

## Scenario
Robustness and competitive-evaluation phase for a reflective anomalous deflector candidate. After nominal +1-order efficiency is reported, verify that the claimed performance survives geometric perturbations, angular detuning, and spectral broadening, and that multilayer reflectance and energy-flow assumptions remain physically consistent. Wavelength, deflection angle, polarization, and efficiency targets come from the user brief.

## Workflow
1. Multilayer consistency audit: independently verify high reflectance at normal incidence and at the spacer propagation angle for the nominal stack. Reject candidates whose grating optimization assumed incorrect φ₀/φ₁ from a non-converged multilayer baseline.
2. Critical-feature identification: rank grating widths, height, spacer thickness, and phase-tuning layers by their impact on +1-order efficiency and competing-order leakage.
3. Bidirectional perturbation testing: apply ±δ to each critical geometric parameter (δ from lithography/etch rules). Confirm +1-order efficiency and specular/−1 suppression remain within the brief after every perturbation.
4. Angular and spectral tolerance: sweep incidence and wavelength over the ranges specified in the brief. Flag designs whose efficiency collapses outside a narrow cone or line.
5. Cross-group critique: contrast whether the rival over-pushes nominal efficiency with sub-minimum feature sizes, or over-conserves linewidth at the expense of order contrast. File findings along fabrication sensitivity and optimization adequacy.

## Key experience
1. Competing-order leakage is often more sensitive to perturbation than the target order itself; audit all specified orders, not only the anomalous channel.
2. Spacer thickness errors couple grating and multilayer phases; a perturbation that looks minor in the grating alone can shift the energy-flow balance substantially.
3. Large-angle designs show asymmetric angular tolerance; test both positive and negative incidence detuning.
4. A nominal efficiency slightly below the rival but stable across ±δ and angular sweep is fabrication-superior.

## Notes
- Keep RCWA harmonic truncation and wavelength sampling identical across nominal and perturbed simulations.
- Minimum feature width and aspect ratio limits come from the brief or fab records; do not accept structures that violate them even at peak nominal efficiency.
