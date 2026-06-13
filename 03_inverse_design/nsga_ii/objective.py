"""
objective.py
Defines the objective function for NSGA‑II: minimise γ.
Uses the trained GP surrogate for fast evaluation.
"""

import numpy as np
import joblib

# Load GP model once
gp = joblib.load("../gp_surrogate/gp_model.pkl")

def objective(x):
    """
    x : 5‑element composition vector (sum = 1)
    Returns γ (J/m²). Lower is better.
    """
    x = np.array(x).reshape(1, -1)
    y_mean, y_std = gp.predict(x, return_std=True)
    # We minimise the mean; uncertainty can be used for UCB/EI, but here just mean.
    return y_mean[0]

# For pymoo, we need a class with a method `evaluate`
from pymoo.core.problem import Problem

class GammaMinimizationProblem(Problem):
    def __init__(self):
        super().__init__(n_var=5, n_obj=1, xl=0.05, xu=0.35, type_var=np.double)
    
    def _evaluate(self, X, out, *args, **kwargs):
        # X is a 2D array (n_indiv, n_var)
        F = np.array([objective(x) for x in X])
        out["F"] = F.reshape(-1, 1)