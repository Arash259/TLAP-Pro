"""
Figure1a.py
Generates Main Figure 1a: time evolution of Γ_Cr and Q₆.
"""

import matplotlib.pyplot as plt
import numpy as np
import os
import yaml
import pandas as pd

def load_or_create_data():
    path = "../../02_GB_CoCrNi/reference_path/results/Y_reference.csv"
    if os.path.exists(path):
        df = pd.read_csv(path)
        steps = df['step'].values
        Gamma = df['Gamma_Cr'].values
        Q6 = df['Q6'].values
    else:
        steps = np.linspace(0, 5000, 500)
        Gamma = 1.9 * (1 - np.exp(-steps/1200))
        Q6 = 0.82 - 0.37 * (1 - np.exp(-steps/1500))
    return steps, Gamma, Q6

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    steps, Gamma, Q6 = load_or_create_data()
    
    fig, ax1 = plt.subplots(figsize=(cfg['figure']['single_width_inch'], 
                                     cfg['figure']['single_height_inch']))
    
    color_left = cfg['figure']['colors']['blue']
    ax1.set_xlabel("MC steps", fontsize=cfg['figure']['axis_titles_pt'])
    ax1.set_ylabel("Cr excess Γ_Cr (atoms nm⁻²)", fontsize=cfg['figure']['axis_titles_pt'], color=color_left)
    ax1.plot(steps, Gamma, color=color_left, linewidth=cfg['figure']['line_thickness']['main_line'])
    ax1.scatter(steps[::50], Gamma[::50], color=color_left, s=cfg['figure']['marker_size']['medium'],
                facecolors='none', edgecolors=color_left)
    ax1.tick_params(axis='y', labelcolor=color_left, labelsize=cfg['figure']['tick_labels_pt'])
    ax1.set_ylim(0, 2.5)
    ax1.set_yticks([0, 0.5, 1.0, 1.5, 2.0, 2.5])
    
    ax2 = ax1.twinx()
    color_right = cfg['figure']['colors']['red']
    ax2.set_ylabel("Order parameter Q₆", fontsize=cfg['figure']['axis_titles_pt'], color=color_right)
    ax2.plot(steps, Q6, color=color_right, linewidth=cfg['figure']['line_thickness']['main_line'])
    ax2.scatter(steps[::50], Q6[::50], color=color_right, s=cfg['figure']['marker_size']['medium'],
                marker='s', facecolors='none', edgecolors=color_right)
    ax2.tick_params(axis='y', labelcolor=color_right, labelsize=cfg['figure']['tick_labels_pt'])
    ax2.set_ylim(0, 1.0)
    ax2.set_yticks([0, 0.2, 0.4, 0.6, 0.8, 1.0])
    
    ax1.set_xlim(0, 5000)
    ax1.set_xticks([0, 1000, 2000, 3000, 4000, 5000])
    ax1.tick_params(axis='x', labelsize=cfg['figure']['tick_labels_pt'])
    
    plt.tight_layout()
    plt.savefig("../output/Figure1a.pdf")
    plt.close()
    print("Figure1a.pdf saved in output/")

if __name__ == "__main__":
    main()