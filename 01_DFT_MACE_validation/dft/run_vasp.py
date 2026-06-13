"""
run_vasp.py
Automatically runs VASP calculations for a list of atomic configurations.
Uses ASE to manage input files and subprocess calls.
"""

import os
import subprocess
import sys
from ase.io import read, write
from ase.calculators.vasp import Vasp
from ase.calculators.vasp import Vasp2
import yaml

# Load global config
with open("../../config/global_config.yaml", "r") as f:
    config = yaml.safe_load(f)

VASP_EXE = config.get("dft_settings", {}).get("vasp", {}).get("executable", "vasp_std")
DFT_DATA_DIR = config.get("paths", {}).get("dft_data_dir", "dft_data")

def run_single_config(config_dir, poscar_file):
    """Run VASP for a single configuration."""
    os.makedirs(config_dir, exist_ok=True)
    os.chdir(config_dir)
    
    # Copy INCAR, KPOINTS, POTCAR
    shutil.copy("../../INCAR", ".")
    shutil.copy("../../KPOINTS", ".")
    shutil.copy("../../POTCAR", ".")
    
    # Use ASE to run VASP (alternative: subprocess)
    atoms = read(poscar_file)
    calc = Vasp(encut=520, xc='PBE', ismear=1, sigma=0.2, ediff=1e-6,
                ediffg=-0.01, nsw=200, ibrion=2, isif=3, lreal='Auto')
    atoms.calc = calc
    try:
        energy = atoms.get_potential_energy()
        forces = atoms.get_forces()
        # Save results
        with open("results.yaml", "w") as f:
            yaml.dump({"energy": energy, "forces": forces.tolist()}, f)
    except Exception as e:
        print(f"VASP failed for {config_dir}: {e}")
    os.chdir("../../")

def main():
    # Assumes each config has its own directory with POSCAR
    configs = [d for d in os.listdir(DFT_DATA_DIR) if os.path.isdir(os.path.join(DFT_DATA_DIR, d))]
    for conf in configs:
        poscar = os.path.join(DFT_DATA_DIR, conf, "POSCAR")
        if os.path.exists(poscar):
            run_single_config(os.path.join(DFT_DATA_DIR, conf), poscar)

if __name__ == "__main__":
    main()