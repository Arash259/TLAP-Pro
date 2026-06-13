"""
bootstrap.py
Functions for bootstrap resampling to compute confidence intervals and p-values.
"""

import numpy as np
from scipy import stats

def bootstrap_ci(data, statistic=np.mean, n_bootstrap=10000, confidence=0.95, random_seed=None):
    """
    Bootstrap confidence interval for any statistic.
    
    Parameters:
        data : array-like
        statistic : callable, default np.mean
        n_bootstrap : int
        confidence : float
        random_seed : int or None
    
    Returns:
        lower, upper : tuple
    """
    if random_seed is not None:
        np.random.seed(random_seed)
    data = np.array(data)
    n = len(data)
    bootstrap_stats = []
    for _ in range(n_bootstrap):
        sample = np.random.choice(data, size=n, replace=True)
        bootstrap_stats.append(statistic(sample))
    lower = np.percentile(bootstrap_stats, (1 - confidence) / 2 * 100)
    upper = np.percentile(bootstrap_stats, (1 + confidence) / 2 * 100)
    return lower, upper

def bootstrap_p_value(sample1, sample2, n_bootstrap=10000, random_seed=None):
    """
    Bootstrap p-value for difference of means (two-sample).
    Null hypothesis: means are equal.
    """
    if random_seed is not None:
        np.random.seed(random_seed)
    observed_diff = np.mean(sample1) - np.mean(sample2)
    combined = np.concatenate([sample1, sample2])
    n1, n2 = len(sample1), len(sample2)
    count = 0
    for _ in range(n_bootstrap):
        # Permute labels
        permuted = np.random.permutation(combined)
        boot_sample1 = permuted[:n1]
        boot_sample2 = permuted[n1:]
        boot_diff = np.mean(boot_sample1) - np.mean(boot_sample2)
        if abs(boot_diff) >= abs(observed_diff):
            count += 1
    p_val = count / n_bootstrap
    return p_val

def bootstrap_mean_difference_ci(sample1, sample2, n_bootstrap=10000, confidence=0.95, random_seed=None):
    """Bootstrap CI for the difference of means (sample1 - sample2)."""
    if random_seed is not None:
        np.random.seed(random_seed)
    n1, n2 = len(sample1), len(sample2)
    diffs = []
    for _ in range(n_bootstrap):
        boot1 = np.random.choice(sample1, size=n1, replace=True)
        boot2 = np.random.choice(sample2, size=n2, replace=True)
        diffs.append(np.mean(boot1) - np.mean(boot2))
    lower = np.percentile(diffs, (1 - confidence) / 2 * 100)
    upper = np.percentile(diffs, (1 + confidence) / 2 * 100)
    return lower, upper

if __name__ == "__main__":
    # Self-test
    a = np.random.normal(10, 1, 100)
    b = np.random.normal(9.5, 1, 100)
    ci_diff = bootstrap_mean_difference_ci(a, b)
    print(f"95% CI for mean difference: [{ci_diff[0]:.3f}, {ci_diff[1]:.3f}]")
    p = bootstrap_p_value(a, b)
    print(f"Bootstrap p-value: {p:.4f}")
    print("bootstrap.py loaded successfully.")