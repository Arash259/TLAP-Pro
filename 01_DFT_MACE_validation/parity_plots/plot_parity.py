"""
plot_parity.py
Generates Extended Data Figure 1 (ED1): parity plots for energy and forces
comparing MACE predictions with DFT ground truth.
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml
from mace.calculators import MACECalculator
from ase.io import read

def load_dft_data(yaml_file):
    """Load DFT reference data from YAML."""
    with open(yaml_file, "r") as f:
        data = yaml.safe_load(f)
    energies = []
    forces = []
    atoms_list = []
    for entry in data:
        atoms_list.append(entry["atoms"])
        energies.append(entry["energy"])
        forces.append(np.array(entry["forces"]))
    return atoms_list, np.array(energies), forces

def compute_mace_predictions(atoms_list, model_path):
    """Compute MACE energies and forces."""
    calc = MACECalculator(model_paths=[model_path], device="cpu")
    e_pred = []
    f_pred = []
    for atoms in atoms_list:
        atoms.calc = calc
        e_pred.append(atoms.get_potential_energy())
        f_pred.append(atoms.get_forces())
    return np.array(e_pred), f_pred

def plot_parity(e_dft, e_mace, f_dft, f_mace, save_path="ED1_parity.pdf"):
    """Create side‑by‑side parity plots for energies and forces."""
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(3.54*2, 2.76))  # 90 mm width total, each ~45 mm
    
    # Energy plot
    ax1.scatter(e_dft, e_mace, c='gray', s=2, alpha=0.5)
    lim_e = [min(e_dft.min(), e_mace.min()), max(e_dft.max(), e_mace.max())]
    ax1.plot(lim_e, lim_e, 'r--', linewidth=1)
    ax1.set_xlabel("DFT energy (eV/atom)", fontsize=9)
    ax1.set_ylabel("MACE energy (eV/atom)", fontsize=9)
    mae_e = np.mean(np.abs(e_mace - e_dft))
    ax1.text(0.05, 0.95, f"MAE = {mae_e*1000:.1f} meV/atom", transform=ax1.transAxes, fontsize=7, verticalalignment='top')
    
    # Force plot (flatten all force components)
    f_dft_flat = np.concatenate([f.ravel() for f in f_dft])
    f_mace_flat = np.concatenate([f.ravel() for f in f_mace])
    ax2.scatter(f_dft_flat, f_mace_flat, c='gray', s=2, alpha=0.5)
    lim_f = [min(f_dft_flat.min(), f_mace_flat.min()), max(f_dft_flat.max(), f_mace_flat.max())]
    ax2.plot(lim_f, lim_f, 'r--', linewidth=1)
    ax2.set_xlabel("DFT force (meV/Å)", fontsize=9)
    ax2.set_ylabel("MACE force (meV/Å)", fontsize=9)
    mae_f = np.mean(np.abs(f_mace_flat - f_dft_flat)) * 1000  # to meV
    ax2.text(0.05, 0.95, f"MAE = {mae_f:.0f} meV/Å", transform=ax2.transAxes, fontsize=7, verticalalignment='top')
    
    plt.tight_layout()
    plt.savefig(save_path)
    plt.close()
    print(f"Parity plot saved to {save_path}")

def main():
    # Load DFT data (assuming already parsed)
    atoms_list, e_dft, f_dft = load_dft_data("../dft/dft_dataset.yaml")
    # Load MACE model
    e_mace, f_mace = compute_mace_predictions(atoms_list, "../mace_training/mace_final.model")
    plot_parity(e_dft, e_mace, f_dft, f_mace)

if __name__ == "__main__":
    main()