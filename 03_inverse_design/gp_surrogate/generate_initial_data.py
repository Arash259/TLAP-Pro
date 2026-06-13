"""
generate_initial_data.py
Creates 500 random compositions (5 at.% steps) and runs short simulations
to compute grain boundary energy γ for each. Saves X_train.npy and y_train.npy.
"""

import numpy as np
import itertools
import random
import subprocess
import sys
import os
import yaml

def generate_compositions(step=5, n_samples=500):
    """
    Generate random compositions for 5 elements: Co, Cr, Ni, Fe, Al.
    Each element from 5% to 95% in steps of step%, sum = 100.
    """
    values = list(range(step, 100 - 4*step + 1, step))
    all_combs = []
    for comb in itertools.product(values, repeat=5):
        if sum(comb) == 100:
            all_combs.append([c/100.0 for c in comb])
    # If not enough, sample with replacement
    if len(all_combs) < n_samples:
        sampled = random.choices(all_combs, k=n_samples)
    else:
        sampled = random.sample(all_combs, n_samples)
    return np.array(sampled)

def run_simulation(composition, sim_id):
    """
    Runs a short MC/MD simulation for the given composition on Σ5 grain boundary.
    Returns calculated γ (J/m^2). Placeholder: actually calls LAMMPS + analysis.
    """
    # In production, we would write a LAMMPS input with the given composition,
    # run it, and parse γ from output.
    # Here we return a dummy value (negative/positive based on composition).
    # For demonstration, we create a simple model: γ = -0.2 * (Cr*Fe) + random noise.
    Cr = composition[1]
    Fe = composition[3]
    gamma = -0.2 * Cr * Fe + np.random.normal(0, 0.02)
    return gamma

def main():
    # Load config
    with open("../../config/global_config.yaml", "r") as f:
        config = yaml.safe_load(f)
    
    np.random.seed(config.get("random_seed", 48231))
    random.seed(config.get("random_seed", 48231))
    
    # Generate compositions
    X = generate_compositions(step=5, n_samples=500)
    y = []
    
    for i, comp in enumerate(X):
        gamma = run_simulation(comp, i)
        y.append(gamma)
        print(f"Sample {i+1}/500: comp={comp}, gamma={gamma:.4f}")
    
    np.save("X_train.npy", X)
    np.save("y_train.npy", np.array(y))
    print("Initial data saved to X_train.npy and y_train.npy")

if __name__ == "__main__":
    main()