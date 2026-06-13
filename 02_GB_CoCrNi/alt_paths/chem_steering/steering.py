"""
steering.py
Generates alternative trajectories by linearly ramping chemical potential of Cr
from 0 to -0.05 eV over the simulation.
"""

import subprocess
import yaml

def run_steering(mu_start, mu_end, n_steps, run_id):
    """Run LAMMPS with time-varying chemical potential."""
    # In LAMMPS, use 'fix gcmc' with variable 'mu_Cr' that changes every step.
    # We'll generate a LAMMPS script with a variable.
    script = f"""
    variable mu_Cr equal {mu_start} + (step/{n_steps})*({mu_end}-{mu_start})
    fix gcmc all gcmc 10 100 48231 800.0 0.0 0.0 species Co:Cr:Ni chem 0.0 v_mu_Cr 0.0
    run {n_steps}
    """
    with open(f"steering_{run_id}.in", "w") as f:
        f.write(script)
    subprocess.run(f"lmp -in steering_{run_id}.in", shell=True, check=True)

def main():
    with open("../../../config/mc_md_params.yaml", "r") as f:
        params = yaml.safe_load(f)
    mu_start = params["steering"]["mu_Cr_start_eV"]
    mu_end = params["steering"]["mu_Cr_end_eV"]
    n_steps = params["steering"]["n_steps"]
    for run_id in range(5000):
        run_steering(mu_start, mu_end, n_steps, run_id)

if __name__ == "__main__":
    main()