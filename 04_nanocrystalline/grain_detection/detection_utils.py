"""
detection_utils.py
Common utility functions for grain detection (e.g., atomic volume, conversion).
"""

import numpy as np

def atomic_volume(symbol, lattice_constant=3.52):
    """Return atomic volume in Angstrom^3 for FCC."""
    # For FCC, volume per atom = a^3/4
    return lattice_constant**3 / 4.0

def grain_diameter_from_cluster(n_atoms, atomic_vol):
    """Estimate spherical grain diameter from number of atoms."""
    vol = n_atoms * atomic_vol
    diameter_ang = 2.0 * (3.0 * vol / (4.0 * np.pi)) ** (1.0/3.0)
    return diameter_ang / 10.0  # to nm