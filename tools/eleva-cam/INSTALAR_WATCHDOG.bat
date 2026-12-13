@echo off
setlocal EnableExtensions
cd /d "%~dp0"

echo.
echo  ========================================
echo   elevacam — instalar watchdog
echo  ========================================
echo.
echo  1) Atalho na pasta Inicializar (Startup)
echo  2) Tarefa agendada ElevaCam-Watchdog (logon + 60s)
echo.
echo  O watchdog sobe e reinicia site + cloudflared
echo  se cair — sem precisar reboot do PC.
echo.

set "STARTUP=%APPDATA%\Microsoft\Windows\Start Menu\Programs\Startup"
set "ALVO=%~dp0INICIAR_WATCHDOG.bat"
set "ATALHO=%STARTUP%\elevacam-watchdog.lnk"
set "PS1=%~dp0WATCHDOG.ps1"
set "WORKDIR=%~dp0"

REM Remove atalho antigo so-shot (evita subir 2x site/tunnel no login)
set "ANTIGO=%STARTUP%\elevacam-autoinicio.lnk"
if exist "%ANTIGO%" (
  del /f /q "%ANTIGO%" >nul 2>&1
  echo  Removido atalho antigo elevacam-autoinicio.lnk
)

powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$s = (New-Object -ComObject WScript.Shell).CreateShortcut('%ATALHO%');" ^
  "$s.TargetPath = '%ALVO%';" ^
  "$s.WorkingDirectory = '%WORKDIR%';" ^
  "$s.WindowStyle = 7;" ^
  "$s.Description = 'elevacam watchdog site + Cloudflare Tunnel';" ^
  "$s.Save()"

if exist "%ATALHO%" (
  echo  OK Startup: %ATALHO%
) else (
  echo  [AVISO] Nao criou atalho Startup. Crie manualmente: shell:startup
)

REM Task Scheduler — sobrevive melhor que so Startup em alguns PCs
powershell -NoProfile -ExecutionPolicy Bypass -Command ^
  "$taskName = 'ElevaCam-Watchdog';" ^
  "$ps1 = '%PS1%';" ^
  "$wd = '%WORKDIR%';" ^
  "$action = New-ScheduledTaskAction -Execute 'powershell.exe' -Argument ('-NoProfile -ExecutionPolicy Bypass -WindowStyle Minimized -File \"' + $ps1 + '\" -IntervalSeconds 30') -WorkingDirectory $wd;" ^
  "$trigger = New-ScheduledTaskTrigger -AtLogOn -User $env:USERNAME;" ^
  "$trigger.Delay = 'PT60S';" ^
  "$settings = New-ScheduledTaskSettingsSet -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries -StartWhenAvailable -RestartCount 3 -RestartInterval (New-TimeSpan -Minutes 1) -ExecutionTimeLimit ([TimeSpan]::Zero) -MultipleInstances IgnoreNew;" ^
  "Register-ScheduledTask -TaskName $taskName -Action $action -Trigger $trigger -Settings $settings -Description 'elevacam: reinicia Flask :15000 e cloudflared se cairem' -Force | Out-Null;" ^
  "Write-Host ('  OK Tarefa: ' + $taskName)"

echo.
echo  Pronto. Proximos passos no PC:
echo   - Rode uma vez: INICIAR_WATCHDOG.bat  (teste agora)
echo   - OBS: atalho com --startstreaming  (docs\ELEVA_CAM_AUTOINICIO.md)
echo   - Canal YouTube no /cameras  (embed ao vivo automatico)
echo.
echo  Remover: DESINSTALAR_WATCHDOG.bat
echo.
pause
endlocal
