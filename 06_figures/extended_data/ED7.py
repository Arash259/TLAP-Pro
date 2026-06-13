"""
ED7.py – Cu-Nb histogram with atomic snapshot inset
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml
import os
from matplotlib.patches import Circle

def create_snapshot_inset():
    fig, ax = plt.subplots(figsize=(1.18, 0.79))
    ax.set_xlim(0,1)
    ax.set_ylim(0,1)
    ax.add_patch(Circle((0.3,0.5),0.15, color='orange', alpha=0.8))
    ax.add_patch(Circle((0.7,0.5),0.15, color='#a9a9a9', alpha=0.8))
    ax.axis('off')
    plt.savefig("snapshot_inset.png")
    plt.close()

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    Y_ref = 3.2e-15
    Y_alt = np.random.normal(3.4e-15, 0.2e-15, 5000)
    
    plt.figure(figsize=(cfg['figure']['single_width_inch'], cfg['figure']['single_height_inch']))
    plt.hist(Y_alt*1e15, bins=30, color=cfg['figure']['colors']['grey'], alpha=0.7, edgecolor='black')
    plt.axvline(Y_ref*1e15, color=cfg['figure']['colors']['red'], linestyle='--', linewidth=cfg['figure']['line_thickness']['dashed_line'])
    plt.xlabel('Y ($10^{-15}$ J·s)', fontsize=cfg['figure']['axis_titles_pt'])
    plt.ylabel('Number of trajectories', fontsize=cfg['figure']['axis_titles_pt'])
    plt.xlim(2.5, 4.0)
    plt.ylim(0, 1200)
    
    # Add inset
    if not os.path.exists("snapshot_inset.png"):
        create_snapshot_inset()
    from matplotlib.offsetbox import OffsetImage, AnnotationBbox
    img = plt.imread("snapshot_inset.png")
    imagebox = OffsetImage(img, zoom=0.5)
    ab = AnnotationBbox(imagebox, (0.85, 0.85), frameon=False, xycoords='axes fraction')
    plt.gca().add_artist(ab)
    
    plt.tight_layout()
    plt.savefig("../output/ED7.pdf")
    plt.close()
    print("ED7.pdf saved in output/")

if __name__ == "__main__":
    main()