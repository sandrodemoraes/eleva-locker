# Baixar vídeo de apresentação (WhatsApp)

## Arquivo pronto

| Arquivo | Tamanho | Uso |
|---------|---------|-----|
| `presentacao/ELEVA_LOCKER_apresentacao_whatsapp.mp4` | ~1,6 MB | Enviar no WhatsApp para clientes |

**Conteúdo:** capa ELEVA LOCKER → **entregador no locker** → **WhatsApp no celular** → **morador retirando** → fechamento comercial.

Cenas com **personagens fictícios** (ilustração). Sem áudio — você pode narrar ao enviar ou editar no CapCut.

---

## Opção 1 — Na Matriz (recomendado)

```cmd
cd C:\ElevaLocker
git pull origin cursor/apresentacao-comercial-video-c05c
BAIXAR_VIDEO_APRESENTACAO.bat
```

Copie `presentacao\ELEVA_LOCKER_apresentacao_whatsapp.mp4` para o celular (cabo, Google Drive ou “Enviar para mim” no WhatsApp Web).

---

## Opção 2 — Download direto (GitHub)

Link **raw** (clique com botão direito → Salvar como):

https://github.com/sandrodemoraes/eleva-locker/raw/cursor/apresentacao-comercial-video-c05c/presentacao/ELEVA_LOCKER_apresentacao_whatsapp.mp4

---

## Enviar no WhatsApp

1. No celular: **Documento** ou **Galeria** (se o player importou como vídeo).
2. Tamanho ~1,6 MB — cabe no limite normal do WhatsApp.
3. Sugestão de mensagem:

   > Olá! Segue um vídeo curto do **ELEVA LOCKER** — encomendas inteligentes para condomínios: entregador deposita, morador recebe no WhatsApp e retira 24h. Podemos agendar uma demo na bancada.

---

## Regenerar o vídeo

```cmd
py presentacao\gerar_video_apresentacao.py
```

Substitua imagens em `presentacao\cenas\` para personalizar.