"""
ch_simulate.py
Solves the Cahn-Hilliard equation in 2D using finite differences.
Parameters: M=1, κ=1, f(c)= (c^2-1)^2.
Returns final concentration field and power spectrum.
"""

import numpy as np
from scipy.fft import fft2, fftfreq
import matplotlib.pyplot as plt

def simulate_ch(seed=0, nx=256, ny=256, dt=0.01, n_steps=5000):
    """
    Simulate spinodal decomposition.
    Returns concentration field c(x,y) after n_steps.
    """
    np.random.seed(seed)
    c = np.random.normal(0, 0.01, (nx, ny))  # small noise around 0
    # Parameters
    M = 1.0
    kappa = 1.0
    dx = 1.0
    dy = 1.0
    
    def dfdc(c):
        return 4*c**3 - 4*c   # derivative of (c^2-1)^2
    
    for step in range(n_steps):
        # Compute Laplacian of c
        laplacian = (np.roll(c, 1, axis=0) + np.roll(c, -1, axis=0) - 2*c) / dx**2 + \
                    (np.roll(c, 1, axis=1) + np.roll(c, -1, axis=1) - 2*c) / dy**2
        # Chemical potential μ = df/dc - κ ∇²c
        mu = dfdc(c) - kappa * laplacian
        # Laplacian of μ
        laplacian_mu = (np.roll(mu, 1, axis=0) + np.roll(mu, -1, axis=0) - 2*mu) / dx**2 + \
                       (np.roll(mu, 1, axis=1) + np.roll(mu, -1, axis=1) - 2*mu) / dy**2
        # Update concentration
        c += M * laplacian_mu * dt
        # Clamp to avoid numerical blow-up (optional)
        c = np.clip(c, -1, 1)
    return c

def compute_power_spectrum(c):
    """Return radial power spectrum and wave numbers."""
    f = fft2(c)
    ps = np.abs(f)**2
    # Radial averaging
    kx = fftfreq(c.shape[0])
    ky = fftfreq(c.shape[1])
    k = np.sqrt(kx[:, None]**2 + ky[None, :]**2)
    k_flat = k.ravel()
    ps_flat = ps.ravel()
    # Bin by radius
    bins = np.linspace(0, np.sqrt(2), 100)
    digitized = np.digitize(k_flat, bins)
    ps_mean = [ps_flat[digitized == i].mean() for i in range(1, len(bins))]
    k_mean = [(bins[i] + bins[i+1])/2 for i in range(len(bins)-1)]
    return np.array(k_mean), np.array(ps_mean)

if __name__ == "__main__":
    # Quick test
    c = simulate_ch(seed=42)
    k, ps = compute_power_spectrum(c)
    plt.plot(k, ps)
    plt.xlabel('k')
    plt.ylabel('Power')
    plt.savefig("test_spectrum.png")