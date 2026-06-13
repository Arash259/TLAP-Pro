"""
run_CHGNet_50.py
Same as run_1000_array.py but for CHGNet potential and only 50 runs.
"""

import subprocess
import os
import multiprocessing as mp
import yaml
import pandas as pd

def run_single_chgnet(run_id):
    res_dir = f"results_50CHGNet/run_{run_id}"
    os.makedirs(res_dir, exist_ok=True)
    os.chdir(res_dir)
    
    # Build nanocrystal
    subprocess.run(f"python ../../build_nanocrystal.py --seed {run_id} --output nanocrystal_initial.data", shell=True, check=True)
    
    # Use CHGNet potential – modify LAMMPS input accordingly
    with open("../../in.anneal.lmp", "r") as f:
        template = f.read()
    # Replace pair_style with CHGNet (requires plugin)
    template = template.replace("pair_style mace", "pair_style chgnet")
    template = template.replace("pair_coeff * * ../../00_setup/potentials/mace_coCrNi.model Co Cr Ni Fe Al", 
                                "pair_coeff * * ../../00_setup/potentials/chgnet_coCrNi.pth Co Cr Ni Fe Al")
    template = template.replace("${run_id}", str(run_id))
    with open("in.anneal.lmp", "w") as f:
        f.write(template)
    
    subprocess.run("lmp -in in.anneal.lmp", shell=True, check=True)
    subprocess.run(f"python ../../grain_detection/ovito_grain.py --input final_{run_id}.data --output grain_size.txt", shell=True, check=True)
    os.chdir("../../")

def main():
    n_runs = 50
    with mp.Pool(processes=4) as pool:
        pool.map(run_single_chgnet, range(n_runs))
    
    # Collect
    sizes = []
    for run_id in range(n_runs):
        fname = f"results_50CHGNet/run_{run_id}/grain_size.txt"
        if os.path.exists(fname):
            with open(fname, "r") as f:
                size = float(f.read().strip())
                sizes.append(size)
    df = pd.DataFrame({"final_size_nm": sizes})
    df.to_csv("results_50CHGNet/all_sizes.csv", index=False)
    print(f"CHGNet: mean final size = {df['final_size_nm'].mean():.2f} ± {df['final_size_nm'].std():.2f} nm")

if __name__ == "__main__":
    main()