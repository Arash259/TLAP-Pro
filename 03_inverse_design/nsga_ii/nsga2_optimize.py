"""
nsga2_optimize.py
Runs NSGA‑II optimization using pymoo.
Saves Pareto front compositions and their γ values.
"""

import numpy as np
from pymoo.algorithms.moo.nsga2 import NSGA2
from pymoo.optimize import minimize
from pymoo.operators.crossover.sbx import SBX
from pymoo.operators.mutation.pm import PM
from pymoo.operators.sampling.rnd import FloatRandomSampling
from pymoo.constraints.as_penalty import ConstraintsAsPenalty

from objective import GammaMinimizationProblem
from constraint import SumToOneConstraint

def main():
    problem = GammaMinimizationProblem()
    constraint = SumToOneConstraint()
    
    # Convert equality constraint to penalty
    problem_with_penalty = ConstraintsAsPenalty(problem, constraint, penalty=1e6)
    
    algorithm = NSGA2(
        pop_size=100,
        sampling=FloatRandomSampling(),
        crossover=SBX(prob=0.9, eta=15),
        mutation=PM(prob=0.1, eta=20),
        eliminate_duplicates=True
    )
    
    res = minimize(problem_with_penalty,
                   algorithm,
                   ('n_gen', 50),
                   seed=42,
                   verbose=True)
    
    # Extract Pareto front
    pareto_solutions = res.X
    pareto_objectives = res.F
    
    # Save
    np.save("pareto_solutions.npy", pareto_solutions)
    np.save("pareto_objectives.npy", pareto_objectives)
    
    # Print best (lowest γ)
    best_idx = np.argmin(pareto_objectives)
    best_comp = pareto_solutions[best_idx]
    best_gamma = pareto_objectives[best_idx][0]
    print(f"Best composition (lowest γ): {best_comp} with γ = {best_gamma:.4f} J/m²")
    print("Co, Cr, Ni, Fe, Al fractions:", best_comp)
    
    # Save CSV for plotting
    import pandas as pd
    df = pd.DataFrame(pareto_solutions, columns=["Co", "Cr", "Ni", "Fe", "Al"])
    df["gamma"] = pareto_objectives.flatten()
    df.to_csv("pareto_front.csv", index=False)
    print("Pareto front saved to pareto_front.csv")

if __name__ == "__main__":
    main()