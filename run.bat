@echo off
title CodexPetra HR Preparation Portal
echo ===================================================
echo   Starting CodexPetra HR Portal (Backend + Frontend)
echo ===================================================
echo.

echo [1/2] Starting Django API Backend on http://127.0.0.1:8000 ...
start "CodexPetra Backend" cmd /k "cd /d D:\codexpetra-hr\hr-backend && .venv\Scripts\activate && python manage.py runserver 127.0.0.1:8000"

timeout /t 2 /nobreak >nul

echo [2/2] Starting React Frontend on http://127.0.0.1:5173 ...
start "CodexPetra Frontend" cmd /k "cd /d D:\codexpetra-hr\hr-frontend && npm run dev"

echo.
echo ===================================================
echo   Both services are starting!
echo   Frontend: http://127.0.0.1:5173/
echo   Backend API: http://127.0.0.1:8000/api/
echo ===================================================
pause
