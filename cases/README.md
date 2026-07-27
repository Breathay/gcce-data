# Photonics-GCCE Case Study Data

This directory contains benchmark data, scripts, and figures for the six photonic device categories evaluated in the Photonics-GCCE manuscript. Each subdirectory holds the final-round experimental data and the plotting scripts used to generate the figures in the paper.

## Directory Structure

```
cases/
├── colors.py                         # Shared ColorBrewer Set1 palette
├── qBIC_design/                      # Ultrahigh-Q quasi-BIC metasurface
├── multilayer_filter_design/         # Multi-passband high-pass multilayer filter
├── perfect_anomalous_reflector/      # 1D perfect anomalous reflector
├── beam_splitter_design/             # 2D polarization-dependent beam splitter
├── doe_design/                       # Multi-level aperiodic DOE beam splitter
└── metalens_design/                  # Beam-focusing metalens
```

## Case Descriptions

### qBIC_design
Quasi-bound-state-in-the-continuum metasurface design targeting ultrahigh Q-factor with fabrication robustness. Data covers phase-wavelength dual-axis analysis (panel a), a2 robustness spectra and Q-factor (panels b-c), and dx robustness spectra and Q-factor (panels d-e).

### multilayer_filter_design
Multi-passband thin-film filter design via progressive band-by-band expansion with TMM simulation. Includes a dedicated `robust/` subdirectory with comprehensive robustness analysis: thickness uniformity (1%, 2%, 5%), angle sensitivity, refractive index sensitivity, critical layer perturbation, and nominal spectrum.

### perfect_anomalous_reflector
One-dimensional Q3D-SWS reflective anomalous deflector combining multilayer phase control with a metagrating. Contains bandwidth coarse and fine scans, robustness comparison between two Leader strategies (A and B), and combined robustness summary.

### beam_splitter_design
Two-dimensional arbitrary-energy beam splitter via cross-shaped sub-unit metagrating on aperiodic multilayer reflector. Contains final design parameters, cavity scan, robustness tolerance, and harmonic convergence data.

### doe_design
Multi-level aperiodic DOE beam splitter designed via Gerchberg-Saxton phase optimization. Includes Gerchberg-Saxton run traces, design evolution across rounds, round 5 parameter scan, seed robustness, spot efficiency evolution, and tolerance tests.

### metalens_design
Beam-focusing metalens designed via unit-cell RCWA lookup table. Contains final LUT arrays, width maps, focal spot computation, and LUT visualization.

## File Types

| Extension | Content |
|-----------|---------|
| `.csv`    | Tabular data (scans, robustness, evolution, statistics) |
| `.py`     | Plotting and data generation scripts |
| `.png`    | Generated figures |
| `.json`   | Design parameters and robustness summaries |
| `.npy`    | NumPy binary arrays (LUTs, robustness data) |
| `.npz`    | Compressed NumPy archives (focal spots) |
| `.txt`    | Spectrum data and summary statistics |
| `.md`     | Robustness reports |

## Usage

From the repository root (after `uv sync`), run plotting scripts with `uv`:

```bash
uv run --directory cases/qBIC_design python plot_BIC_combined.py
```

The shared color palette is in `colors.py` at the cases root. Scripts expect to execute with their case directory as the working directory (`uv run --directory` handles this).
