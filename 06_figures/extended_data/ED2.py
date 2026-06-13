"""
ED2.py – Accelerated path comparison (Γ_Cr and cumulative Y)
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    steps = np.linspace(0, 5000, 500)
    Gamma_nat = 1.9 * (1 - np.exp(-steps/1200))
    Gamma_acc = Gamma_nat.copy()
    # accelerate: reach 1.9 earlier
    Gamma_acc = 1.9 * (1 - np.exp(-steps/800))
    
    Y_nat = 1.243e-14 * (steps / steps[-1])
    Y_acc = 1.283e-14 * (steps / steps[-1])
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(cfg['figure']['single_width_inch'], 
                                                  2*cfg['figure']['single_height_inch']))
    ax1.plot(steps, Gamma_nat, color=cfg['figure']['colors']['blue'], linewidth=1.5, label='Natural')
    ax1.plot(steps, Gamma_acc, color=cfg['figure']['colors']['red'], linestyle='--', linewidth=1.5, label='Accelerated')
    ax1.set_ylabel("Γ_Cr (atoms nm⁻²)", fontsize=cfg['figure']['axis_titles_pt'])
    ax1.set_xlim(0,5000)
    ax1.legend(fontsize=cfg['figure']['legend_annotation_pt'])
    
    ax2.plot(steps, Y_nat, color=cfg['figure']['colors']['blue'], linewidth=1.5)
    ax2.plot(steps, Y_acc, color=cfg['figure']['colors']['red'], linestyle='--', linewidth=1.5)
    ax2.set_xlabel("MC steps", fontsize=cfg['figure']['axis_titles_pt'])
    ax2.set_ylabel("Cumulative Y (10⁻¹⁴ J·s)", fontsize=cfg['figure']['axis_titles_pt'])
    ax2.set_xlim(0,5000)
    ax2.text(3000, 1.0, f"Natural: 1.243", fontsize=cfg['figure']['legend_annotation_pt'], color=cfg['figure']['colors']['blue'])
    ax2.text(3000, 0.9, f"Accelerated: 1.283", fontsize=cfg['figure']['legend_annotation_pt'], color=cfg['figure']['colors']['red'])
    
    plt.tight_layout()
    plt.savefig("../output/ED2.pdf")
    plt.close()
    print("ED2.pdf saved in output/")

if __name__ == "__main__":
    main()