"""
run_sensitivity.py
Runs grain size detection on a set of nanocrystalline snapshots using all 180 parameter combinations.
Each combination is applied to 10 different snapshots.
"""

import pandas as pd
import subprocess
import os
import sys

def main():
    # Load parameter grid
    grid = pd.read_csv("sensitivity_grid.csv")
    # We assume we have 10 snapshots (e.g., from runs 0, 100, 200, ..., 900)
    snapshots = [f"../results_1000MACE/run_{i}/final_{i}.data" for i in range(0, 1000, 100)]
    results = []
    
    for idx, row in grid.iterrows():
        algo = row['algorithm']
        for snap_path in snapshots:
            run_id = os.path.basename(snap_path).split('.')[0].split('_')[1]
            out_file = f"temp_grain_{idx}_{run_id}.txt"
            # Call appropriate detection script
            if algo == "OVITO":
                cmd = f"python ../grain_detection/ovito_grain.py --input {snap_path} --output {out_file} --cutoff {row['cutoff_nm']} --min_grain {row['min_grain_nm']} --smooth {row['smooth_iter']}"
            elif algo == "PTM":
                cmd = f"python ../grain_detection/ptm_grain.py --input {snap_path} --output {out_file} --tolerance {row['ptm_tol_deg']} --min_grain {row['min_grain_nm']}"
            elif algo == "graph":
                cmd = f"python ../grain_detection/graph_cluster.py --input {snap_path} --output {out_file} --threshold {row['graph_threshold']} --min_cluster {row['graph_min_cluster']}"
            else:
                continue
            subprocess.run(cmd, shell=True, check=True)
            with open(out_file, "r") as f:
                size = float(f.read().strip())
            results.append({"algorithm": algo, "param_id": idx, "snapshot_run": run_id, "grain_size_nm": size})
    
    df_results = pd.DataFrame(results)
    df_results.to_csv("sensitivity_results.csv", index=False)
    print(f"Sensitivity analysis complete: {len(df_results)} measurements.")

if __name__ == "__main__":
    main()