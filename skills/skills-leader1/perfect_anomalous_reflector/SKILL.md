---
name: perfect anomalous reflector design from leader 1
description: Q3D-SWS reflective anomalous deflector design combining aperiodic multilayer phase control with 1D metagrating. Covers energy-flow matching, multilayer-first sequencing, and PSO-SA co-optimization.
---
# Perfect anomalous reflector design workflow

## Scenario
Reflective anomalous deflection into a prescribed diffraction order using an all-dielectric quasi-3D subwavelength structure (Q3D-SWS): metagrating, spacer, and aperiodic multilayer stack on a substrate. Wavelength, deflection angle, polarization, and materials are taken from the user brief. Target high power in the desired anomalous order with specular and competing orders suppressed.

## Workflow
1. Multilayer-first design: establish a high-reflectivity Bragg mirror ((HL)^N H) plus decoupled phase-tuning layers before optimizing the grating. Independent control of φ₀ and φ₁ is required to shape in-plane energy flow.
2. Energy-flow matching: tune multilayer phases so the lateral Poynting flux distribution approaches the ideal A₁ and suppressed A₂ for the target deflection angle. Penalize designs that fail high reflectance at both normal and spacer propagation angles.
3. Grating initialization: set supercell period from the grating equation P = m·λ₀/sin(θ_r). Prefer gradient ridges for smaller angles and freeform widths for larger angles; choose unit count from the angle regime, not a fixed template.
4. Joint PSO-SA optimization: optimize grating widths, height, spacer thickness, and phase-tuning layer thicknesses jointly. Use PSO for global search, then SA for local refinement toward the brief's +1-order efficiency target.
5. Broadband and angular verification: confirm acceptable efficiency over the requested spectral window and incidence tolerance, not a hard-coded band.

## Key experience
1. Multilayer phase control precedes grating geometry. Optimizing the grating on an incorrect multilayer baseline traps the search in a suboptimal energy-flow configuration.
2. The spacer must be thick enough to suppress evanescent coupling while supporting only the intended propagating orders in the spacer.
3. Large-angle designs often require freeform grating widths; gradient approximations fail when symmetry constraints conflict with the required phase profile.
4. Grouped alternating optimization (fix multilayer → optimize grating → reverse) rescues convergence when many coupled variables stall in joint search.

## Notes
- Validate multilayer reflectance with TMM at 0° and θ_spacer = arcsin(sin(θ_r)/n_spacer). Enforce process minimum feature width from fab rules.
- Save convergence curves and order-resolved spectra for cross-group review.
