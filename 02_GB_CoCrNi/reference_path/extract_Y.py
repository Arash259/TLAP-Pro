"""
extract_Y.py
Reads LAMMPS dump and log files, computes instantaneous values of E, S, N_i,
and integrates Y according to: Y = ∫ (T0*S - E + Σμ_i0 N_i) dt
Saves Y_reference.csv.
"""

import numpy as np
import pandas as pd
import yaml
from ase.io.lammpsrun import read_lammps_dump
from ase.calculators.lammps import LAMMPS

def compute_entropy(atoms, T):
    """Placeholder: in real project, use 2PT method or precomputed entropy."""
    # Here we simulate by returning a rough estimate.
    # In production, this would call external entropy calculator.
    return 0.1 * len(atoms)  # dummy value

def main():
    # Load config
    with open("../../config/global_config.yaml", "r") as f:
        config = yaml.safe_load(f)
    T0 = config["temperature_K"]
    mu_Cr0 = config["chemical_potentials_eV"]["Cr"]
    
    # Read dump file
    frames = read_lammps_dump("trajectory.dump", index=":")
    steps = []
    Y_vals = []
    for atoms in frames:
        step = atoms.info.get("step", 0)
        E = atoms.get_potential_energy()
        N_Cr = sum(1 for s in atoms.get_chemical_symbols() if s == "Cr")
        # Entropy calculation (simplified)
        S = compute_entropy(atoms, T0)
        integrand = T0 * S - E + mu_Cr0 * N_Cr
        steps.append(step)
        Y_vals.append(integrand)
    
    # Integrate using trapezoidal rule (assuming constant time step)
    dt = 0.5e-15 * 50  # 50 MD steps * 0.5 fs = 25 fs = 2.5e-14 s? Actually careful: each MC step = dt in code.
    # For simplicity, we assume step increment corresponds to constant delta_t.
    # We'll use step number as time index and convert later.
    Y_integral = np.trapz(Y_vals, steps) * 1e-3  # scaling factor (depends on actual time)
    
    df = pd.DataFrame({"step": steps, "integrand": Y_vals})
    df.to_csv("results/Y_reference.csv", index=False)
    with open("results/Y_integral.txt", "w") as f:
        f.write(f"{Y_integral}\n")
    print(f"Y_integral = {Y_integral} eV·step (convert to J·s later)")

if __name__ == "__main__":
    main()