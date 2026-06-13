# 04_nanocrystalline – Nanocrystalline stability test for negative‑γ alloy

This folder contains all scripts to:
- Build nanocrystalline samples (10 grains, initial size 8 nm).
- Run 1000 independent annealing simulations using MACE potential (10 ns at 800 K).
- Run 50 validation simulations using CHGNet potential.
- Perform sensitivity analysis (180 parameter combinations) on grain detection.
- Generate Figure 3a (violin + boxplot), Figure 3b (atomic snapshots), ED11 (sensitivity), ED13 (CHGNet validation).

## Files

- `build_nanocrystal.py` : creates a nanocrystalline structure via Voronoi method.
- `in.anneal.lmp` : LAMMPS input template for annealing.
- `run_1000_array.py` : runs 1000 independent simulations (parallel on Windows using multiprocessing or job array).
- `run_CHGNet_50.py` : same for CHGNet potential.
- `sensitivity_analysis/` : varies detection parameters.
- `grain_detection/` : three algorithms for grain size measurement.
- `figures/` : plotting scripts.

All simulations use the negative‑γ alloy composition Co₁₅Cr₄₀Ni₂₀Fe₁₅Al₁₀ unless noted.