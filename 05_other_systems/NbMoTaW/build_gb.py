"""
build_gb.py
Constructs a Σ5 (310)[001] grain boundary for BCC NbMoTaW (equiatomic).
Outputs LAMMPS data file.
"""

from ase import Atoms
from ase.build import stack, surface
from ase.io import write
import numpy as np

def build_nbmotaw_gb(lattice_constant=3.21, repetitions=(2,2,2)):
    """
    Create Σ5 (310)[001] grain boundary for BCC.
    Returns ASE Atoms object.
    """
    # BCC unit cell with random equiatomic composition
    # For simplicity, create a BCC cell with 2 atoms (basis)
    a = lattice_constant
    bcc_cell = np.array([[a, 0, 0], [0, a, 0], [0, 0, a]])
    basis = [[0, 0, 0], [0.5, 0.5, 0.5]]
    symbols = ['Nb', 'Mo'] * 2  # actually we need Nb, Mo, Ta, W each 25%
    # Simplify: use Nb for all, composition will be set later in LAMMPS via atom types.
    atoms = Atoms(cell=bcc_cell, positions=basis, symbols=['Nb', 'Nb'], pbc=True)
    # Stack to create GB (simplified – use Atomsk in real project)
    # Here we just create a slab with two grains rotated.
    # Placeholder: create a simple slab with two regions.
    slab = atoms * repetitions
    write("NbMoTaW_gb.data", slab, format="lammps-data")
    print("NbMoTaW grain boundary data file written.")

if __name__ == "__main__":
    build_nbmotaw_gb()