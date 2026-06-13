# build_sigma3.py
import numpy as np
from ase.build import stack, surface
from ase.io import write
from pymatgen.core import Lattice, Structure
from pymatgen.analysis.grain_boundary import GrainBoundary

def build_sigma3(lattice_constant=3.52, repetitions=(1,1,2)):
    struct = Structure(Lattice.cubic(lattice_constant), ["Co"]*4, [[0,0,0],[0,0.5,0.5],[0.5,0,0.5],[0.5,0.5,0]])
    # Σ3 (111) twin
    gb = GrainBoundary.grain_boundary_from_parameters(
        struct, [1,1,1], [1,-1,0], [1,1,1], [1,-1,0],
        rotation_axis=[1,1,1], angle=60.0,
        boundary_plane=[1,1,1], gap=0.0, vacuum=10.0
    )
    atoms = gb.to_ase()
    atoms = atoms * repetitions
    write("sigma3_111.data", atoms, format="lammps-data")

if __name__ == "__main__":
    build_sigma3()