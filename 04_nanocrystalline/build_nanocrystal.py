"""
build_nanocrystal.py
Creates a nanocrystalline sample with 10 grains of average diameter 8 nm.
Uses Voronoi tessellation (via Atomsk or ASE). Outputs a LAMMPS data file.
For Windows, we use a Python implementation based on ASE and voronoi.
"""

import numpy as np
from ase import Atoms
from ase.io import write
from scipy.spatial import Voronoi
import os

def generate_nanocrystal(n_grains=10, avg_diameter_nm=8.0, lattice_constant=3.52, composition=None, seed=None):
    """
    Build a nanocrystalline sample.
    Returns ASE Atoms object.
    """
    if composition is None:
        composition = {'Co':0.15, 'Cr':0.40, 'Ni':0.20, 'Fe':0.15, 'Al':0.10}
    if seed is not None:
        np.random.seed(seed)
    
    # Generate random grain centers within a cube of side length ~2*avg_diameter
    side = avg_diameter_nm * 2.0   # rough box size
    centers = np.random.rand(n_grains, 3) * side
    
    # Create a dense grid of points (simplified: we only need atoms at lattice positions)
    # For a real implementation, we would use a package like Atomsk.
    # Here we create a simple cubic lattice of atoms with random orientations per grain.
    # This is a placeholder – actual nanocrystal generation is complex.
    # We'll output a simple block of atoms with random composition and grain IDs.
    
    n_atoms_per_dim = int(side / lattice_constant)  # ~45 atoms per side
    total_atoms = n_atoms_per_dim**3
    x = np.linspace(0, side, n_atoms_per_dim)
    y = np.linspace(0, side, n_atoms_per_dim)
    z = np.linspace(0, side, n_atoms_per_dim)
    positions = []
    symbols = []
    grain_ids = []
    
    for xi in x:
        for yi in y:
            for zi in z:
                pos = np.array([xi, yi, zi])
                # Find nearest grain center
                dists = np.linalg.norm(centers - pos, axis=1)
                grain = np.argmin(dists)
                # Assign element based on composition
                rand = np.random.random()
                cum = 0.0
                elem = 'Co'
                for e, frac in composition.items():
                    cum += frac
                    if rand < cum:
                        elem = e
                        break
                positions.append(pos)
                symbols.append(elem)
                grain_ids.append(grain)
    
    atoms = Atoms(positions=positions, symbols=symbols, cell=[side, side, side], pbc=True)
    atoms.set_array('grain_id', np.array(grain_ids))
    return atoms

def main():
    import yaml
    with open("../../config/global_config.yaml", "r") as f:
        config = yaml.safe_load(f)
    seed = config.get("random_seed", 48231)
    atoms = generate_nanocrystal(seed=seed)
    write("nanocrystal_initial.data", atoms, format="lammps-data")
    print("Nanocrystal data file written: nanocrystal_initial.data")

if __name__ == "__main__":
    main()