#!/bin/bash
# submit_job_slurm.sh
# SLURM job array template for Linux/WSL
#SBATCH --job-name=TLAP_nano
#SBATCH --array=1-1000
#SBATCH --ntasks=1
#SBATCH --cpus-per-task=4
#SBATCH --time=04:00:00

cd ~/TLAP_repro/04_nanocrystalline
python run_single.py --run_id ${SLURM_ARRAY_TASK_ID}