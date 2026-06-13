# 02_GB_CoCrNi – Grain boundary simulations for CoCrNi

This folder contains all inputs and scripts to:
- Build Σ5, Σ3, Σ7, Σ9, Σ11 grain boundaries.
- Run the reference (unbiased) path to obtain natural evolution (Figure 1a, Figure 2).
- Generate 10,000 alternative trajectories using umbrella sampling and chemical potential steering (Figure 1b).
- Compute the Yazdani functional Y and produce histograms and statistics (Tables 1–2).

## Contents

- `gb_construction/` : Python scripts to create GB structures for LAMMPS.
- `reference_path/` : Unbiased MC/MD simulation and Y extraction.
- `alt_paths/` : Two methods for generating alternative trajectories.
- `Y_analysis/` : Collection, histogram, and statistical analysis.
- `tables/` : LaTeX tables for the manuscript.

## Usage

1. Build all GBs: `python gb_construction/build_sigma5.py` (and similarly for others).
2. Run reference simulation: `cd reference_path && python run_reference.py`.
3. Run umbrella sampling and steering: `cd ../alt_paths/umbrella_sampling && python umbrella_run.py` and similarly for steering.
4. Analyse Y: `cd ../../Y_analysis && python collect_Y.py`, then `python histogram.py`, `python statistics.py`.
5. Generate tables: compile `tables/tables_1_2.tex` with LaTeX.

All scripts read global parameters from `../../config/global_config.yaml` and potentials from `../../config/potentials.yaml`.