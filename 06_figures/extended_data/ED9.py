"""
ED9.py – Multi‑method support bar chart for negative γ
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    methods = ['MACE', 'DFT-PBE', 'DFT-SCAN', 'CHGNet']
    gamma = [-0.12, -0.10, -0.11, -0.11]
    std = [0.03, 0.04, 0.05, 0.03]
    colors = [cfg['figure']['colors']['blue'], '#2ca02c', '#ff7f0e', '#800080']
    
    plt.figure(figsize=(cfg['figure']['single_width_inch'], cfg['figure']['single_height_inch']))
    plt.bar(methods, gamma, yerr=std, capsize=4, color=colors, edgecolor='black', linewidth=0.8)
    plt.axhline(0, color='black', linestyle='--', linewidth=0.5)
    plt.ylabel('γ (J m⁻²)', fontsize=cfg['figure']['axis_titles_pt'])
    plt.xticks(fontsize=cfg['figure']['tick_labels_pt'], rotation=15)
    plt.yticks(fontsize=cfg['figure']['tick_labels_pt'])
    plt.ylim(-0.15, 0)
    plt.tight_layout()
    plt.savefig("../output/ED9.pdf")
    plt.close()
    print("ED9.pdf saved in output/")

if __name__ == "__main__":
    main()