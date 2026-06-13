"""
constraint.py
Defines the equality constraint: sum(x_i) = 1.
"""

import numpy as np

def constraint(x):
    """
    Returns 0 if sum(x) == 1, else deviation.
    For pymoo, we return a list with one value (equal to |sum-1|) as penalty.
    """
    return np.abs(np.sum(x) - 1.0)

# Alternatively, use a pymoo constraint class
from pymoo.core.constraint import Constraint

class SumToOneConstraint(Constraint):
    def __init__(self):
        super().__init__()
    
    def _evaluate(self, X, out, *args, **kwargs):
        out["C"] = np.abs(np.sum(X, axis=1) - 1.0).reshape(-1, 1)