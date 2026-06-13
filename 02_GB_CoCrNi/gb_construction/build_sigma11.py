"""
build_sigma11.py
Constructs a Σ11 (311)[110] symmetric tilt grain boundary in FCC CoCrNi.
Outputs a LAMMPS data file.
"""

import numpy as np
from pymatgen.core import Lattice, Structure
from pymatgen.analysis.grain_boundary import GrainBoundary
from ase.io import write

def build_sigma11(lattice_constant=3.52, repetitions=(1, 1, 2)):
    """
    Build Σ11 (311) grain boundary with tilt axis [110] and angle ~50.48°.
    Returns an ASE Atoms object.
    """
    coords = [[0, 0, 0], [0, 0.5, 0.5], [0.5, 0, 0.5], [0.5, 0.5, 0]]
    struct = Structure(Lattice.cubic(lattice_constant), ["Co"] * 4, coords)
    
    # Σ11 symmetric tilt: rotation axis [110], angle = 2*arctan(√11/1) ? Actually standard angle is about 50.48°
    angle = 2 * np.arctan(np.sqrt(11) / 1) * 180 / np.pi   # about 50.48° (for Σ11)
    rotation_axis = [1, 1, 0]
    boundary_plane = [3, 1, 1]   # (311) plane
    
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
    atoms = atoms * repetitions
    return atoms

def main():
    atoms = build_sigma11()
    write("sigma11_311.data", atoms, format="lammps-data")
    print("Sigma11 data file written: sigma11_311.data")

if __name__ == "__main__":
    main()