# Eleva Cam — MVP

Câmeras ao vivo em pontos turísticos. Marca separada do Eleva Locker.

**1º ponto:** Serra do Rio do Rastro (Lauro Müller/SC), vista da base.

## URLs

| Rota | Função |
|------|--------|
| `/eleva-cam` | Site público (home + hero) |
| `/eleva-cam/<slug>` | Página de uma câmera |
| `/cameras/ao-vivo` | Alias da home pública |
| `/cameras` | Painel admin (login) |

## Setup no PC do site

Guia passo a passo (clone, Flask, OBS/MediaMTX, YouTube):

→ **`docs/ELEVA_CAM_SETUP_PC.md`**

Scripts: `tools/eleva-cam/` (`INICIAR_SITE.bat`, `INICIAR_STREAM.bat`).

## Domínio (sem misturar marca)

Usamos o domínio já registrado **`elevalocker.com.br`** com subdomínio:

**`elevacam.elevalocker.com.br`** → `/eleva-cam`

→ DNS: **`docs/ELEVA_CAM_DNS.md`**  
→ Sem porta 80/443 (Unifique): **`docs/ELEVA_CAM_CLOUDFLARE_TUNNEL.md`**  
→ Config: `deploy/eleva-cam/`

## Como ligar o stream

1. No PC: `tools\eleva-cam\INSTALAR_WATCHDOG.bat` (mantém Flask + tunnel)
2. Transmita com OBS (`--startstreaming` + chave fixa) ou `INICIAR_STREAM.bat`
3. Painel → **Câmeras** → edite Serra
4. Preencha **URL do canal** com `https://www.youtube.com/channel/UCZwD7aldN9u3Wyl0UneT_Cg`  
   (o site embute a live atual; Video ID é só fallback)
5. Defina `stream_status` = `online`
6. Abra `/eleva-cam`

Sem canal UC… e sem Video ID, o site mostra placeholder “Em breve ao vivo”.

Ops / reboot / erro 1033: **`docs/ELEVA_CAM_AUTOINICIO.md`**

## Modelo de dados

Tabela `cameras`:

- `nome`, `slug`, `local`, `cidade`, `estado`, `descricao`
- `youtube_video_id`, `youtube_channel_url`
- `stream_status` (`online` \| `offline` \| `manutencao`)
- `latitude`, `longitude`, `ordem`, `status`

Seed automático na criação do banco: `serra-do-rio-do-rastro`.

## Arquitetura alvo (próximas fases)

```
Câmera IP (PoE) → MediaMTX / OBS → YouTube Live (RTMP)
                                      ↓
                              Embed no site Eleva Cam
```

Detalhes de marca, privacidade, obra e monetização:
`docs/CHECKLIST-MARCA-SITE-CAMERAS.md` (seção 6).

## Fronteiras de marca

| Marca | Uso |
|-------|-----|
| **Eleva Cam** | Webcam turística / mídia |
| **Eleva Locker** | Smart lockers B2B |
| **Hospedagem** | Kitnets do 3º piso — marca separada (nome a definir) |

A câmera pública filma **só a serra/horizonte**, nunca o interior do prédio.
