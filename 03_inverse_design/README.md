# 03_inverse_design – Inverse design of alloy composition with negative γ

This folder implements an inverse design workflow to find a Co–Cr–Ni–Fe–Al composition with negative grain boundary energy (γ) at 800 K.

## Workflow

1. **Generate initial data** – evaluate 500 random compositions (5 at.% steps) using short MC/MD simulations to compute γ.
2. **Train Gaussian Process surrogate** – model γ as a function of composition.
3. **NSGA‑II optimization** – minimise γ and maximise stability (optional), using the GP for fast evaluation.
4. **Candidate evaluation** – run full, high‑accuracy simulations on the best candidates to confirm γ.
5. **Plot Pareto front** – generate Extended Data Figure 5.

## Files

- `gp_surrogate/generate_initial_data.py` – runs 500 simulations to create training set.
- `gp_surrogate/train_gp.py` – trains GP and saves model.
- `nsga_ii/objective.py` – defines objective function (γ).
- `nsga_ii/constraint.py` – composition sum = 1.
- `nsga_ii/nsga2_optimize.py` – runs NSGA‑II using pymoo.
- `candidate_evaluation/compute_gamma.py` – computes γ for a given composition using thermodynamic integration.
- `candidate_evaluation/run_candidate.py` – evaluates the best candidate (Co₁₅Cr₄₀Ni₂₀Fe₁₅Al₁₀).
- `figures/ED5_pareto.py` – generates scatter plot of negative vs positive γ compositions.

All scripts depend on `../../config/global_config.yaml` and `../../config/mc_md_params.yaml`.