"""
build_interface.py
Constructs a Cu (FCC) / Nb (BCC) incoherent interface with Kurdjumov‑Sachs orientation:
(111)_FCC || (110)_BCC, [110]_FCC || [111]_BCC.
Outputs LAMMPS data file.
"""

from ase import Atoms
from ase.build import stack, surface
from ase.io import write
import numpy as np

def build_cu_nb_interface():
    # Placeholder: in real project, use Atomsk or custom Python
    # Create simple bilayer
    cu = surface('Cu', (1,1,1), layers=5, vacuum=0)
    nb = surface('Nb', (1,1,0), layers=5, vacuum=0)
    # Shift and combine
    interface = cu + nb
    write("Cu_Nb_interface.data", interface, format="lammps-data")
    print("Cu-Nb interface data file written.")

if __name__ == "__main__":
    build_cu_nb_interface()