---
name: beam splitter design from leader 1
description: Arbitrary-energy 2D beam splitter design via Q3D-SWS with sub-unit metagrating. Covers multi-channel efficiency targeting, high-dimensional joint optimization, and multi-round PSO-SA seeding.
---
# Two-dimensional arbitrary-energy beam splitter design workflow

## Scenario
Polarization-dependent arbitrary energy allocation among far-field diffraction channels. Typical platform: 2D dielectric metagrating on a spacer and aperiodic multilayer reflector. Wavelength, polarization set, channel targets, period, and material stack are taken from the user brief.

## Workflow
1. Multilayer baseline: design a Bragg-type high reflector plus decoupled phase-tuning layers for near-unity reflectance at all relevant diffraction angles. Two-dimensional gratings often need fewer Bragg pairs than 1D deflectors; choose N_HL from reflectance checks, not a fixed count.
2. Sub-unit parameterization: define a supercell of sub-structures whose period sets the propagating diffraction orders. Parameterize each sub-structure with duty-cycle (or width) variables that can realize rectangle or cross-like footprints.
3. FoM formulation: minimize Σ |η_actual − η_target| across the specified TE/TM channels at the design wavelength. Target ratios need not sum to 100%; the optimizer simultaneously maximizes total efficiency.
4. Multi-round PSO-SA: global search, then SA refinement with small step size. Re-seed PSO from the previous best solution for several rounds until mean channel error meets the brief.
5. Optional broadband pass: after single-wavelength convergence, add a weighted multi-wavelength FoM over a narrow band around the design wavelength if spectral smoothness is required.

## Key experience
1. Arbitrary energy splitting is an inverse energy-flow problem, not a gradient-phase problem. Q3D-SWS multilayer-grating coupling is essential for independent channel control.
2. High-dimensional search benefits more from iterative re-seeding than from a single oversized PSO population.
3. Grouped alternating optimization (fix multilayer → optimize grating duty cycles → reverse) breaks stagnation when joint search plateaus.
4. Depending on polarization and symmetry, some specular or high-order channels may be naturally suppressed; do not waste budget penalizing channels that the brief does not require.

## Notes
- Use 2D RCWA with sufficient harmonics for convergence at the chosen period and wavelength. Save channel efficiency tables and far-field maps for competitive evaluation.
- Per-channel and total-efficiency acceptance criteria come from the user brief.
