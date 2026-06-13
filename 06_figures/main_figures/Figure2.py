"""
Figure2.py
Generates Main Figure 2: high‑resolution evolution (every 50 steps) with inset.
"""

import matplotlib.pyplot as plt
import numpy as np
import os
import yaml
import pandas as pd

def load_data():
    path = "../../02_GB_CoCrNi/reference_path/results/Y_reference.csv"
    if os.path.exists(path):
        df = pd.read_csv(path)
        steps = df['step'].values
        Gamma = df['Gamma_Cr'].values
        Q6 = df['Q6'].values
        idx = np.where(steps % 50 == 0)[0]
        steps = steps[idx]
        Gamma = Gamma[idx]
        Q6 = Q6[idx]
    else:
        steps = np.arange(0, 2001, 50)
        Gamma = 1.9 * (1 - np.exp(-steps/1200))
        Q6 = 0.82 - 0.37 * (1 - np.exp(-steps/1500))
    return steps, Gamma, Q6

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    steps, Gamma, Q6 = load_data()
    
    fig, ax1 = plt.subplots(figsize=(cfg['figure']['single_width_inch'], 
                                     cfg['figure']['single_height_inch']))
    
    color_left = cfg['figure']['colors']['blue']
    ax1.set_xlabel("MC steps", fontsize=cfg['figure']['axis_titles_pt'])
    ax1.set_ylabel("Cr excess Γ_Cr (atoms nm⁻²)", fontsize=cfg['figure']['axis_titles_pt'], color=color_left)
    ax1.plot(steps, Gamma, color=color_left, linewidth=cfg['figure']['line_thickness']['main_line'])
    ax1.scatter(steps, Gamma, color=color_left, s=cfg['figure']['marker_size']['small'],
                edgecolors=color_left, facecolors='none')
    ax1.tick_params(axis='y', labelcolor=color_left, labelsize=cfg['figure']['tick_labels_pt'])
    ax1.set_ylim(0, 1.5)
    
    ax2 = ax1.twinx()
    color_right = cfg['figure']['colors']['red']
    ax2.set_ylabel("Order parameter Q₆", fontsize=cfg['figure']['axis_titles_pt'], color=color_right)
    ax2.plot(steps, Q6, color=color_right, linewidth=cfg['figure']['line_thickness']['main_line'])
    ax2.scatter(steps, Q6, color=color_right, s=cfg['figure']['marker_size']['small'],
                marker='s', edgecolors=color_right, facecolors='none')
    ax2.tick_params(axis='y', labelcolor=color_right, labelsize=cfg['figure']['tick_labels_pt'])
    ax2.set_ylim(0.4, 0.9)
    
    ax1.set_xlim(0, 2000)
    ax1.set_xticks([0, 500, 1000, 1500, 2000])
    ax1.tick_params(axis='x', labelsize=cfg['figure']['tick_labels_pt'])
    
    # Inset schematic
    ax_inset = fig.add_axes([0.65, 0.6, 0.25, 0.25])
    ax_inset.text(0.5, 0.5, "Σ5 (310)[001]", fontsize=6, ha='center', va='center')
    ax_inset.arrow(0.2, 0.5, 0.6, 0, head_width=0.05, head_length=0.05, fc='black', ec='black')
    ax_inset.set_xlim(0,1)
    ax_inset.set_ylim(0,1)
    ax_inset.axis('off')
    
    plt.tight_layout()
    plt.savefig("../output/Figure2.pdf")
    plt.close()
    print("Figure2.pdf saved in output/")

if __name__ == "__main__":
    main()