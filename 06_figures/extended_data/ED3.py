"""
ED3.py – Entropy decomposition (pie chart + vibrational fraction vs T)
"""

import matplotlib.pyplot as plt
import numpy as np
import yaml

def main():
    with open("../config_figures.yaml", "r") as f:
        cfg = yaml.safe_load(f)
    
    fig = plt.figure(figsize=(cfg['figure']['double_width_inch'], cfg['figure']['single_height_inch']))
    ax1 = fig.add_subplot(121)
    sizes = [62, 26, 12]
    labels = ['Configurational', 'Vibrational', 'Electronic']
    colors = [cfg['figure']['colors']['blue'], cfg['figure']['colors']['red'], cfg['figure']['colors']['green']]
    ax1.pie(sizes, labels=labels, colors=colors, autopct='%1.0f%%', startangle=90)
    ax1.set_title('Entropy decomposition', fontsize=cfg['figure']['axis_titles_pt'])
    
    ax2 = fig.add_subplot(122)
    T = np.linspace(300, 1200, 100)
    vib_frac = 0.2 + 0.3 * (T - 300)/900
    ax2.plot(T, vib_frac, color=cfg['figure']['colors']['red'], linewidth=1.5, marker='o', markersize=3)
    ax2.set_xlabel("Temperature (K)", fontsize=cfg['figure']['axis_titles_pt'])
    ax2.set_ylabel("Vibrational fraction", fontsize=cfg['figure']['axis_titles_pt'])
    ax2.set_ylim(0, 0.5)
    
    plt.tight_layout()
    plt.savefig("../output/ED3.pdf")
    plt.close()
    print("ED3.pdf saved in output/")

if __name__ == "__main__":
    main()