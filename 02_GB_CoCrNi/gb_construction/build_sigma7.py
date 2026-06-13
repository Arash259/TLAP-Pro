"""
build_sigma7.py
Constructs a Σ7 (123)[111] symmetric tilt grain boundary in FCC CoCrNi.
Outputs a LAMMPS data file.
"""

import numpy as np
from pymatgen.core import Lattice, Structure
from pymatgen.analysis.grain_boundary import GrainBoundary
from ase.io import write

def build_sigma7(lattice_constant=3.52, repetitions=(1, 1, 2)):
    """
    Build Σ7 (123) grain boundary with tilt axis [111] and angle ~38.21°.
    Returns an ASE Atoms object.
    """
    # Create a simple FCC structure with 4 atoms (basis)
    coords = [[0, 0, 0], [0, 0.5, 0.5], [0.5, 0, 0.5], [0.5, 0.5, 0]]
    struct = Structure(Lattice.cubic(lattice_constant), ["Co"] * 4, coords)
    
    # Σ7 symmetric tilt boundary: rotation axis [111], angle = 2*arctan(√7/3) ≈ 38.21°
    angle = 2 * np.arctan(np.sqrt(7) / 3) * 180 / np.pi   # about 38.213°
    rotation_axis = [1, 1, 1]
    boundary_plane = [1, 2, 3]   # (123) plane
    
    gb = GrainBoundary.grain_boundary_from_parameters(
        struct,
        rotation_axis=rotation_axis,
        angle=angle,
        boundary_plane=boundary_plane,
        gap=0.0,
        vacuum=10.0,
        normalize_rotation=True
    )
    atoms = gb.to_ase()
    # Repeat in-plane to get a larger supercell
    atoms = atoms * repetitions
    return atoms

def main():
    atoms = build_sigma7()
    write("sigma7_123.data", atoms, format="lammps-data")
    print("Sigma7 data file written: sigma7_123.data")

if __name__ == "__main__":
    main()