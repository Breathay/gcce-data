---
name: DOE beam splitter design from leader 1
description: Multi-level aperiodic DOE beam splitter design via Gerchberg-Saxton phase optimization, height quantization, and far-field uniformity targeting. Covers efficiency-uniformity tradeoffs in free-form height profiles.
---
# Aperiodic DOE beam splitter design workflow

## Scenario
Multi-level diffractive optical element (DOE) that splits a monochromatic beam into multiple far-field orders with prescribed efficiency and uniformity. Wavelength, channel count, quantization levels, aperture, and substrate index are taken from the user brief, not fixed by this skill.

## Workflow
1. Requirement extraction: confirm channel count, diffraction angles, wavelength, aperture, quantization levels N_level, refractive index n_DOE, and acceptance thresholds for efficiency and uniformity (RMS, PV).
2. Phase optimization pipeline: target pattern → Gerchberg-Saxton (GS) phase retrieval → phase quantization → height conversion → far-field intensity calculation → metric evaluation. Execute steps sequentially; validate each stage before proceeding.
3. Seed exploration: GS convergence is seed-sensitive. On failure, vary randseed first; then adjust GS damping coefficient and iteration count.
4. Uniformity refinement: when total efficiency is high but uniformity lags, prioritize RMS/PV metrics in the acceptance check. Strongly coupled constraints across many orders require balanced weighting, not single-order maximization.
5. Report generation: save phase map, height profile, far-field intensity (heatmap and 1D cross-section), per-order efficiency bar chart, and a design summary figure.

## Key experience
1. Aperiodic height profiles break periodicity to enable asymmetric far-field patterns at the cost of a vastly enlarged design space. GS provides a feasible starting phase but rarely achieves final uniformity without quantization-aware refinement.
2. Efficiency and uniformity are partially antagonistic. A design with slightly lower total efficiency but near-unity channel uniformity often outperforms a higher-efficiency design with poor channel balance.
3. Physical units must remain consistent (length in meters, angle in radians) throughout the toolchain to avoid silent height-to-phase conversion errors.
4. One MCP tool step at a time: wait for each stage to return before invoking the next. Re-read the design reference on error rather than guessing parameters.

## Notes
- Store each optimization round in `<task>_round{N}/` with a structured `results.json` (design_type, wavelength, structure, performance fields).
- Acceptance thresholds for efficiency and uniformity come from the user brief; do not hard-code device-specific targets.
