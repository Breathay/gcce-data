---
name: multilayer filter design from leader 1
description: Progressive multi-passband thin-film filter design via dual-stack FP coupling. Covers band-by-band expansion, HLH cavity coupling, FWHM-stopband tradeoffs, and staged PSO-SA optimization.
---
# Multilayer multi-passband filter design workflow

## Scenario
Multi-passband multilayer filter design under competing spectral constraints. Passband centers, bandwidth (FWHM), transmission targets, stopband OD, materials, and layer-count budget are taken from the user brief. Typical goals include high passband transmission, deep inter-band rejection, and fabricable thicknesses.

## Workflow
1. Single-passband foundation: start at a central (or primary) target wavelength with a dual-stack layout (short-wave and long-wave Bragg mirrors plus a matching layer). Validate one clear passband and key sideband rejection before adding channels.
2. Band-by-band expansion: add passbands sequentially, preferably expanding from the center outward. Each round adds only one cavity segment and adjacent HLH coupling layers (modest layer growth per stage).
3. HLH coupling control: tune the H-layer thickness in HLH couplers to balance inter-cavity isolation, passband peak transmission, and inter-band leakage. Search a fabrication-safe thickness window rather than a fixed value.
4. FWHM broadening: if FWHM falls below the brief requirement, reduce DBR period pairs or apply mild chirp. Accept moderate sideband relaxation when widening passbands.
5. Sideband recovery and balance: reinforce outer DBR pairs to restore stopband OD while preserving the required FWHM. Run final PSO-SA balance optimization and fabricability screening (minimum layer thickness and total stack height from fab rules).

## Key experience
1. Progressive band addition is mandatory. One-shot optimization of all passbands simultaneously fails because coupled cavity modes interfere unpredictably.
2. HLH H-layer thickness is the primary lever for inter-band leakage. Thicker H improves isolation but can suppress passband peaks.
3. FWHM and stopband OD are inversely coupled under a two-material stack. When they conflict, prioritize FWHM in the broadening phase, then recover OD with outer DBR reinforcement.
4. Skip and return: if a new passband fails stage acceptance after a few optimization rounds, skip it temporarily and advance other bands before revisiting.

## Notes
- Use TMM at the incidence angle specified in the brief (often normal incidence). Encode merit functions in optimizer tool parameters; do not hand-write optimization loops.
- Passband list, FWHM, T, and OD targets come from the user brief; do not hard-code a specific wavelength set or channel count.
