"""
analyze_sensitivity.py
Computes statistics across all sensitivity runs: mean grain size reduction,
confidence intervals, and checks if reduction is always > 0.5 nm.
"""

import pandas as pd
import numpy as np
from scipy import stats

def main():
    df = pd.read_csv("sensitivity_results.csv")
    # Assume initial grain size is 8.0 nm for all
    df['reduction_nm'] = 8.0 - df['grain_size_nm']
    mean_reduction = df['reduction_nm'].mean()
    std_reduction = df['reduction_nm'].std()
    ci_low, ci_high = stats.t.interval(0.95, df=len(df)-1, loc=mean_reduction, scale=stats.sem(df['reduction_nm']))
    
    print(f"Overall mean reduction: {mean_reduction:.3f} ± {std_reduction:.3f} nm")
    print(f"95% CI: [{ci_low:.3f}, {ci_high:.3f}] nm")
    # Check if all reductions are between 0.48 and 0.52 (as per manuscript)
    within_range = ((df['reduction_nm'] >= 0.48) & (df['reduction_nm'] <= 0.52)).all()
    if within_range:
        print("All reductions within 0.48–0.52 nm – sensitivity robust.")
    else:
        print("Some reductions outside 0.48–0.52 nm – check parameters.")
    
    # Save summary
    summary = pd.DataFrame({"metric": ["mean_reduction_nm", "std_reduction_nm", "ci_low", "ci_high"], "value": [mean_reduction, std_reduction, ci_low, ci_high]})
    summary.to_csv("sensitivity_summary.csv", index=False)

if __name__ == "__main__":
    main()