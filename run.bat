@echo off
title AI Trade Brain Launcher

echo ================================
echo   Starting AI Trade Brain
echo ================================

cd /d C:\Users\Administrator\Desktop\AI-Trade-Brain\backend

echo Installing Node dependencies...
npm install

echo Installing Python dependencies...
pip install -r requirements.txt

echo Starting Node Backend...
start cmd /k "node index.js"

timeout /t 5

echo Starting Python Supervisor...
start cmd /k "python workers\supervisor.py"

echo.
echo =====================================
echo AI Trade Brain is now running.
echo You can close this window.
echo =====================================

pause
