"""
run_reference.py
Executes the unbiased LAMMPS simulation for the reference path.
Uses subprocess to call LAMMPS, then extracts Y.
"""

import os
import subprocess
import sys

def run_lammps(input_file):
    """Run LAMMPS on Windows. Assumes 'lmp' is in PATH."""
    cmd = f"lmp -in {input_file}"
    print(f"Running: {cmd}")
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    if result.returncode != 0:
        print("LAMMPS error:")
        print(result.stderr)
        sys.exit(1)
    print("LAMMPS finished successfully.")
    return result

def main():
    os.chdir(os.path.dirname(os.path.abspath(__file__)))
    run_lammps("in.reference.lmp")
    # After simulation, extract Y
    subprocess.run(["python", "extract_Y.py"], check=True)

if __name__ == "__main__":
    main()