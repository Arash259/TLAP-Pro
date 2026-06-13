# 01_DFT_MACE_validation – DFT calculations and MACE potential training

This directory contains all scripts and input files to:
- Run DFT calculations (VASP) for training configurations.
- Train the MACE machine‑learned potential.
- Perform active learning to improve accuracy on grain boundaries.
- Generate parity plots (Extended Data Fig. 1) comparing MACE vs DFT energies and forces.

## Contents

- `dft/` : VASP input templates and Python wrappers.
- `mace_training/` : Training and active learning scripts.
- `parity_plots/` : Script to produce ED1 figure.

## Requirements

- VASP 6.x (for DFT calculations; optional if using pre‑computed data)
- PyTorch, MACE‑Torch, ASE, pymatgen (already in environment.yaml)
- Access to HPC for large‑scale DFT runs (8,200 configurations)

## Usage

1. Prepare DFT data (or download pre‑computed set).  
2. Run `python mace_training/train_mace.py` to train initial MACE model.  
3. Run `python mace_training/active_learning.py` to iteratively add uncertain configurations.  
4. Run `python parity_plots/plot_parity.py` to generate ED1.

All scripts read global configuration from `../../config/`.