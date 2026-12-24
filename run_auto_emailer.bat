@echo off
cd /d "%~dp0"
echo Starting Auto-Emailer...
call venv\Scripts\activate
python auto_emailer.py
pause
