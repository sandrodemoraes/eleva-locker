@echo off
title ELEVA LOCKER - Video apresentacao clientes
color 0B
cd /d "%~dp0"

echo ============================================================
echo   VIDEO APRESENTACAO ELEVA LOCKER (WhatsApp)
echo ============================================================
echo.
echo  Arquivo local apos git pull:
echo    presentacao\ELEVA_LOCKER_apresentacao_whatsapp.mp4
echo.
if exist "presentacao\ELEVA_LOCKER_apresentacao_whatsapp.mp4" (
  echo  Abrindo pasta...
  explorer /select,"%CD%\presentacao\ELEVA_LOCKER_apresentacao_whatsapp.mp4"
) else (
  echo  Arquivo nao encontrado. Rode:
  echo    git pull origin cursor/apresentacao-comercial-video-c05c
)
echo.
pause