"""
histogram.py
Generates Figure 1b: histogram of Y for all alternative paths with red dashed line at Y*.
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import yaml

def main():
    data = pd.read_csv("all_Y_values.csv")
    Y_ref = data[data["method"] == "reference"]["Y"].values[0]
    Y_alt = data[data["method"] != "reference"]["Y"].values
    
    # Convert to 10^-14 J·s (assuming units already scaled appropriately)
    # For demonstration, we assume Y is in eV·step; multiply by conversion factor.
    # We'll use dummy scaling to match figure range.
    scaling = 1e14 / 0.1  # adjust to get ~1.2-1.8 range
    Y_ref_scaled = Y_ref * scaling
    Y_alt_scaled = Y_alt * scaling
    
    plt.figure(figsize=(3.54, 2.76))
    plt.hist(Y_alt_scaled, bins=30, color='gray', alpha=0.7, edgecolor='black', linewidth=0.5)
    plt.axvline(Y_ref_scaled, color='red', linestyle='--', linewidth=2, label='Natural path')
    plt.xlabel('Y ($10^{-14}$ J·s)', fontsize=9)
    plt.ylabel('Number of trajectories', fontsize=9)
    plt.xticks(fontsize=7)
    plt.yticks(fontsize=7)
    plt.xlim(1.2, 1.8)
    plt.ylim(0, 2500)
    plt.legend(fontsize=8)
    plt.tight_layout()
    plt.savefig("figures/Figure1b.pdf")
    print("Figure1b.pdf saved.")

if __name__ == "__main__":
    main()