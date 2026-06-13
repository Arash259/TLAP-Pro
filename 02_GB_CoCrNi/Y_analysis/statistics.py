"""
statistics.py
Computes statistics for Tables 1 and 2: min, max, range, standard deviation, CV.
"""

import pandas as pd
import numpy as np

def main():
    data = pd.read_csv("all_Y_values.csv")
    Y_ref = data[data["method"] == "reference"]["Y"].values[0]
    Y_alt = data[data["method"] != "reference"]["Y"].values
    
    min_alt = np.min(Y_alt)
    max_alt = np.max(Y_alt)
    range_val = max_alt - min_alt
    std = np.std(Y_alt)
    cv = std / Y_ref
    
    stats = {
        "Y*": Y_ref,
        "Y_min_alt": min_alt,
        "Y_max_alt": max_alt,
        "range": range_val,
        "std": std,
        "CV": cv
    }
    df_stats = pd.DataFrame([stats])
    df_stats.to_csv("Y_statistics.csv", index=False)
    print(df_stats)
    # Print in LaTeX table format
    print("\nLaTeX table snippet:")
    print(f"\\hline\nNatural & {Y_ref:.3f} & {min_alt:.3f} & {max_alt:.3f} & {range_val:.3f} & {std:.3f} & {cv:.3f} \\\\")

if __name__ == "__main__":
    main()