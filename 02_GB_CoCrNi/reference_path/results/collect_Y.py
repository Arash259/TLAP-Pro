"""
collect_Y.py
Collects Y values from all alternative trajectories (umbrella and steering)
and the reference path. Saves a single CSV file with all Y.
"""

import os
import pandas as pd
import glob

def collect_Y_from_directory(dir_path, method_name):
    Y_list = []
    for file in glob.glob(os.path.join(dir_path, "Y_*.txt")):
        with open(file, "r") as f:
            Y = float(f.read().strip())
            Y_list.append(Y)
    df = pd.DataFrame({"Y": Y_list, "method": method_name})
    return df

def main():
    ref_Y = pd.read_csv("../reference_path/results/Y_integral.txt", header=None, names=["Y"])
    ref_df = pd.DataFrame({"Y": ref_Y["Y"], "method": "reference"})
    
    umbrella_df = collect_Y_from_directory("../alt_paths/umbrella_sampling/results_umbrella", "umbrella")
    steering_df = collect_Y_from_directory("../alt_paths/chem_steering/results_steering", "steering")
    
    all_Y = pd.concat([ref_df, umbrella_df, steering_df], ignore_index=True)
    all_Y.to_csv("all_Y_values.csv", index=False)
    print(f"Total Y values collected: {len(all_Y)}")

if __name__ == "__main__":
    main()