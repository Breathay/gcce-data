---
name: metalens robustness evaluation from leader 2
description: Competitive evaluation of metalens focusing performance. Covers meta-atom dimension perturbation, LPA breakdown audit, Strehl and efficiency tolerance, and fabrication-aware linewidth margins.
---
# Metalens robustness evaluation workflow

## Scenario
Robustness and competitive-evaluation phase for a metalens candidate. After nominal focusing metrics (FWHM, Strehl ratio, efficiency) are reported, verify that performance survives perturbations of pillar width, height, and period, and that local-period-approximation breakdown at the lens edge does not dominate the focal spot. Wavelength, NA, focal length, and acceptance thresholds come from the user brief.

## Workflow
1. Meta-atom margin audit: identify regions where mapped pillar width approaches minimum linewidth or minimum gap. Flag edge rings where width changes rapidly per period—the primary LPA failure locus.
2. Bidirectional perturbation testing: apply ±δ to width and height independently at representative meta-atoms (on-axis, mid-radius, edge). Rebuild the aperture phase and re-propagate to the focal plane after each perturbation class.
3. Strehl and efficiency tracking: record focal-plane Strehl and focusing efficiency under each perturbation. Confirm values remain above the brief's thresholds.
4. Spectral or angular tolerance (if required): sweep wavelength or field angle over the brief's range and verify defocus and efficiency degradation stay within specification.
5. Cross-group critique: contrast whether the rival pursues extreme NA or phase coverage with linewidths below process capability, or over-constrains feature sizes with poor Strehl. File findings along fabrication sensitivity and optimization adequacy.

## Key experience
1. Edge meta-atoms dominate robustness more than paraxial cells; evaluate perturbations separately by radial zone.
2. Pillar height error shifts phase coverage globally; width error shifts it locally. Distinguish the two failure modes before adjusting the nominal design.
3. A LUT built with insufficient transmission margin cannot recover robustness by phase remapping alone.
4. A slightly lower nominal Strehl with uniform sensitivity across the aperture often outperforms a peak Strehl that collapses at the outer rings.

## Notes
- Keep RCWA settings for meta-atom re-simulation identical to the LUT construction protocol.
- Minimum linewidth, gap, and aspect ratio limits come from the brief or fab rules.
