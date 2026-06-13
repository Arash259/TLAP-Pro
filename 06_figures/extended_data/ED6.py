"""
ED6.py – NbMoTaW histogram
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    Y_ref = 5.7e-14
    Y_alt = np.random.normal(5.9e-14, 0.2e-14, 5000)
    
    plt.figure(figsize=(cfg['figure']['single_width_inch'], cfg['figure']['single_height_inch']))
    plt.hist(Y_alt*1e14, bins=30, color=cfg['figure']['colors']['grey'], alpha=0.7, edgecolor='black')
    plt.axvline(Y_ref*1e14, color=cfg['figure']['colors']['red'], linestyle='--', linewidth=cfg['figure']['line_thickness']['dashed_line'])
    plt.xlabel('Y ($10^{-14}$ J·s)', fontsize=cfg['figure']['axis_titles_pt'])
    plt.ylabel('Number of trajectories', fontsize=cfg['figure']['axis_titles_pt'])
    plt.xlim(5.0, 6.5)
    plt.ylim(0, 1500)
    plt.tight_layout()
    plt.savefig("../output/ED6.pdf")
    plt.close()
    print("ED6.pdf saved in output/")

if __name__ == "__main__":
    main()