"""
train_gp.py
Trains a Gaussian Process Regressor on the initial data and saves the model.
"""

import numpy as np
from sklearn.gaussian_process import GaussianProcessRegressor
from sklearn.gaussian_process.kernels import RBF, ConstantKernel, WhiteKernel
import joblib
import yaml

def main():
    # Load data
    X = np.load("X_train.npy")
    y = np.load("y_train.npy")
    
    # Define kernel: ConstantKernel * RBF + WhiteKernel
    kernel = ConstantKernel(1.0, (1e-3, 1e3)) * RBF(length_scale=0.1, length_scale_bounds=(1e-2, 1.0)) + WhiteKernel(noise_level=1e-3)
    
    gp = GaussianProcessRegressor(kernel=kernel, n_restarts_optimizer=10, alpha=1e-6, normalize_y=True)
    gp.fit(X, y)
    
    # Save model
    joblib.dump(gp, "gp_model.pkl")
    print("GP model saved to gp_model.pkl")
    print(f"Log-marginal-likelihood: {gp.log_marginal_likelihood_value_:.2f}")

if __name__ == "__main__":
    main()