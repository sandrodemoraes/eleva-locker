# tools/eleva-cam

Scripts do PC Eleva Cam (site local + stream + watchdog).

| Arquivo | Uso |
|---------|-----|
| `INICIAR_SITE.bat` / `iniciar_site.sh` | Sobe o Flask (`/eleva-cam` :15000) |
| `INICIAR_TUDO.bat` | Site + Cloudflare Tunnel (uma vez) |
| `INICIAR_WATCHDOG.bat` / `WATCHDOG.ps1` | Mantém site + tunnel vivos; reinicia se caírem |
| `INSTALAR_WATCHDOG.bat` | Startup + Task Scheduler `ElevaCam-Watchdog` |
| `DESINSTALAR_WATCHDOG.bat` | Remove Startup + tarefa |
| `INSTALAR_AUTOINICIO.bat` | Alias → instala o watchdog |
| `INICIAR_AUTOMATICO.bat` | Espera rede e sobe o watchdog (login/Startup) |
| `INICIAR_STREAM.bat` | MediaMTX + ffmpeg → YouTube |
| `env.stream.example` | Modelo da chave YouTube + RTSP |
| `mediamtx.yml.example` | Config MediaMTX |

Guia ops: `docs/ELEVA_CAM_AUTOINICIO.md`  
Setup completo: `docs/ELEVA_CAM_SETUP_PC.md`
