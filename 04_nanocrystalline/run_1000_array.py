"""
run_1000_array.py
Runs 1000 independent nanocrystalline annealing simulations using MACE.
Uses multiprocessing on Windows (or can be submitted to HPC).
"""

import subprocess
import os
import multiprocessing as mp
import sys
import yaml

def run_single(run_id):
    """Run one annealing simulation for a given run_id."""
    # Create results directory
    res_dir = f"results_1000MACE/run_{run_id}"
    os.makedirs(res_dir, exist_ok=True)
    os.chdir(res_dir)
    
    # Build nanocrystal with this seed
    build_cmd = f"python ../../build_nanocrystal.py --seed {run_id} --output nanocrystal_initial.data"
    subprocess.run(build_cmd, shell=True, check=True)
    
    # Copy and modify LAMMPS input (replace ${run_id})
    with open("../../in.anneal.lmp", "r") as f:
        template = f.read()
    inp = template.replace("${run_id}", str(run_id))
    with open("in.anneal.lmp", "w") as f:
        f.write(inp)
    
    # Run LAMMPS
    lmp_cmd = "lmp -in in.anneal.lmp"
    subprocess.run(lmp_cmd, shell=True, check=True)
    
    # Extract grain size from final dump
    extract_cmd = f"python ../../grain_detection/ovito_grain.py --input final_{run_id}.data --output grain_size.txt"
    subprocess.run(extract_cmd, shell=True, check=True)
    
    os.chdir("../../")
    print(f"Finished run {run_id}")

def main():
    # Load config
    with open("../../config/global_config.yaml", "r") as f:
        config = yaml.safe_load(f)
    n_runs = 1000
    n_cores = config.get("n_cores", 4)
    
    # Use multiprocessing pool
    pool = mp.Pool(processes=n_cores)
    pool.map(run_single, range(n_runs))
    pool.close()
    pool.join()
    
    # Collect all grain sizes into a single CSV
    import pandas as pd
    sizes = []
    for run_id in range(n_runs):
        fname = f"results_1000MACE/run_{run_id}/grain_size.txt"
        if os.path.exists(fname):
            with open(fname, "r") as f:
                size = float(f.read().strip())
                sizes.append({"run_id": run_id, "final_size_nm": size})
    df = pd.DataFrame(sizes)
    df.to_csv("results_1000MACE/all_sizes.csv", index=False)
    print(f"Collected {len(sizes)} grain sizes.")

if __name__ == "__main__":
    main()