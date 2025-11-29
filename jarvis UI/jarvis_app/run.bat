@echo off
echo Installing JARVIS dependencies...
pip install -r requirements.txt
echo.
echo Starting JARVIS GUI...
python main.py
pause
