@echo off

echo ==============================
echo Setting up Hostel CLI Project
echo ==============================

REM 1. Create virtual environment if not exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM 2. Activate venv
call venv\Scripts\activate

REM 3. Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM 4. Setup database (create tables + seed)
echo Setting up database schema and seed data...
python setup_db.py

REM 5. Run application
echo Launching Hostel CLI...
python -m cli.main_cli

pause