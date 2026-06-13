"""
ch_analysis.py
Computes power spectrum and fastest growing wavelength for many seeds.
Generates Extended Data Figure 8: left panel power spectrum (black line),
right panel fastest wavelength vs λ_max = 2π.
"""

import numpy as np
from ch_simulate import simulate_ch, compute_power_spectrum
import matplotlib.pyplot as plt
from scipy.optimize import curve_fit

def find_peak_wavelength(c):
    k, ps = compute_power_spectrum(c)
    # Find k with maximum power
    peak_idx = np.argmax(ps)
    k_peak = k[peak_idx]
    lambda_peak = 2*np.pi / k_peak
    return lambda_peak

def main():
    # Left panel: power spectrum from a representative simulation
    c0 = simulate_ch(seed=1, n_steps=5000)
    k, ps = compute_power_spectrum(c0)
    
    plt.figure(figsize=(1.77, 2.76))  # 45x70 mm
    plt.plot(k, ps, 'k-', linewidth=1)
    plt.xlabel('Wave number k', fontsize=9)
    plt.ylabel('Power spectrum', fontsize=9)
    plt.tight_layout()
    plt.savefig("ED8_left_power_spectrum.pdf")
    plt.close()
    
    # Right panel: fastest wavelength from 1000 seeds
    lambdas = []
    for seed in range(1000):
        c = simulate_ch(seed=seed, n_steps=5000)
        lam = find_peak_wavelength(c)
        lambdas.append(lam)
    lambdas = np.array(lambdas)
    lambda_analytical = 2 * np.pi   # ≈ 6.283
    
    plt.figure(figsize=(1.77, 2.76))
    plt.plot([0, 1], [lambda_analytical, lambda_analytical], 'r-', linewidth=1.5, label='Analytical λ_max=2π')
    plt.scatter(np.random.normal(0.5, 0.1, 1000), lambdas, c='#1f77b4', s=2, alpha=0.5)
    plt.xlim(0, 1)
    plt.ylim(5, 8)
    plt.ylabel('Fastest growing λ', fontsize=9)
    plt.legend(fontsize=7)
    plt.tight_layout()
    plt.savefig("ED8_right_fastest_lambda.pdf")
    plt.close()
    print("ED8 figures generated.")

if __name__ == "__main__":
    main()