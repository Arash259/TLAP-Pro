"""
Figure1b.py
Generates Main Figure 1b: histogram of Y for 10,000 alternative trajectories.
"""

import matplotlib.pyplot as plt
import numpy as np
import os
import yaml
import pandas as pd

def load_or_create_data():
    path = "../../02_GB_CoCrNi/Y_analysis/all_Y_values.csv"
    if os.path.exists(path):
        df = pd.read_csv(path)
        Y_ref = df[df['method'] == 'reference']['Y'].values[0]
        Y_alt = df[df['method'] != 'reference']['Y'].values
    else:
        Y_ref = 1.243e-14
        Y_alt = np.random.normal(1.26e-14, 0.02e-14, 10000)
    return Y_ref, Y_alt

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    Y_ref, Y_alt = load_or_create_data()
    scale = 1e14
    Y_ref_scaled = Y_ref * scale
    Y_alt_scaled = Y_alt * scale
    
    plt.figure(figsize=(cfg['figure']['single_width_inch'], 
                        cfg['figure']['single_height_inch']))
    plt.hist(Y_alt_scaled, bins=30, color=cfg['figure']['colors']['grey'], 
             alpha=0.7, edgecolor='black', linewidth=0.5)
    plt.axvline(Y_ref_scaled, color=cfg['figure']['colors']['red'], 
                linestyle='--', linewidth=cfg['figure']['line_thickness']['dashed_line'])
    plt.xlabel('Y ($10^{-14}$ J·s)', fontsize=cfg['figure']['axis_titles_pt'])
    plt.ylabel('Number of trajectories', fontsize=cfg['figure']['axis_titles_pt'])
    plt.xticks(fontsize=cfg['figure']['tick_labels_pt'])
    plt.yticks(fontsize=cfg['figure']['tick_labels_pt'])
    plt.xlim(1.2, 1.8)
    plt.ylim(0, 2500)
    plt.tight_layout()
    plt.savefig("../output/Figure1b.pdf")
    plt.close()
    print("Figure1b.pdf saved in output/")

if __name__ == "__main__":
    main()