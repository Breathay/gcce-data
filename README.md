# Photonics-GCCE

Open-source materials accompanying the Photonics-GCCE manuscript: a hierarchical multi-agent framework for photonic inverse design based on group collaboration–compete evolution (GCCE).

This repository provides:

- An MCP (Model Context Protocol) server exposing Orchestrator coordination tools (`call_agent`, `call_leader`)
- System prompts for the Orchestrator and three specialist agents
- Dual-Leader experiential skill repositories for six photonic device categories
- Case-study data, plotting scripts, and publication figures
- Round-by-round design reports

Repository: https://github.com/Breathay/gcce-data

All commands below use [`uv`](https://docs.astral.sh/uv/). Install `uv` once if needed: https://docs.astral.sh/uv/getting-started/installation/

---

## Repository layout

```
gcce-data/
├── pyproject.toml                # Project metadata and dependencies (uv)
├── uv.lock                       # Locked dependency versions
├── mcp/
│   └── server.py                 # Photonics-GCCE Orchestrator MCP server (stdio)
├── prompts/
│   ├── prompt_orchestrator.md    # Orchestrator (Leader) system prompt
│   ├── prompt_material_agent.md
│   ├── prompt_optimization_agent.md
│   └── prompt_code_agent.md
├── skills/
│   ├── skills-leader1/           # Leader 1 experiential skills (6 devices)
│   └── skills-leader2/           # Leader 2 experiential skills (6 devices)
├── cases/                        # Benchmark data + plotting scripts
│   ├── README.md
│   ├── colors.py
│   ├── qBIC_design/
│   ├── multilayer_filter_design/
│   ├── perfect_anomalous_reflector/
│   ├── beam_splitter_design/
│   ├── doe_design/
│   └── metalens_design/
└── reports/                      # Final-round design reports (final*.md)
```

Device categories covered: quasi-BIC metasurface, multilayer filter, perfect anomalous reflector, 2D beam splitter, multi-level DOE, and metalens.

---

## System requirements

### Operating systems

| OS | Status |
|----|--------|
| Windows 10 / 11 (x86_64) | Tested |
| Linux (Ubuntu 22.04+, x86_64) | Supported |
| macOS 12+ (x86_64 / Apple Silicon) | Supported |

### Software dependencies

| Component | Version | Required for |
|-----------|---------|--------------|
| [uv](https://docs.astral.sh/uv/) | ≥ 0.9 | Environment management and script execution |
| Python | ≥ 3.12 (pinned via `.python-version`; managed by `uv`) | All Python tools |
| [FastMCP](https://github.com/jlowin/fastmcp) | ≥ 2.0 | `mcp/server.py` |
| NumPy | ≥ 1.24 | Case plotting / data scripts |
| Matplotlib | ≥ 3.7 | Case figure generation |
| SciPy | ≥ 1.10 | Metalens focal-spot recomputation only (`Fig5h-2_compute.py`) |

Dependencies are declared in `pyproject.toml` and locked in `uv.lock`. You do not need to install Python packages manually.

Optional host runtime (not bundled): an MCP-compatible LLM agent host that loads `mcp/server.py` over stdio and injects the prompts / skills. Electromagnetic solvers used in the manuscript (RCWA / TMM backends) are **not** included in this open-source release; scripts that import `RCWA_lib` or `TransferMatrix` require a separately configured EM tool chain and are not needed for the plotting demos below.

### Versions tested

| Item | Version |
|------|---------|
| OS | Windows 11 (build 10.0.26200) |
| Package manager | `uv` 0.9.5 |
| Python | 3.12.12 (`uv`-managed CPython) |
| Locked stack | See `uv.lock` (NumPy 2.x, Matplotlib 3.x, SciPy 1.x, FastMCP 2.x) |

### Hardware

| Use case | Hardware |
|----------|----------|
| MCP server + plotting demos | Standard desktop / laptop; no GPU required |
| Full electromagnetic re-simulation (optional, external solvers) | May benefit from multi-core CPU; GPU only if your EM backend requires it |

No non-standard hardware is required to install this repository or to run the included figure demos.

---

## Installation guide

### 1. Install `uv` (once per machine)

```bash
# Windows (PowerShell)
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"

# Linux / macOS
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Verify:

```bash
uv --version
```

### 2. Clone the repository

```bash
git clone https://github.com/Breathay/gcce-data.git
cd gcce-data
```

### 3. Sync the project environment

```bash
uv sync
```

This creates `.venv/`, installs Python 3.12 if needed, and installs all dependencies from `uv.lock`.

### 4. (Optional) Register the MCP server with your host

Point your MCP-compatible host at `mcp/server.py` with stdio transport. Example launch:

```bash
uv run python mcp/server.py
```

The process listens on standard input/output for MCP messages. Configure the host to load the system prompts under `prompts/` and the skill trees under `skills/skills-leader1` and `skills/skills-leader2` according to your dual-Leader setup.

### Typical install time

On a normal desktop computer (≈8-core CPU, 16 GB RAM, broadband network):

| Step | Typical time |
|------|----------------|
| Install `uv` | < 1 min |
| Clone repository | 1–3 min (depends on network; large binary case files) |
| `uv sync` | 1–3 min (first run; cached afterwards) |
| **Total** | **≈ 2–5 min** |

---

## Demo

The demos regenerate publication-style figures from the shipped case-study data. They do **not** require electromagnetic solvers. Run all commands from the repository root after `uv sync`.

### Demo 1 — quasi-BIC combined figure (recommended)

**Instructions**

```bash
uv run --directory cases/qBIC_design python plot_BIC_combined.py
```

**Expected output**

- Console: `Saved: BIC_combined.png`
- File: `cases/qBIC_design/BIC_combined.png` (five-panel figure: PB phase / wavelength, a2 and dx robustness spectra and Q-factor)

**Expected run time:** ≈ 5–15 s on a normal desktop.

### Demo 2 — beam-splitter SI figure

**Instructions**

```bash
uv run --directory cases/beam_splitter_design python plot_SI_figure.py
```

**Expected output**

- File: `cases/beam_splitter_design/SI_figure.png` (four-panel SI figure: channel efficiency, cavity heatmap, tolerance curves, sensitivity ranking)

**Expected run time:** ≈ 5–20 s.

### Demo 3 — DOE SI figure

**Instructions**

```bash
uv run --directory cases/doe_design python plot_SI_figure.py
```

**Expected output**

- File: `cases/doe_design/SI_figure.png`

**Expected run time:** ≈ 5–20 s.

### Demo 4 — anomalous-reflector robustness comparison

**Instructions**

```bash
uv run --directory cases/perfect_anomalous_reflector python plot_robust_combined.py
```

**Expected output**

- Console message indicating the combined summary figure was saved
- File: `cases/perfect_anomalous_reflector/robustness_summary_combined.png` (Leader A vs Leader B robustness panels)

**Expected run time:** ≈ 5–15 s.

### Demo 5 — MCP server smoke test

**Instructions**

```bash
uv run python mcp/server.py
```

**Expected output**

- Process starts and waits on stdio (no crash). Interrupt with `Ctrl+C`.
- When connected through an MCP host, tools `call_agent` and `call_leader` are listed.

**Expected run time:** Instantaneous startup (< 2 s). Full multi-agent design campaigns require an LLM host and are outside the scope of this offline demo.

---

## Instructions for use

### A. Reproduce manuscript figures from shipped data

1. From the repository root, ensure dependencies are synced: `uv sync`
2. Run the corresponding demo command with `uv run --directory cases/<case_name> python <script>.py` (see Demo section)
3. Compare the regenerated PNG against the committed figure in the same folder

Case-level notes and file inventories are documented in [`cases/README.md`](cases/README.md).

### B. Inspect design reports

Round reports for each device category are under `reports/` (e.g. `reports/BIC/final1.md` … `final5.md`). These summarize Leader outcomes per competition round and can be read directly—no computation required.

### C. Use skills and prompts with your agent host

1. Load `prompts/prompt_orchestrator.md` as the Leader system prompt.
2. Load the specialist prompts (`prompt_material_agent.md`, `prompt_optimization_agent.md`, `prompt_code_agent.md`) for the corresponding sub-agents.
3. Mount `skills/skills-leader1/` and `skills/skills-leader2/` as experiential skill repositories for the two competing Leaders.
4. Start the MCP server with `uv run python mcp/server.py` so the Orchestrator can call `call_agent` (sequential specialist delegation) and `call_leader` (inter-Leader strategy exchange).

Tool bodies in the open-source server return placeholders; a production host is expected to intercept and execute real dispatch, consistent with the manuscript Methods.

### D. Run the software on your own data

**Plotting / analysis scripts**

1. Place your tabular or array data in a case-style folder, matching the column layouts of the example CSVs / NPYs (see headers in each `cases/*/`).
2. Copy or adapt the nearest `plot_*.py` script; update input filenames and axis ranges as needed.
3. Keep `cases/colors.py` on `sys.path` (or copy the palette) for consistent ColorBrewer Set1 styling.
4. Run with `uv`:

```bash
uv run --directory path/to/your_case_dir python your_plot_script.py
```

**Multi-agent design on a new device brief**

1. Configure your MCP host with this repository’s prompts, skills, and `mcp/server.py` (launch via `uv run python mcp/server.py`).
2. Provide a natural-language design brief (wavelength band, FOM, fabrication constraints, materials).
3. Let the Orchestrator run the four-stage GCCE workflow: task elaboration → sequential specialist collaboration → dual-Leader competitive evaluation → skill accumulation.
4. Store simulation outputs in the host working directory and point subsequent `call_agent` messages to those file paths (sub-agents do not share memory).

**Re-running full EM simulations**

Scripts such as `perfect_anomalous_reflector/main.py`, `robust_leader*_data.py`, and `multilayer_filter_design/robust/robustness_analysis.py` depend on external RCWA / TMM libraries (`RCWA_lib`, `TransferMatrix`) that are not distributed here. To use them on your structures:

1. Install or point `EM_TOOLS_DIR` (or equivalent) to your local EM toolchain.
2. Edit geometry / material parameters in the script.
3. Run with `uv`, for example:

```bash
uv run --directory cases/perfect_anomalous_reflector python main.py
```

Without those solvers, use the precomputed data already under `cases/` for visualization and analysis.

---

## Citation

If you use this repository, please cite the Photonics-GCCE manuscript (citation to be updated upon publication).

---

## License

See the repository license file (if provided) or contact the authors for reuse terms covering skills, prompts, and data.
