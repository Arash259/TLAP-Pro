"""
active_learning.py
Performs active learning to improve MACE on grain boundaries.
Uses uncertainty (variance) to select new configurations for DFT.
"""

import os
import numpy as np
import yaml
import torch
from ase.io import read, write
from mace.calculators import MACECalculator
from mace.active_learning import ActiveLearningLoop

def main():
    with open("mace_config.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    # Initial model
    calc = MACECalculator(model_paths=["checkpoints/mace_best.model"], device="cpu")
    
    # Candidate configurations (e.g., from MC/MD snapshots)
    candidates = []
    for file in os.listdir("../../02_GB_CoCrNi/reference_path/results/"):
        if file.endswith(".dump"):
            atoms = read(file, index=":")
            candidates.extend(atoms)
    
    # Run active learning loop
    al = ActiveLearningLoop(
        calculator=calc,
        candidates=candidates,
        uncertainty_threshold=cfg["active_learning"]["uncertainty_threshold"],
        max_iterations=cfg["active_learning"]["max_iterations"],
        n_configs_per_iter=cfg["active_learning"]["n_configs_per_iter"],
        dft_runner="python ../../dft/run_vasp.py"   # external DFT runner
    )
    al.run()
    print("Active learning completed.")

if __name__ == "__main__":
    main()