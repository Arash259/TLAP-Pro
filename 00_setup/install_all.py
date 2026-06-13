"""
install_all.py
Main installation script for TLAP project on Windows.
Runs all setup steps sequentially.
"""

import subprocess
import sys
import os

def run_command(cmd, cwd=None):
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, cwd=cwd, text=True)
    if result.returncode != 0:
        print(f"Error: Command failed with code {result.returncode}")
        sys.exit(1)
    return result

def main():
    print("=== TLAP Setup for Windows ===\n")
    
    # Step 1: Create conda environment (if not exists)
    run_command("conda env create -f environment.yaml --force")
    run_command("conda activate tlap_env")
    
    # Step 2: Install LAMMPS (using provided script)
    run_command("python install_lammps.py")
    
    # Step 3: Download potentials
    run_command("python get_potentials.py")
    
    # Step 4: Verify environment
    run_command("python check_environment.py")
    
    print("\nSetup completed successfully.")

if __name__ == "__main__":
    main()