# elevacam — ligar sozinho e ficar no ar

Quatro camadas: **BIOS** (PC liga) → **Windows** (login) → **watchdog** (site + túnel) → **OBS** (YouTube).

---

## 1. BIOS — ligar o PC quando a energia voltar

1. Reinicie o PC e entre na BIOS (`Del`, `F2` ou `F10` na tela inicial)
2. Procure uma destas opções (nomes variam):
   - **Restore on AC/Power Loss**
   - **AC Power Recovery**
   - **After Power Loss**
   - **Power On After Power Fail**
3. Defina como **Power On** / **Always On** (não `Last State` se quiser sempre ligar)
4. Salve e saia (`F10` → Yes)

Sem isso, o Windows não inicia sozinho depois de um blecaute.

---

## 2. Windows — entrar sozinho (recomendado)

Para o script rodar sem alguém digitar senha:

1. `Win + R` → `netplwiz` → Enter  
2. Desmarque **“Os usuários devem digitar um nome de usuário e uma senha…”**  
3. Informe a senha do usuário `terminal` → OK  

(Em Windows 11 às vezes: `Win + R` → `control userpasswords2`)

---

## 3. Watchdog — site (:15000) + Cloudflare Tunnel

O problema recorrente **sem reboot** (erro **1033**, site morto) é Flask ou `cloudflared` caindo. O watchdog:

- testa `http://127.0.0.1:15000/eleva-cam`
- verifica se o processo `cloudflared` está vivo
- reinicia o que estiver morto a cada ~30s
- loga em `logs\elevacam-watchdog.log`

### Instalar uma vez no PC

```bat
cd C:\Users\terminal\eleva-locker
git fetch origin
git checkout cursor/elevacam-live-recovery-64ea
git pull

cd tools\eleva-cam
INSTALAR_WATCHDOG.bat
```

Isso cria:

| O quê | Onde |
|-------|------|
| Atalho Startup | `%APPDATA%\…\Startup\elevacam-watchdog.lnk` |
| Tarefa agendada | `ElevaCam-Watchdog` (logon + 60s) |

Remove o atalho antigo `elevacam-autoinicio.lnk` (one-shot) para não duplicar.

`INSTALAR_AUTOINICIO.bat` agora só encaminha para o watchdog.

### Testar sem reiniciar

```bat
cd C:\Users\terminal\eleva-locker\tools\eleva-cam
INICIAR_WATCHDOG.bat
```

Deixe a janela aberta (ou confie na tarefa). Em poucos segundos o site e o túnel sobem se estiverem off.

### Remover

```bat
DESINSTALAR_WATCHDOG.bat
```

Ou: `Win + R` → `shell:startup` → apague `elevacam-watchdog`, e no Agendador de Tarefas remova `ElevaCam-Watchdog`.

---

## 4. OBS — transmitir sozinho após o login / reboot

O watchdog sobe **só o site + túnel**. A live do YouTube depende do OBS.

### Atalho com `--startstreaming` (recomendado)

1. Atalho do OBS → **Propriedades**
2. Em **Destino**, coloque os args **fora** das aspas do `.exe`:

```text
"C:\Program Files\obs-studio\bin\64bit\obs64.exe" --startstreaming
```

Errado: `"…\obs64.exe --startstreaming"` (args dentro das aspas → Windows não acha o exe).

3. Coloque esse atalho em `shell:startup` (ou marque abrir com o Windows nas configs do OBS).

### Stream key fixa (não só OAuth)

1. YouTube Studio → **Transmitir** → **Chave de transmissão** (reutilizável / “Stream now”)
2. OBS → **Configurações** → **Transmissão** → serviço **YouTube - RTMPS** **ou** Personalizado com URL + **chave colada**
3. Evite depender só de login OAuth frágil após reboot; a chave fixa reconecta sozinha

### YouTube — embed e “não feito para crianças”

Na live / no canal:

- **Não** marcar como **feito para crianças** (bloqueia ou atrapalha embed)
- Em **Visibilidade / opções da transmissão**: permitir **incorporação** (embed)
- Preferir transmissão **recorrente / mesma chave** no Studio

Sem OBS autoiniciar + stream, o Eleva Cam sobe mas o player fica vazio/erro até alguém clicar **Iniciar transmissão**.

---

## 5. YouTube — embed do canal (sem atualizar Video ID)

Cada live **nova** no YouTube gera um Video ID diferente. O site público agora prefere:

```text
https://www.youtube.com/embed/live_stream?channel=UCZwD7aldN9u3Wyl0UneT_Cg
```

Assim `/cameras` **não precisa** de Video ID novo a cada live, desde que a URL do canal (com `UC…`) esteja salva.

### No painel `/cameras` → Serra

| Campo | Valor |
|-------|--------|
| URL do canal YouTube | `https://www.youtube.com/channel/UCZwD7aldN9u3Wyl0UneT_Cg` |
| YouTube Video ID | opcional (fallback se o embed do canal falhar) |
| stream_status | `online` |

O seed do banco já grava o canal UC… da Serra.

### Limitação

- Sem live ativa no canal, o embed do canal mostra erro do player (esperado para “ao vivo”).
- Handle `@nome` sozinho **não** basta para o embed; use URL com **UC…**.
- Se o YouTube descontinuar `embed/live_stream?channel=`, o fallback é colar o Video ID da live atual em `/cameras` (um passo manual).

---

## 6. Checklist pós-blecaute / “sumiu de novo”

- [ ] BIOS = Power On após energia  
- [ ] Windows com login automático (ou alguém loga)  
- [ ] `INSTALAR_WATCHDOG.bat` já rodado  
- [ ] Log `logs\elevacam-watchdog.log` mostra OK / reinícios  
- [ ] OBS atalho com `--startstreaming` (args fora das aspas) + chave fixa  
- [ ] Live **não** “feito para crianças” + embed permitido  
- [ ] `/cameras` tem URL do canal `UCZwD7aldN9u3Wyl0UneT_Cg`  
- [ ] `cloudflared.exe` em `deploy\eleva-cam\`  
- [ ] `config.tunnel.yml` configurado  

Logs: `logs\elevacam-autoinicio.log`, `logs\elevacam-watchdog.log`
