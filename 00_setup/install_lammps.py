"""
install_lammps.py
Downloads and installs LAMMPS for Windows (using precompiled binary).
If a custom build with MACE is needed, instructions are printed.
"""

import os
import urllib.request
import zipfile
import subprocess
import sys

LAMMPS_URL = "https://download.lammps.org/windows/LAMMPS-64bit-gui-29Sep2021.exe"
INSTALL_DIR = os.path.join(os.environ.get("USERPROFILE", "."), "lammps")

def download_file(url, dest):
    print(f"Downloading {url} ...")
    urllib.request.urlretrieve(url, dest)
    print("Download complete.")

def install_lammps():
    os.makedirs(INSTALL_DIR, exist_ok=True)
    installer_path = os.path.join(INSTALL_DIR, "lammps_installer.exe")
    download_file(LAMMPS_URL, installer_path)
    
    # Silent install (adjust flags if needed)
    print("Running installer...")
    subprocess.run([installer_path, "/S", f"/D={INSTALL_DIR}"], check=True)
    
    # Add to PATH (optional)
    bin_path = os.path.join(INSTALL_DIR, "bin")
    os.environ["PATH"] += os.pathsep + bin_path
    print(f"LAMMPS installed to {INSTALL_DIR}")
    print("If you need MACE support, compile LAMMPS with MACE plugin manually.")

def main():
    print("=== Installing LAMMPS ===")
    install_lammps()

if __name__ == "__main__":
    main()