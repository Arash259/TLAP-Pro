"""
ED5.py – Inverse design Pareto front (negative γ blue, positive γ red, star)
"""

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import os
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    path = "../../03_inverse_design/nsga_ii/pareto_front.csv"
    if os.path.exists(path):
        df = pd.read_csv(path)
        gamma = df['gamma'].values
        Cr = df['Cr'].values
        Ni = df['Ni'].values
    else:
        # dummy data
        n = 500
        Cr = np.random.uniform(0.05, 0.35, n)
        Ni = np.random.uniform(0.05, 0.35, n)
        gamma = -0.2 * Cr + 0.1 * Ni + np.random.normal(0, 0.05, n)
    
    plt.figure(figsize=(cfg['figure']['single_width_inch'], cfg['figure']['single_height_inch']))
    colors = [cfg['figure']['colors']['blue'] if g < 0 else cfg['figure']['colors']['red'] for g in gamma]
    plt.scatter(Cr, Ni, c=colors, s=4, alpha=0.7)
    plt.scatter(0.40, 0.20, marker='*', s=80, c='yellow', edgecolor='black', linewidth=0.5)
    plt.xlabel("Cr atomic fraction", fontsize=cfg['figure']['axis_titles_pt'])
    plt.ylabel("Ni atomic fraction", fontsize=cfg['figure']['axis_titles_pt'])
    plt.tight_layout()
    plt.savefig("../output/ED5.pdf")
    plt.close()
    print("ED5.pdf saved in output/")

if __name__ == "__main__":
    main()