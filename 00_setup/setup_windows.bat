@echo off
REM setup_windows.bat
REM One-click setup for TLAP project on Windows

echo === TLAP Project Setup for Windows ===

REM Create conda environment
call conda env create -f environment.yaml --force
if errorlevel 1 goto error
call conda activate tlap_env

REM Install LAMMPS (Python script)
python install_lammps.py
if errorlevel 1 goto error

REM Download potentials
python get_potentials.py
if errorlevel 1 goto error

REM Check environment
python check_environment.py
if errorlevel 1 goto error

echo Setup completed successfully.
pause
exit /b 0

:error
echo Setup failed. Check error messages above.
pause
exit /b 1