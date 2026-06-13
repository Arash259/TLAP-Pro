"""
run_all.py
Executes all three validation systems sequentially.
"""

import subprocess
import sys
import os

def run_script(script_path):
    print(f"Running {script_path} ...")
    result = subprocess.run([sys.executable, script_path], cwd=os.path.dirname(script_path))
    if result.returncode != 0:
        print(f"Error in {script_path}")
        sys.exit(1)

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    
    # NbMoTaW
    run_script(os.path.join(base, "NbMoTaW", "run_alt_paths.py"))
    # Cu_Nb
    run_script(os.path.join(base, "Cu_Nb", "run_alt_paths.py"))
    run_script(os.path.join(base, "Cu_Nb", "snapshots.py"))
    # Cahn-Hilliard
    run_script(os.path.join(base, "Cahn_Hilliard", "run_1000_seeds.py"))
    run_script(os.path.join(base, "Cahn_Hilliard", "ch_analysis.py"))
    
    print("All validations completed.")

if __name__ == "__main__":
    main()