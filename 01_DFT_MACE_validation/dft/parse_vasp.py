"""
parse_vasp.py
Extracts energies and forces from VASP output files (OUTCAR, vasprun.xml).
Creates a dataset for MACE training.
"""

import os
import sys
import yaml
from ase.io import read
from ase.calculators.vasp import Vasp

def parse_outcar(outcar_path):
    """Parse OUTCAR to get final energy and forces."""
    from ase.io import read
    atoms = read(outcar_path, format='vasp-out')
    energy = atoms.get_potential_energy()
    forces = atoms.get_forces()
    return energy, forces

def convert_to_mace_format(config_dir, output_file):
    """Collect all DFT results into a single JSON/YAML file for MACE training."""
    all_data = []
    for subdir in os.listdir(config_dir):
        path = os.path.join(config_dir, subdir)
        if not os.path.isdir(path):
            continue
        outcar = os.path.join(path, "OUTCAR")
        if os.path.exists(outcar):
            e, f = parse_outcar(outcar)
            # Also need the atomic structure (POSCAR)
            atoms = read(os.path.join(path, "POSCAR"))
            all_data.append({
                "atoms": atoms,
                "energy": e,
                "forces": f.tolist()
            })
    with open(output_file, "w") as f:
        yaml.dump(all_data, f)
    print(f"Saved {len(all_data)} configurations to {output_file}")

if __name__ == "__main__":
    convert_to_mace_format("dft_data", "dft_dataset.yaml")