"""
compile_figures.py
Master script to generate all main and extended data figures.
"""

import subprocess
import sys
import os
import yaml

def run_script(script_path):
    print(f"Running: {script_path}")
    result = subprocess.run([sys.executable, script_path], cwd=os.path.dirname(script_path))
    if result.returncode != 0:
        print(f"Error in {script_path}")
        sys.exit(1)

def main():
    base = os.path.dirname(os.path.abspath(__file__))
    output_dir = os.path.join(base, "output")
    os.makedirs(output_dir, exist_ok=True)
    
    # Main figures
    main_dir = os.path.join(base, "main_figures")
    for fname in ["Figure1a.py", "Figure1b.py", "Figure2.py", "Figure3a.py", "Figure3b.py"]:
        run_script(os.path.join(main_dir, fname))
    
    # Extended data figures (ED1 to ED13)
    ed_dir = os.path.join(base, "extended_data")
    for i in range(1, 14):
        ed_name = f"ED{i}.py"
        run_script(os.path.join(ed_dir, ed_name))
    
    print("\nAll figures generated and saved in 'output/' directory.")

if __name__ == "__main__":
    main()