"""
ED10.py – Thermodynamic integration (main panel + histogram inset)
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    fig, ax = plt.subplots(figsize=(cfg['figure']['single_width_inch'], cfg['figure']['single_height_inch']))
    lam = np.linspace(0, 1, 100)
    dU_dlam = -0.12 * 2 * lam * (1 - lam) * 4  # dummy
    ax.plot(lam, dU_dlam, color=cfg['figure']['colors']['blue'], linewidth=1.5)
    ax.fill_between(lam, dU_dlam-0.02, dU_dlam+0.02, color=cfg['figure']['colors']['light_blue'], alpha=0.3)
    ax.set_xlabel("λ", fontsize=cfg['figure']['axis_titles_pt'])
    ax.set_ylabel("⟨∂U/∂λ⟩ (J m⁻²)", fontsize=cfg['figure']['axis_titles_pt'])
    
    # Inset histogram
    ax_ins = fig.add_axes([0.6, 0.6, 0.3, 0.3])
    gammas = np.random.normal(-0.12, 0.02, 50)
    ax_ins.hist(gammas, bins=10, color=cfg['figure']['colors']['grey'], alpha=0.7)
    ax_ins.axvline(np.mean(gammas), color=cfg['figure']['colors']['red'], linewidth=1)
    ax_ins.set_xlabel("γ (J m⁻²)", fontsize=6)
    ax_ins.set_ylabel("Frequency", fontsize=6)
    
    plt.tight_layout()
    plt.savefig("../output/ED10.pdf")
    plt.close()
    print("ED10.pdf saved in output/")

if __name__ == "__main__":
    main()