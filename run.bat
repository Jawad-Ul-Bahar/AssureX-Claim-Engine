@echo off
title AssureX Claim Engine - Run
setlocal
cd /d "%~dp0\02 Source Repository"

echo ============================================================
echo    AssureX Claim Engine
echo ============================================================
echo.

set "DISABLE_SQLALCHEMY_CEXT=1"
set "OPENBLAS_NUM_THREADS=1"
set "OMP_NUM_THREADS=1"
set "MKL_NUM_THREADS=1"
set "TF_CPP_MIN_LOG_LEVEL=2"
set "PYTHONPATH=src;."

:: 1. Find Python (py launcher preferred, then python on PATH)
set "PY_CMD="
where.exe py >nul 2>&1 && set "PY_CMD=py -3"
if not defined PY_CMD where.exe python >nul 2>&1 && set "PY_CMD=python"
if not defined PY_CMD (
    echo [ERROR] Python was not found on this computer.
    echo Install Python 3.12.3 from https://www.python.org/downloads/
    echo IMPORTANT: tick "Add python.exe to PATH" during installation,
    echo then double-click run.bat again.
    pause
    exit /b 1
)

:: 2. Check Python version (3.11 or newer required; verified on 3.12.3)
%PY_CMD% -c "import sys; sys.exit(0 if sys.version_info >= (3,11) else 1)"
if errorlevel 1 (
    echo [ERROR] Your Python is too old. AssureX needs Python 3.11 or newer.
    echo Download Python 3.12.3 from https://www.python.org/downloads/
    echo IMPORTANT: tick "Add python.exe to PATH" during installation.
    pause
    exit /b 1
)
for /f "delims=" %%v in ('%PY_CMD% --version') do echo [OK] %%v found.

:: 3. Create virtual environment if missing
if not exist ".venv\Scripts\python.exe" (
    echo [INFO] Creating virtual environment .venv ...
    %PY_CMD% -m venv .venv
    if errorlevel 1 (
        echo [ERROR] Could not create the virtual environment.
        pause
        exit /b 1
    )
)

:: 4. Install dependencies (first run downloads them; later runs are quick)
echo [INFO] Installing/checking dependencies from requirements.txt ...
".venv\Scripts\python.exe" -m pip install --upgrade pip >nul
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 (
    echo [ERROR] Dependency installation failed. Check your internet
    echo connection and double-click run.bat again.
    pause
    exit /b 1
)

:: 4b. Optional extras: Teachable Machine vision CNN + scanned-image OCR.
::     Exact pinned versions verified on Python 3.12.3 (see
::     requirements-optional.txt): tensorflow==2.16.2, keras==3.0.5,
::     tf-keras==2.16.0, easyocr==1.7.2. Large download (500 MB+).
::     The core app runs without them (tabular model + policy rules).
set "INSTALL_EXTRAS="
set /p "INSTALL_EXTRAS=Install optional Vision CNN + OCR extras? Large download. [y/N] "
if /i "%INSTALL_EXTRAS%"=="y" (
    echo [INFO] Installing optional extras from requirements-optional.txt ...
    ".venv\Scripts\python.exe" -m pip install -r requirements-optional.txt
    if errorlevel 1 (
        echo [WARN] Optional extras failed to install. Continuing without
        echo        them: decisions will use the tabular model + policy
        echo        rules only, and the dossier will say so.
    )
) else (
    echo [INFO] Skipping optional extras. Vision/OCR stay disabled;
    echo        decisions use the tabular model + policy rules only.
)

:: 5. Initialize database + seeded demo accounts (safe to repeat)
echo [INFO] Initializing database and demo accounts ...
".venv\Scripts\python.exe" -c "from assurex_claim_engine.db.database import init_db; init_db()"
if errorlevel 1 (
    echo [ERROR] Database initialization failed.
    pause
    exit /b 1
)

:: 6. Start server (launch.py opens the browser when ready)
echo.
echo [INFO] Starting server at http://127.0.0.1:8000
echo [INFO] Your browser will open automatically.
echo [INFO] Press Ctrl+C in this window to stop the server.
echo.
".venv\Scripts\python.exe" launch.py
if errorlevel 1 pause
