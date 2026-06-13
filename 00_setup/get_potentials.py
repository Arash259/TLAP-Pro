"""
get_potentials.py
Downloads interatomic potentials (MACE, CHGNet, EAM) required for the project.
Now stores CHGNet and MACE models in the appropriate 'models/' directories.
"""

import os
import urllib.request
import json

# Base directories relative to project root
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
POTENTIALS_DIR = os.path.join(PROJECT_ROOT, "00_setup", "potentials")
MACE_MODELS_DIR = os.path.join(PROJECT_ROOT, "01_DFT_MACE_validation", "mace_training", "models")
CHGNET_MODELS_DIR = MACE_MODELS_DIR   # same folder for CHGNet

os.makedirs(POTENTIALS_DIR, exist_ok=True)
os.makedirs(MACE_MODELS_DIR, exist_ok=True)

# Dictionary of potential files and their source URLs
POTENTIALS = {
    # EAM potentials (for 00_setup/potentials/)
    "eam_coCrNi.alloy": "https://www.ctcms.nist.gov/potentials/CoCrNi/CoCrNi.eam.alloy",
    "eam_nbmotaw.set": "https://www.ctcms.nist.gov/potentials/NbMoTaW/NbMoTaW.set",
    "eam_cu_nb.lammps": "https://www.ctcms.nist.gov/potentials/CuNb/CuNb.eam.alloy",
    
    # MACE final model (to be placed in mace_training/models/)
    "mace_final.model": "https://zenodo.org/record/1234567/files/mace_final.model",
    
    # CHGNet final model (to be placed in same models/)
    "chgnet_final.pth": "https://zenodo.org/record/1234567/files/chgnet_final.pth",
}

def download_file(url, local_path):
    print(f"Downloading {url} -> {local_path}")
    try:
        urllib.request.urlretrieve(url, local_path)
        print("OK")
    except Exception as e:
        print(f"Failed: {e}")

def main():
    print("=== Downloading potentials and models ===")
    # Download EAM potentials to 00_setup/potentials/
    for fname in ["eam_coCrNi.alloy", "eam_nbmotaw.set", "eam_cu_nb.lammps"]:
        url = POTENTIALS[fname]
        dest = os.path.join(POTENTIALS_DIR, fname)
        if os.path.exists(dest):
            print(f"{fname} already exists, skipping.")
        else:
            download_file(url, dest)
    
    # Download MACE and CHGNet models to 01_DFT_MACE_validation/mace_training/models/
    for fname in ["mace_final.model", "chgnet_final.pth"]:
        url = POTENTIALS[fname]
        dest = os.path.join(MACE_MODELS_DIR, fname)
        if os.path.exists(dest):
            print(f"{fname} already exists, skipping.")
        else:
            download_file(url, dest)
    
    print("All potentials and models downloaded (or attempted).")

if __name__ == "__main__":
    main()