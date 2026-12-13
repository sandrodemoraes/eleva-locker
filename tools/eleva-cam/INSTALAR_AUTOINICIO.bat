@echo off
setlocal EnableExtensions
cd /d "%~dp0"

echo.
echo  ========================================
echo   elevacam — instalar inicio automatico
echo  ========================================
echo.
echo  Agora instala o WATCHDOG (recomendado):
echo  sobe no login e reinicia site/tunel se cairem.
echo.
echo  Encaminhando para INSTALAR_WATCHDOG.bat ...
echo.

call "%~dp0INSTALAR_WATCHDOG.bat"
endlocal
