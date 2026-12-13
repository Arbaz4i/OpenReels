@echo off
setlocal
cd /d "%~dp0"
where docker >nul 2>nul
if errorlevel 1 (
  echo Docker was not found. Install Docker Desktop and try again.
  pause
  exit /b 1
)
docker compose version >nul 2>nul
if errorlevel 1 (
  echo Docker Compose was not found. Update Docker Desktop and try again.
  pause
  exit /b 1
)
echo Starting OpenShorts Studio. Keep this window open while it runs.
docker compose up --build
pause
