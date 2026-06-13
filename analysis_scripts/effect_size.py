"""
effect_size.py
Compute various effect size measures: Cohen's d, Hedges' g, etc.
"""

import numpy as np
from scipy import stats

def cohen_d(sample1, sample2):
    """
    Cohen's d for two independent samples.
    Uses pooled standard deviation.
    """
    n1, n2 = len(sample1), len(sample2)
    mean1, mean2 = np.mean(sample1), np.mean(sample2)
    var1, var2 = np.var(sample1, ddof=1), np.var(sample2, ddof=1)
    pooled_std = np.sqrt(((n1 - 1) * var1 + (n2 - 1) * var2) / (n1 + n2 - 2))
    d = (mean1 - mean2) / pooled_std
    return d

def hedges_g(sample1, sample2):
    """
    Hedges' g (bias-corrected Cohen's d) for small samples.
    """
    d = cohen_d(sample1, sample2)
    n1, n2 = len(sample1), len(sample2)
    correction = 1 - 3 / (4 * (n1 + n2) - 9)
    return d * correction

def glass_delta(sample1, sample2):
    """
    Glass's Δ uses the control group's standard deviation.
    Assumes sample2 is control.
    """
    mean1, mean2 = np.mean(sample1), np.mean(sample2)
    std_control = np.std(sample2, ddof=1)
    return (mean1 - mean2) / std_control

def cohen_d_from_means(mean1, mean2, std1, std2, n1, n2):
    """Cohen's d from summary statistics."""
    pooled_std = np.sqrt(((n1 - 1) * std1**2 + (n2 - 1) * std2**2) / (n1 + n2 - 2))
    return (mean1 - mean2) / pooled_std

def interpret_cohen_d(d):
    """Provide interpretation of Cohen's d (optional)."""
    if abs(d) < 0.2:
        return "negligible"
    elif abs(d) < 0.5:
        return "small"
    elif abs(d) < 0.8:
        return "medium"
    else:
        return "large"

if __name__ == "__main__":
    # Self-test
    a = np.random.normal(10, 2, 100)
    b = np.random.normal(8, 2, 100)
    d = cohen_d(a, b)
    print(f"Cohen's d = {d:.3f} ({interpret_cohen_d(d)})")
    print("effect_size.py loaded successfully.")