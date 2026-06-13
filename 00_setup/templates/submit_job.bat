@echo off
REM submit_job.bat
REM Template for submitting array jobs on Windows HPC cluster or SLURM via WSL
REM Adjust according to your scheduler.

REM Example for Windows HPC (MS MPI):
set JOB_NAME=TLAP_nano
set ARRAY_SIZE=1000
set TASK_ID=%1

if "%TASK_ID%"=="" (
    echo Usage: %0 <task_id>
    exit /b 1
)

echo Running job %JOB_NAME% with task ID %TASK_ID%
cd %USERPROFILE%\TLAP_repro\04_nanocrystalline
python run_single.py --run_id %TASK_ID%