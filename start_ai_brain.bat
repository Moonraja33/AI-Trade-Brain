@echo off
color 0A
title AI Trade Brain - One-Click Launcher
echo ===================================================
echo       AI TRADE BRAIN - SYSTEM INITIALIZATION
echo ===================================================
echo.

echo [1/2] Launching Backend (Brain + Workers)...
start "AI_BRAIN_BACKEND" cmd /k "cd backend && node index.js"

echo [2/2] Launching Frontend (Dashboard)...
start "AI_BRAIN_FRONTEND" cmd /k "npm run dev"

echo.
echo ===================================================
echo SYSTEM LIVE!
echo Backend: http://localhost:4000
echo Frontend: http://localhost:3000
echo ===================================================
echo.
pause
