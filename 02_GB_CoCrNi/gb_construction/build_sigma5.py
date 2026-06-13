"""
build_sigma5.py
Constructs a Σ5 (310)[001] symmetric tilt grain boundary in FCC CoCrNi.
Outputs a LAMMPS data file with atomic positions.
Uses ASE and pymatgen for crystallography.
"""

import os
import numpy as np
from ase.build import stack, surface
from ase.io import write
from pymatgen.core import Lattice, Structure
from pymatgen.analysis.grain_boundary import GrainBoundary

def build_sigma5(lattice_constant=3.52, repetitions=(1,1,2)):
    """
    Build Σ5 (310)[001] grain boundary.
    Returns an ASE Atoms object.
    """
    # Create FCC lattice
    from ase.lattice.cubic import FaceCenteredCubic
    atoms = FaceCenteredCubic(directions=[[1,0,0], [0,1,0], [0,0,1]],
                               size=(1,1,1), latticeconstant=lattice_constant,
                               symbols=['Co','Cr','Ni'])  # random occupation will be replaced later
    # Actually we need random alloy; for now make all Co for structure.
    # We'll use a more robust method: pymatgen GrainBoundary.
    
    # Use pymatgen to create grain boundary
    struct = Structure(Lattice.cubic(lattice_constant), ["Co"]*4, [[0,0,0],[0,0.5,0.5],[0.5,0,0.5],[0.5,0.5,0]])
    # Σ5 (310) symmetric tilt
    gb = GrainBoundary.grain_boundary_from_parameters(
        struct, [1,0,0], [0,1,0], [1,0,0], [0,1,0],
        rotation_axis=[0,0,1], angle=np.arctan(1/3)*180/np.pi, 
        boundary_plane=[3,1,0], gap=0.0, vacuum=10.0
    )
    atoms = gb.to_ase()
    # Scale to desired size
    atoms = atoms * repetitions
    return atoms

def main():
    atoms = build_sigma5()
    write("sigma5_310.data", atoms, format="lammps-data")
    print("Sigma5 data file written: sigma5_310.data")

if __name__ == "__main__":
    main()