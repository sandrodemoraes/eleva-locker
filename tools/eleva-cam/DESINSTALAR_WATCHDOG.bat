@echo off
setlocal EnableExtensions
cd /d "%~dp0"

echo.
echo  Removendo watchdog elevacam...
echo.

set "STARTUP=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"
del /f /q "%STARTUP%\elevacam-watchdog.lnk" >nul 2>&1
del /f /q "%STARTUP%\elevacam-autoinicio.lnk" >nul 2>&1

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "Unregister-ScheduledTask -TaskName 'ElevaCam-Watchdog' -Confirm:$false -ErrorAction SilentlyContinue;" ^
  "Write-Host '  Tarefa ElevaCam-Watchdog removida (se existia).'"

echo  Atalhos Startup removidos.
echo  Feche a janela do watchdog se ainda estiver aberta.
echo.
pause
endlocal
