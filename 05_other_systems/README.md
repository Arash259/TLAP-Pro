# 05_other_systems – Validation of TLAP on additional systems

This folder contains simulations and analysis for three additional systems:

1. **NbMoTaW** (BCC refractory high‑entropy alloy) – Extended Data Figure 6
2. **Cu–Nb** (immiscible FCC/BCC interface) – Extended Data Figure 7
3. **Cahn‑Hilliard** (spinodal decomposition) – Extended Data Figure 8

## Contents

- `run_all.py` : run all three validations sequentially.
- `NbMoTaW/` : Σ5 grain boundary at 1500 K, generate 5000 alternative paths, compute Y.
- `Cu_Nb/` : Kurdjumov‑Sachs interface at 600 K, alternative paths, atomic snapshots.
- `Cahn_Hilliard/` : 2D phase‑field simulations, power spectrum, fastest wavelength.

## Usage

```bash
python run_all.py