"""
snapshots.py
Creates atomic snapshots of Cu-Nb interface for ED7 inset.
Uses ASE to visualise Cu (orange) and Nb (grey) spheres.
"""

import matplotlib.pyplot as plt
from ase.io import read
from ase.visualize.plot import plot_atoms

def main():
    # Read final structure (placeholder)
    # In real project, load from dump file.
    # Here create dummy atoms.
    from ase import Atoms
    cu_positions = [[i*0.2, j*0.2, 0] for i in range(10) for j in range(10)]
    nb_positions = [[i*0.2, j*0.2, 1.5] for i in range(10) for j in range(10)]
    atoms = Atoms(positions=cu_positions + nb_positions,
                  symbols=['Cu']*100 + ['Nb']*100,
                  cell=[2,2,3], pbc=True)
    
    fig, ax = plt.subplots(figsize=(1.18, 0.79))  # 30x20 mm
    plot_atoms(atoms, ax, radii=0.15, colors={'Cu':'orange', 'Nb':'#a9a9a9'})
    ax.set_title("Cu (orange) / Nb (grey)", fontsize=6)
    ax.axis('off')
    plt.tight_layout()
    plt.savefig("ED7_snapshot_inset.pdf")
    plt.close()
    print("ED7_snapshot_inset.pdf generated.")

if __name__ == "__main__":
    main()