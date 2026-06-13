"""
umbrella_run.py
Generates alternative trajectories using harmonic bias on Gamma_Cr.
Runs multiple windows with spring constants from 0.1 to 10 eV nm^4.
Outputs Y for each window.
"""

import os
import numpy as np
import subprocess
import yaml

def run_umbrella_window(target_gamma, k, window_id):
    """Run LAMMPS with umbrella bias on Cr excess."""
    # Modify LAMMPS input to include fix addforce or a bias potential.
    # Here we assume a custom LAMMPS fix 'bias' is available.
    bias_cmd = f"fix bias all addforce 0.0 0.0 0.0 # dummy"
    # In reality, we would compute Gamma_Cr on the fly and apply bias.
    # For the purpose of this project, we call a separate LAMMPS script.
    input_template = "in.umbrella.template"
    with open(input_template, "r") as f:
        content = f.read()
    content = content.replace("{{TARGET_GAMMA}}", str(target_gamma))
    content = content.replace("{{K}}", str(k))
    inp_file = f"umbrella_{window_id}.in"
    with open(inp_file, "w") as f:
        f.write(content)
    cmd = f"lmp -in {inp_file}"
    subprocess.run(cmd, shell=True, check=True)
    # Extract Y (simplified)
    os.system(f"python ../extract_Y.py --input trajectory_{window_id}.dump --output Y_{window_id}.txt")

def main():
    with open("../../../config/mc_md_params.yaml", "r") as f:
        params = yaml.safe_load(f)
    k_min = params["umbrella"]["k_min_eV_nm4"]
    k_max = params["umbrella"]["k_max_eV_nm4"]
    n_windows = 5000
    targets = np.linspace(0.0, 2.0, n_windows)
    ks = np.logspace(np.log10(k_min), np.log10(k_max), n_windows)
    
    for i, (g, k) in enumerate(zip(targets, ks)):
        run_umbrella_window(g, k, i)
        print(f"Window {i+1}/{n_windows} done")

if __name__ == "__main__":
    main()