@echo off
title Auto-Emailer Setup and Run
echo Installing requirements...
pip install -r requirements.txt
echo Starting Auto-Emailer...
python auto_emailer.py
pause
