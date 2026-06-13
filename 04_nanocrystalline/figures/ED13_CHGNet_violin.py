"""
ED13_CHGNet_violin.py
Generates Extended Data Figure 13: violin plot of final grain sizes from CHGNet (50 runs),
with mean line and statistics.
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

def main():
    df = pd.read_csv("../results_50CHGNet/all_sizes.csv")
    sizes = df['final_size_nm'].values
    mean_size = np.mean(sizes)
    std_size = np.std(sizes)
    
    plt.figure(figsize=(2.0, 3.0))
    vp = plt.violinplot([sizes], positions=[0], showmeans=False, showmedians=True)
    for pc in vp['bodies']:
        pc.set_facecolor('#90ee90')
        pc.set_alpha(0.6)
    plt.scatter(0, mean_size, color='green', marker='P', s=80, zorder=10, label='Mean')
    plt.axhline(8.0, color='black', linestyle='--', linewidth=1, label='Initial 8.0 nm')
    plt.xticks([0], ['CHGNet (50 runs)'], fontsize=8, rotation=45)
    plt.ylabel('Grain size (nm)', fontsize=9)
    plt.ylim(6, 9)
    plt.text(0.05, 8.8, f"mean={mean_size:.2f} nm", fontsize=7)
    plt.text(0.05, 8.5, f"±{std_size:.2f} nm", fontsize=7)
    plt.tight_layout()
    plt.savefig('ED13_CHGNet_violin.pdf')
    plt.close()
    print("ED13_CHGNet_violin.pdf generated.")

if __name__ == "__main__":
    main()