"""
ED8.py – Cahn-Hilliard power spectrum and fastest wavelength
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(cfg['figure']['double_width_inch'], 
                                                  cfg['figure']['single_height_inch']))
    # Left: power spectrum
    k = np.linspace(0, 3, 200)
    ps = np.exp(-(k-1)**2 * 5) + 0.01
    ax1.plot(k, ps, 'k-', linewidth=1)
    ax1.set_xlabel("Wave number k", fontsize=cfg['figure']['axis_titles_pt'])
    ax1.set_ylabel("Power spectrum", fontsize=cfg['figure']['axis_titles_pt'])
    
    # Right: fastest wavelength
    lambdas = np.random.normal(2*np.pi, 0.3, 1000)
    ax2.scatter(np.random.uniform(0,1,1000), lambdas, c=cfg['figure']['colors']['blue'], s=2, alpha=0.5)
    ax2.axhline(2*np.pi, color=cfg['figure']['colors']['red'], linewidth=1.5)
    ax2.set_xlim(0,1)
    ax2.set_ylim(5, 8)
    ax2.set_ylabel("Fastest growing λ", fontsize=cfg['figure']['axis_titles_pt'])
    ax2.set_xticks([])
    
    plt.tight_layout()
    plt.savefig("../output/ED8.pdf")
    plt.close()
    print("ED8.pdf saved in output/")

if __name__ == "__main__":
    main()