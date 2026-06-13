"""
run_candidate.py
Evaluates the best candidate composition (Co₁₅Cr₄₀Ni₂₀Fe₁₅Al₁₀)
by running full simulations and confirming negative γ.
"""

import subprocess
import numpy as np
import yaml
from compute_gamma import compute_gamma

def main():
    # Best composition from inverse design (as per manuscript)
    best_comp = [0.15, 0.40, 0.20, 0.15, 0.10]
    print("Evaluating candidate:", best_comp)
    
    # Compute γ using thermodynamic integration
    mean_gamma, std_gamma = compute_gamma(best_comp, n_runs=50)
    
    # Also run a nanocrystalline stability test (simplified)
    # In real code, we would call the 04_nanocrystalline pipeline.
    print(f"Gamma = {mean_gamma:.3f} ± {std_gamma:.3f} J/m²")
    if mean_gamma < 0:
        print("Candidate has negative grain boundary energy – success.")
    else:
        print("Candidate does not have negative γ – check parameters.")
    
    # Save final result
    with open("candidate_summary.txt", "w") as f:
        f.write(f"Composition: Co {best_comp[0]}, Cr {best_comp[1]}, Ni {best_comp[2]}, Fe {best_comp[3]}, Al {best_comp[4]}\n")
        f.write(f"γ = {mean_gamma:.4f} ± {std_gamma:.4f} J/m²\n")

if __name__ == "__main__":
    main()