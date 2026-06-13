"""
ED4.py – Phase diagram (C1, C2, C4 regions)
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    fig, ax = plt.subplots(figsize=(cfg['figure']['single_width_inch'], cfg['figure']['single_height_inch']))
    # Dummy region fills
    ax.fill_between([0.4, 0.6], -0.2, 0.1, color=cfg['figure']['colors']['light_grey'], alpha=0.5)
    ax.fill_between([0.6, 0.85], 0.0, 0.2, color=cfg['figure']['colors']['light_blue'], alpha=0.5)
    ax.fill_between([0.85, 1.0], 0.05, 0.3, color=cfg['figure']['colors']['light_red'], alpha=0.5)
    ax.plot([0.6, 0.85], [0.0, 0.05], 'k-', linewidth=1)
    ax.plot([0.85, 1.0], [0.05, 0.3], 'k--', linewidth=1)
    ax.scatter(0.88, 0.27, marker='*', s=80, color='white', edgecolor='black', linewidth=1)
    ax.set_xlabel("T/Tₘ", fontsize=cfg['figure']['axis_titles_pt'])
    ax.set_ylabel("μ_Cr – μ_Cr^bulk (eV)", fontsize=cfg['figure']['axis_titles_pt'])
    ax.set_xlim(0.4, 1.0)
    ax.set_ylim(-0.2, 0.3)
    ax.text(0.5, 0.08, 'C1', fontsize=8)
    ax.text(0.7, 0.15, 'C2', fontsize=8)
    ax.text(0.92, 0.2, 'C4', fontsize=8)
    
    plt.tight_layout()
    plt.savefig("../output/ED4.pdf")
    plt.close()
    print("ED4.pdf saved in output/")

if __name__ == "__main__":
    main()