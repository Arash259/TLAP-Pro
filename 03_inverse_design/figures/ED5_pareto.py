"""
ED5_pareto.py
Generates Extended Data Figure 5: scatter plot of Pareto front compositions,
coloured by negative γ (blue) and positive γ (red). Star marks the selected composition.
"""

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np
import yaml

def main():
    # Load Pareto front data
    df = pd.read_csv("../nsga_ii/pareto_front.csv")
    
    # Define colors based on gamma sign
    colors = ['#1f77b4' if g < 0 else '#d62728' for g in df['gamma']]
    
    # For demonstration, we need a 2D projection. Use first two principal components or
    # simply plot Cr vs Ni (or any two elements) as a proxy.
    # We'll plot Cr fraction vs Ni fraction, colour by γ.
    plt.figure(figsize=(3.54, 2.76))  # 90 mm x 70 mm
    scatter = plt.scatter(df['Cr'], df['Ni'], c=colors, s=4, alpha=0.7)
    # Mark the selected composition (Co15Cr40Ni20Fe15Al10)
    selected = [0.40, 0.20]  # Cr, Ni fractions
    plt.scatter(selected[0], selected[1], marker='*', s=80, c='yellow', edgecolors='black', linewidth=0.5)
    
    plt.xlabel('Cr atomic fraction', fontsize=9)
    plt.ylabel('Ni atomic fraction', fontsize=9)
    plt.xticks(fontsize=7)
    plt.yticks(fontsize=7)
    plt.title('Pareto front: γ negative (blue) vs positive (red)', fontsize=8)
    plt.tight_layout()
    plt.savefig('ED5_pareto.pdf')
    plt.close()
    print("ED5_pareto.pdf generated.")

if __name__ == "__main__":
    main()