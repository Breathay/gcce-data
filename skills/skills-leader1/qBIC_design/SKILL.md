---
name: qBIC structural design from leader 1
description: General workflow for quasi-BIC metasurface design via dual-path competition. Covers geometry selection, material-geometry fusion, parameter scanning, and terminal validation.
---
# qBIC structural design workflow

## Scenario
Quasi-BIC metasurface design via dual-path competitive evolution. One path explores structural geometry innovation, the other explores material selection and robustness. After collision and fusion, both paths converge and jointly refine the design.

## Workflow
1. Geometry-first exploration: begin with a geometry that maximizes in-plane symmetry breaking (e.g., square hole over circular hole). The stronger the symmetry breaking, the higher the attainable Q factor.
2. Material-geometry fusion: after the first competition round, each path absorbs the other’s strength. The geometry path adopts the rival’s high-index material, the material path adopts the rival’s symmetry-breaking geometry. Both independently converge to the same fused structure.
3. Primary parameter scanning: scan the dominant control parameter (the one directly governing radiative loss) across its full valid range. The Q factor typically follows a monotonic trend with this parameter.
4. Fine-grid confirmation: fill intermediate grid points to verify monotonicity and rule out local extrema. If the simulation tool constrains the parameter grid, verify that the existing resolution is sufficient.
5. Terminal validation: select a fabrication-friendly operating point within the high-performance window. Perform bidirectional perturbation testing on all critical geometric parameters to establish process tolerance.

## Key experience
1. Geometry selection is the first-order determinant of Q. Symmetry breaking strength dominates over material index in setting the Q upper bound.
2. A temporary performance regression after fusion is structurally necessary. The correct design path may initially underperform a locally optimized but globally incorrect path.
3. Monotonic parameter trends simplify optimization. When the key parameter exhibits a strict monotonic relationship with performance, the global optimum lies at one boundary of the valid range.
4. Fabrication constraints must be integrated at the terminal stage, not prematurely. Prematurely imposing fabrication limits narrows the exploration space and may exclude the global optimum.

## Notes
- Verify RCWA convergence at each stage. Narrow-band fine scan (200 points around peak) is essential for accurate Q extraction.
- The fusion step is mandatory. Isolated single-path optimization cannot reach the global optimum.