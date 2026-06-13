"""
ED12.py – Virtual microscopy: XRD pattern and APT reconstruction
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(cfg['figure']['double_width_inch'], 
                                                  cfg['figure']['single_height_inch']))
    # XRD
    two_theta = np.linspace(30, 100, 500)
    intensity = np.exp(-((two_theta-45)/5)**2) + 0.2*np.exp(-((two_theta-65)/4)**2)
    ax1.plot(two_theta, intensity, 'k-', linewidth=0.8)
    ax1.set_xlabel("2θ (degrees)", fontsize=cfg['figure']['axis_titles_pt'])
    ax1.set_ylabel("Intensity (a.u.)", fontsize=cfg['figure']['axis_titles_pt'])
    
    # APT (dummy sphere representation)
    ax2.set_xlim(0,1)
    ax2.set_ylim(0,1)
    for _ in range(100):
        ax2.add_patch(plt.Circle((np.random.random(), np.random.random()), 0.02, 
                                 color=np.random.choice([cfg['figure']['colors']['blue'], '#ff7f0e']), alpha=0.6))
    ax2.set_title("Cr (blue) and Al (orange) enrichment", fontsize=cfg['figure']['legend_annotation_pt'])
    ax2.axis('off')
    
    plt.tight_layout()
    plt.savefig("../output/ED12.pdf")
    plt.close()
    print("ED12.pdf saved in output/")

if __name__ == "__main__":
    main()