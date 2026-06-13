# TLAP Reproduction – Toward a Fourth Law of Thermodynamics

This repository contains the complete simulation and analysis framework to reproduce the results of the paper:

**"Toward a fourth law of thermodynamics: a thermodynamic least‑action principle for path selection in non‑equilibrium systems"**  
*Arash Yazdani*

The project implements the Thermodynamic Least‑Action Principle (TLAP) and validates it on grain boundaries in CoCrNi, NbMoTaW, Cu–Nb interfaces, and the Cahn‑Hilliard equation.

## System Requirements

- **OS**: Windows 10/11 (with WSL2 recommended for high‑performance computing) or native Windows with GNU Make, Python 3.9+, and LAMMPS.
- **Python packages**: see `requirements.txt`
- **Additional software**: LAMMPS (with GCMC and MACE support), OVITO (for grain detection), VASP (optional for DFT calculations).
- **Hardware**: HPC cluster recommended for 1000‑run nanocrystalline simulations.

## Quick Start (Windows)

1. Install [Miniconda](https://docs.conda.io/en/latest/miniconda.html) for Windows.
2. Open **Anaconda Prompt** (or any terminal with conda available).
3. Clone this repository:
   ```bash
   git clone https://github.com/Arash259/TLAP_repro.git
   cd TLAP_repro
4. Create the conda environment:
   ```bash
    conda env create -f environment.yaml
    conda activate tlap_env
5. Install LAMMPS (see 00_setup/install_lammps.sh adapted for Windows) or use a pre‑built binary.
6. Run the complete pipeline:
   ```bash
    make all

## Reproducing Figures
After all simulations are completed, run:

    ```bash
    - make figures
    - All main figures (1–3) and extended data figures (ED1–ED13) will be generated in 06_figures/.

## Citation
    - If you use this code in your research, please cite the original paper (details in paper/references.bib).

## Contact
    - Dr Arash Yazdani – arash.yazdani@example.edu



## 2. `LICENSE`

                    GNU GENERAL PUBLIC LICENSE
                       Version 3, 29 June 2007

 Copyright (C) 2007 Free Software Foundation, Inc. <https://fsf.org/>
 Everyone is permitted to copy and distribute verbatim copies
 of this license document, but changing it is not allowed.

... (full GPLv3 text) ...
(Note: The full GPLv3 text is omitted here for brevity, but the file should contain the complete license. You can copy it from https://www.gnu.org/licenses/gpl-3.0.txt)