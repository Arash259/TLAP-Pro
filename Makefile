# Makefile for TLAP Reproduction Project (Windows compatible with GNU Make)

SHELL = cmd.exe
.PHONY: help setup all clean figures

# Default target
help:
	@echo "Available targets:"
	@echo "  setup     - Install dependencies and prepare environment"
	@echo "  all       - Run full pipeline (simulations + analysis + figures)"
	@echo "  figures   - Generate all main and extended data figures"
	@echo "  clean     - Remove temporary files and simulation outputs"

setup:
	@echo "Setting up the environment..."
	conda env create -f environment.yaml
	@echo "Environment 'tlap_env' created. Activate with: conda activate tlap_env"
	@echo "Additional manual steps:"
	@echo "  1. Install LAMMPS with GCMC and MACE support (see 00_setup/install_lammps.sh)"
	@echo "  2. Download DFT training data (if not already present)"

all: setup
	@echo "Starting full pipeline..."
	cd 01_DFT_MACE_validation && python train_mace.py
	cd 02_GB_CoCrNi && python run_reference.py && python run_alt_paths.py
	cd 03_inverse_design && python nsga2_optimize.py
	cd 04_nanocrystalline && python run_1000_array.py
	cd 05_other_systems && python run_all.py
	$(MAKE) figures

figures:
	@echo "Generating all figures..."
	cd 06_figures && python compile_figures.py
	@echo "Figures saved in 06_figures/"

clean:
	@echo "Cleaning temporary files..."
	del /S /Q *.tmp *.log *.aux *.o 2>nul
	rmdir /S /Q __pycache__ 2>nul
	@echo "Cleanup completed. To remove all simulation results, manually delete subdirectories."