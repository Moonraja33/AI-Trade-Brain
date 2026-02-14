@echo off
setlocal
title AI Trade Brain Launcher

echo ================================
echo Starting AI Trade Brain
echo ================================

:: Load .env variables
if exist ".env" (
  for /f "tokens=1,2 delims==" %%a in (.env) do set %%a=%%b
)

cd /d C:\Users\Administrator\Desktop\AI-Trade-Brain\backend

echo Installing Node dependencies...
call npm install
if errorlevel 1 goto :error

echo Installing Python dependencies...
call pip install -r requirements.txt
if errorlevel 1 goto :error

echo Checking ffmpeg...
ffmpeg -version >nul 2>&1
if errorlevel 1 echo WARNING: ffmpeg not found. yt-dlp audio extraction may fail.

echo Checking yt-dlp...
python -m yt_dlp --version >nul 2>&1
if errorlevel 1 echo WARNING: yt-dlp not available. YouTube ingestion may fail.

echo Starting Node Backend...
start cmd /k "node index.js"

timeout /t 5 >nul

echo Starting Python Supervisor...
start cmd /k "python workers\supervisor.py"

timeout /t 5 >nul

echo Starting Continuous Trainer...
start cmd /k "python workers\trainer.py"

timeout /t 5 >nul

echo Verifying endpoints...
powershell -NoProfile -Command ^
  "try { ^
    $analysis = Invoke-WebRequest -UseBasicParsing http://localhost:4000/api/analysis; ^
    $signal = Invoke-WebRequest -UseBasicParsing http://localhost:4000/api/signal; ^
    $history = Invoke-WebRequest -UseBasicParsing http://localhost:4000/api/trade-history; ^
    if ($analysis.StatusCode -eq 200 -and $signal.StatusCode -eq 200 -and $history.StatusCode -eq 200) { ^
      Write-Host ' All endpoints OK: /api/analysis, /api/signal, /api/trade-history'; ^
    } else { ^
      Write-Host ' Some endpoints returned errors'; ^
    } ^
  } catch { Write-Host ' Endpoint verification failed'; }"

echo.
echo =====================================
echo AI Trade Brain is now running.
echo Dashboard: http://localhost:3000
echo Review alerts, trade history, PnL charts, equity curves should now be visible.
echo All supervised paper-trading and ingestion processes are active.
echo =====================================

pause
exit /b

:error
echo  ERROR occurred during setup. Check logs.
pause
exit /b
