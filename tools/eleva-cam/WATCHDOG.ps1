# elevacam — watchdog: mantém Flask :15000 + cloudflared vivos
# Rode via INICIAR_WATCHDOG.bat ou tarefa agendada (INSTALAR_WATCHDOG.bat)
param(
    [int]$IntervalSeconds = 30,
    [switch]$Once
)

$ErrorActionPreference = "Continue"
$ScriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$RepoRoot = (Resolve-Path (Join-Path $ScriptDir "..\..")).Path
$DeployDir = Join-Path $RepoRoot "deploy\eleva-cam"
$LogDir = Join-Path $RepoRoot "logs"
$LogFile = Join-Path $LogDir "elevacam-watchdog.log"
$SiteBat = Join-Path $ScriptDir "INICIAR_SITE.bat"
$TunnelBat = Join-Path $DeployDir "INICIAR_TUNNEL.bat"
$HealthUrl = "http://127.0.0.1:15000/eleva-cam"
$LockFile = Join-Path $LogDir "elevacam-watchdog.lock"

function Write-Log([string]$msg) {
    $line = "[{0}] {1}" -f (Get-Date -Format "yyyy-MM-dd HH:mm:ss"), $msg
    try {
        if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir -Force | Out-Null }
        Add-Content -Path $LogFile -Value $line -Encoding UTF8
    } catch {}
    Write-Host $line
}

function Test-SiteUp {
    try {
        $resp = Invoke-WebRequest -Uri $HealthUrl -UseBasicParsing -TimeoutSec 5
        return ($resp.StatusCode -ge 200 -and $resp.StatusCode -lt 500)
    } catch {
        return $false
    }
}

function Test-CloudflaredUp {
    $procs = Get-Process -Name "cloudflared" -ErrorAction SilentlyContinue
    return ($null -ne $procs -and @($procs).Count -gt 0)
}

function Start-Site {
    if (-not (Test-Path $SiteBat)) {
        Write-Log "ERRO: falta $SiteBat"
        return
    }
    Write-Log "Subindo site (Flask :15000)..."
    Start-Process -FilePath $env:ComSpec -ArgumentList "/c `"$SiteBat`"" -WorkingDirectory $RepoRoot -WindowStyle Minimized
}

function Start-Tunnel {
    if (-not (Test-Path $TunnelBat)) {
        Write-Log "ERRO: falta $TunnelBat"
        return
    }
    Write-Log "Subindo Cloudflare Tunnel..."
    Start-Process -FilePath $env:ComSpec -ArgumentList "/c `"$TunnelBat`"" -WorkingDirectory $DeployDir -WindowStyle Minimized
}

function Ensure-SingleInstance {
    if (Test-Path $LockFile) {
        try {
            $oldPid = [int](Get-Content $LockFile -ErrorAction Stop | Select-Object -First 1)
            $alive = Get-Process -Id $oldPid -ErrorAction SilentlyContinue
            if ($alive -and $oldPid -ne $PID) {
                Write-Log "Outro watchdog ja roda (PID $oldPid). Saindo."
                exit 0
            }
        } catch {}
    }
    if (-not (Test-Path $LogDir)) { New-Item -ItemType Directory -Path $LogDir -Force | Out-Null }
    Set-Content -Path $LockFile -Value $PID -Encoding ASCII
}

function Clear-Lock {
    try {
        if (Test-Path $LockFile) {
            $cur = Get-Content $LockFile -ErrorAction SilentlyContinue | Select-Object -First 1
            if ("$cur" -eq "$PID") { Remove-Item $LockFile -Force -ErrorAction SilentlyContinue }
        }
    } catch {}
}

Ensure-SingleInstance
Write-Log "Watchdog iniciado (intervalo ${IntervalSeconds}s). Repo=$RepoRoot"

try {
    do {
        $siteOk = Test-SiteUp
        $tunnelOk = Test-CloudflaredUp

        if (-not $siteOk) {
            Write-Log "Site OFF — reiniciando"
            Start-Site
            Start-Sleep -Seconds 8
        }

        if (-not $tunnelOk) {
            Write-Log "cloudflared OFF — reiniciando (erro 1033 se publico cair)"
            Start-Tunnel
            Start-Sleep -Seconds 5
        }

        if ($siteOk -and $tunnelOk) {
            # heartbeat leve a cada ciclo OK (evita log flood: so a cada ~5 min)
            $stampFile = Join-Path $LogDir "elevacam-watchdog.ok"
            $needHeartbeat = $true
            if (Test-Path $stampFile) {
                $age = (Get-Date) - (Get-Item $stampFile).LastWriteTime
                if ($age.TotalMinutes -lt 5) { $needHeartbeat = $false }
            }
            if ($needHeartbeat) {
                Write-Log "OK site+tunnel"
                Set-Content -Path $stampFile -Value (Get-Date -Format o) -Encoding ASCII
            }
        }

        if ($Once) { break }
        Start-Sleep -Seconds $IntervalSeconds
    } while ($true)
} finally {
    Clear-Lock
    Write-Log "Watchdog encerrado"
}
