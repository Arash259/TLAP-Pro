"""
check_environment.py
Verifies that all required software and Python packages are available.
"""

import importlib
import subprocess
import sys

REQUIRED_PACKAGES = [
    "numpy", "scipy", "matplotlib", "seaborn", "pandas",
    "sklearn", "pymoo", "ase", "pymatgen", "ovito", "yaml", "torch"
]

def check_python_packages():
    missing = []
    for pkg in REQUIRED_PACKAGES:
        try:
            importlib.import_module(pkg.replace("-", "_"))
            print(f"[OK] {pkg}")
        except ImportError:
            missing.append(pkg)
            print(f"[MISSING] {pkg}")
    if missing:
        print(f"\nMissing packages: {missing}")
        print("Run: pip install -r requirements.txt")
        return False
    return True

def check_lammps():
    try:
        subprocess.run(["lmp", "-version"], capture_output=True, check=True)
        print("[OK] LAMMPS found in PATH")
        return True
    except:
        print("[WARNING] LAMMPS not found in PATH. Simulations may fail.")
        return False

def check_potentials():
    import os
    pot_dir = "potentials"
    if os.path.exists(pot_dir) and len(os.listdir(pot_dir)) > 0:
        print(f"[OK] Potentials directory '{pot_dir}' contains files.")
        return True
    else:
        print(f"[WARNING] Potentials directory '{pot_dir}' empty. Run get_potentials.py")
        return False

def main():
    print("=== Environment Check ===")
    py_ok = check_python_packages()
    lammps_ok = check_lammps()
    pot_ok = check_potentials()
    if py_ok and lammps_ok and pot_ok:
        print("\nAll checks passed. Environment ready.")
    else:
        print("\nSome checks failed. Please fix before running simulations.")

if __name__ == "__main__":
    main()