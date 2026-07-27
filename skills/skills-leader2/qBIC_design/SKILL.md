---
name: qBIC robustness evaluation from leader 2
description: General workflow for evaluating quasi-BIC metasurface robustness. Covers perturbation testing strategy, tool constraints, and fabrication-aware terminal selection.
---
# qBIC robustness evaluation workflow

## Scenario
Robustness evaluation phase of quasi-BIC metasurface design. After the optimal parameter region is identified, the design undergoes systematic perturbation testing to verify tolerance against fabrication errors. Geometry family, materials, operating wavelength, and Q threshold are taken from the preceding design round / user brief.

## Workflow
1. Identify critical parameters: from the parameter scan data, rank geometric parameters by their impact on Q factor. The parameter with the steepest Q gradient is the most sensitive direction.
2. Bidirectional perturbation testing: apply independent ±δ perturbations to each critical geometric parameter, with δ set by the expected process variation (not a fixed absolute length). For symmetry-broken hole or pillar designs, include both the symmetry-breaking offset and the critical feature size.
3. Process window verification: confirm that all perturbed Q values remain above the target threshold from the brief. If any perturbation direction drops below the threshold, adjust the nominal operating point to a more conservative value.
4. Tool-aware refinement: before attempting intermediate grid points, verify whether the simulation tool supports them. If constrained to a fixed parameter grid, assess whether the existing resolution captures the trend adequately.

## Key experience
1. Different geometric parameters have different perturbation sensitivity. Symmetry-breaking offsets are often more robust than critical hole or gap sizes, which typically need tighter process control.
2. A fabrication-friendly nominal point (slightly away from the pure-performance optimum) often provides the best balance of Q and robustness.
3. Bidirectional testing is essential. Single-direction perturbation can be misleading if the Q response is asymmetric around the nominal point.
4. RCWA protocol consistency matters. The same harmonic truncation, wavelength sampling density, and peak extraction method must be used across all perturbation tests for valid comparison.

## Notes
- Choose perturbation magnitude from the intended fabrication process (e.g., EBL, DUV, etch bias). Different processes require different δ.
- Feature sizes have fabrication lower bounds from etch or lithography; do not push the nominal value below that bound.
- All perturbation Q values must stay above the target threshold for the design to be considered fabrication ready.
