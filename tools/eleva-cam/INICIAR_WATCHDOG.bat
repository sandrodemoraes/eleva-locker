@echo off
setlocal EnableExtensions
cd /d "%~dp0"

echo.
echo  ========================================
echo   elevacam — watchdog (site + tunnel)
echo  ========================================
echo.
echo  Mantem Flask :15000 e cloudflared vivos.
echo  Deixe esta janela aberta (ou use INSTALAR_WATCHDOG).
echo  Log: logs\elevacam-watchdog.log
echo.

powershell -NoProfile -ExecutionPolicy Bypass -File "%~dp0WATCHDOG.ps1" -IntervalSeconds 30
endlocal
