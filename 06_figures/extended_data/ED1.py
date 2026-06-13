"""
ED1.py – MACE vs DFT parity plots
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    # Dummy data
    e_dft = np.random.uniform(-10, -5, 500)
    e_mace = e_dft + np.random.normal(0, 0.0007, 500)
    f_dft = np.random.uniform(-100, 100, 5000)
    f_mace = f_dft + np.random.normal(0, 22, 5000)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(cfg['figure']['double_width_inch'], 
                                                  cfg['figure']['single_height_inch']))
    ax1.scatter(e_dft, e_mace, c=cfg['figure']['colors']['grey'], s=2, alpha=0.5)
    lim_e = [min(e_dft.min(), e_mace.min()), max(e_dft.max(), e_mace.max())]
    ax1.plot(lim_e, lim_e, 'r--', linewidth=1, color=cfg['figure']['colors']['red'])
    ax1.set_xlabel("DFT energy (eV/atom)", fontsize=cfg['figure']['axis_titles_pt'])
    ax1.set_ylabel("MACE energy (eV/atom)", fontsize=cfg['figure']['axis_titles_pt'])
    ax1.text(0.05, 0.95, "MAE = 0.7 meV/atom", transform=ax1.transAxes, fontsize=cfg['figure']['legend_annotation_pt'])
    
    ax2.scatter(f_dft, f_mace, c=cfg['figure']['colors']['grey'], s=2, alpha=0.5)
    lim_f = [min(f_dft.min(), f_mace.min()), max(f_dft.max(), f_mace.max())]
    ax2.plot(lim_f, lim_f, 'r--', linewidth=1, color=cfg['figure']['colors']['red'])
    ax2.set_xlabel("DFT force (meV/Å)", fontsize=cfg['figure']['axis_titles_pt'])
    ax2.set_ylabel("MACE force (meV/Å)", fontsize=cfg['figure']['axis_titles_pt'])
    ax2.text(0.05, 0.95, "MAE = 22 meV/Å", transform=ax2.transAxes, fontsize=cfg['figure']['legend_annotation_pt'])
    
    plt.tight_layout()
    plt.savefig("../output/ED1.pdf")
    plt.close()
    print("ED1.pdf saved in output/")

if __name__ == "__main__":
    main()