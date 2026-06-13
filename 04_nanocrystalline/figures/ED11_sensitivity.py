"""
ED11_sensitivity.py
Generates Extended Data Figure 11: scatter plot of grain size reduction
for 180 parameter combinations (each point mean of 10 runs) with error bars.
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def main():
    df = pd.read_csv("../sensitivity_analysis/sensitivity_results.csv")
    # Compute per combination mean and std
    grouped = df.groupby('param_id')['grain_size_nm'].agg(['mean', 'std']).reset_index()
    # Compute reduction
    grouped['reduction_nm'] = 8.0 - grouped['mean']
    grouped['reduction_std'] = grouped['std']
    
    plt.figure(figsize=(3.54, 2.76))
    x = np.arange(len(grouped))
    plt.errorbar(x, grouped['reduction_nm'], yerr=grouped['reduction_std'], fmt='o', color='gray', 
                 markersize=3, alpha=0.5, capsize=2, capthick=0.5)
    plt.axhline(0.5, color='black', linestyle='--', linewidth=1)
    plt.xlabel('Parameter combination index', fontsize=9)
    plt.ylabel('Grain size reduction (nm)', fontsize=9)
    plt.ylim(0.4, 0.6)
    plt.tight_layout()
    plt.savefig('ED11_sensitivity.pdf')
    plt.close()
    print("ED11_sensitivity.pdf generated.")

if __name__ == "__main__":
    main()