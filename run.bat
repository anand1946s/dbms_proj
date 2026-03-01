@echo off
echo Setting up Hostel Management App...

REM 1. Create virtual environment if not exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM 2. Activate virtual environment
call venv\Scripts\activate

REM 3. Install dependencies
echo Installing dependencies...
pip install -r requirements.txt

REM 4. Run seed
echo Seeding database...
python seed.py

REM 5. Start application
echo Starting application...
python -m cli.main_cli

pause