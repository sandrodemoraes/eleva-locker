# ELEVA LOCKER — Catálogo do produto (análise comercial)

**Para:** Sandro / equipe comercial  
**Objetivo:** Visão única do que o ELEVA LOCKER oferece a cada público, o que já está validado na bancada e o que compõe a plataforma em evolução.

**Referências:** `docs/PROJETO.md`, bancada Matriz (totem, ESP32, WhatsApp), branches `fase-3` a `fase-5`, LGPD, multi-site.

---

## 1. O que é o produto

O **ELEVA LOCKER** é uma **plataforma de encomendas inteligentes**: armário físico com compartimentos eletrônicos, controlado por software e placas **ESP32**, com **painel web** para operação e **totem** para o morador retirar 24 horas.

**Proposta central:** resolver a **última milha** no condomínio — entregador ou portaria deposita em segundos; o morador recebe **código no WhatsApp** (ou SMS/e-mail) e retira quando quiser, sem fila na portaria.

**Modelo de negócio:** **B2B2C** — ELEVA licencia para administradoras/condomínios (**empresa cliente**), que operam armários; o **morador** é o usuário final.

---

## 2. Jornadas por público

### 2.1 Morador / cliente final

| O que oferece | Detalhe |
|---------------|---------|
| Retirada 24h | Totem no hall ou na portaria, tela dedicada (modo quiosque) |
| Código de 6 dígitos | Gerado no depósito, válido pelo prazo configurável (ex.: 7 dias) |
| WhatsApp | Mensagem com código, nome e **endereço do armário** (sem expor IP interno) |
| QR Code | Leitura no totem para retirada sem digitar (rota `/totem/scan`) |
| Ajuda | Botão no totem → WhatsApp da portaria + registro no painel |
| PWA | Instalação do totem como “app” no tablet/celular |

### 2.2 Síndico / administradora

| O que oferece | Detalhe |
|---------------|---------|
| Menos pressão na portaria | Depósito guiado; menos pacote perdido em balcão |
| Rastreabilidade | Logs: quem depositou, quando, compartimento, retirada |
| Multi-armário | Vários lockers por condomínio ou rede de condomínios |
| Relatórios | Ocupação, encomendas por período, retidas (branches completas) |
| LGPD | Políticas públicas, retenção configurável, direitos do titular (módulo admin) |
| Portal do cliente | Visão de uso, contrato e faturas (plano comercial) |

### 2.3 Portaria / operador

| O que oferece | Detalhe |
|---------------|---------|
| Painel web | Dashboard, encomendas, armários, compartimentos |
| Depósito rápido | Seleciona compartimento livre, destinatário, confirma — abre porta via ESP |
| Depósito no totem | Mapa de portas, busca de morador, PIN opcional |
| Retirada assistida | Operador pode retirar encomenda retida / administrativa |
| Perfis | **Administrador** vs **Operador** (escopo e permissões) |
| Reenvio de notificação | Se morador não recebeu WhatsApp |

### 2.4 ELEVA (fabricante / operador da plataforma)

| O que oferece | Detalhe |
|---------------|---------|
| Multi-empresa | Cadastro B2B (CNPJ, responsável, WhatsApp corporativo) |
| Multi-site | Unidades/franquias com seletor no painel + API por site |
| IoT | Cadastro ESP32, heartbeat, online/offline, sync firmware |
| Bancada 8–64 portas | Vários ESP por armário (ex.: 24 portas = 3 placas) |
| Backup | Rotação automática, espelho em disco D, ZIP seguro (produção Windows) |
| API pública v1 | Integrações: status, armários, encomendas (`X-API-Key`) |
| Comercial embutido | Planos, contratos, faturas, limites por cota |
| Implantação | Modelo A (servidor local no condomínio, offline-first) + WireGuard só gestão |

---

## 3. Módulos da plataforma

### 3.1 Operacionais (dia a dia)

| Módulo | Funções principais |
|--------|-------------------|
| **Dashboard** | KPIs: usuários, armários, compartimentos, pendentes, atividade recente |
| **Usuários** | CRUD, perfis, senha com hash |
| **Empresas** | Clientes B2B, endereço, contatos |
| **Armários** | Cadastro, endereço, status, vínculo empresa/site, até 64 portas |
| **Compartimentos** | Número, tamanho P/M/G, relé, ESP, livre/ocupado |
| **Encomendas** | Depósito, retirada, status, transportadora, QR, retidas |
| **ESP32** | Token, IP, teste de relé, sync, bancada multi-placa |
| **Totem** | Fluxo morador: depósito (operador) + retirada (código/QR) |
| **Notificações** | WhatsApp (Evolution/Meta), e-mail, SMS; fila e lembretes |
| **Logs** | Auditoria de ações críticas |

### 3.2 Comerciais (SaaS)

| Módulo | Funções principais |
|--------|-------------------|
| **Planos** | Starter / Profissional / Enterprise + limites |
| **Contratos** | Empresa ↔ plano, vigência, status |
| **Faturas** | Ciclo mensal, pendente/pago/vencido |
| **Financeiro** | MRR, visão de inadimplência (dashboard) |
| **Portal** | Autoatendimento do cliente B2B |

**Tabela de referência (`docs/PROJETO.md`):**

| Plano | Preço/mês | Armários | Compartimentos | Encomendas/mês |
|-------|-----------|----------|----------------|----------------|
| Starter | R$ 199 | 1 | 20 | 500 |
| Profissional | R$ 499 | 5 | 100 | 2.000 |
| Enterprise | R$ 1.499 | Ilimitado | Ilimitado | Ilimitado |

Add-ons documentados: WhatsApp (+R$ 99/mês), locação de hardware (+R$ 150/armário).

### 3.3 Técnicos / escala

| Capacidade | Benefício para venda |
|------------|---------------------|
| **Offline-first** | Operação na LAN; internet só para WhatsApp e gestão remota |
| **Firmware ESP32** | Cache de códigos, fila de eventos, sync ao voltar |
| **PostgreSQL** | Produção multi-site |
| **LGPD fases 1–4** | Consentimento, titular, retenção, máscara de dados |
| **HTTPS / domínio** | Links públicos no WhatsApp (Fase 3 rede) |
| **WireGuard** | Matriz enxerga sites remotos sem colocar operação no túnel |

---

## 4. Hardware e instalação

| Item | Descrição comercial |
|------|---------------------|
| Armário metálico | Compartimentos com fechadura acionada por relé |
| ESP32 + placa relé | 8 a 64 portas por armário (escala com várias placas) |
| Tablet / celular | Totem com Fully Kiosk ou PWA |
| Mini PC Windows | Servidor local recomendado (Modelo A) |
| MikroTik (opcional) | Rede dedicada dentro do armário + VPN para sede (escala) |

**Kit validado na bancada:** Matriz 16 portas, totem v2.4.x, Evolution WhatsApp local, ESP `.104` / `.155`.

---

## 5. Fluxo que o cliente entende (demo em 60 segundos)

1. **Entregador/portaria** deposita pacote → escolhe morador e compartimento → porta abre.
2. **Sistema** gera código e envia **WhatsApp** com local do armário.
3. **Morador** vai ao totem, digita código (ou QR) → porta abre → retira.

---

## 6. Diferenciais para usar na conversa comercial

1. **Não é só um armário** — é software + IoT + notificação + auditoria.
2. **Offline-first** — condomínio não para se a internet oscilar (operação na rede local).
3. **WhatsApp nativo** — canal que o morador já usa (Evolution self-hosted ou API oficial).
4. **Escala ELEVA** — mesmo produto da bancada para 1 condomínio ou dezenas de sites.
5. **LGPD pensada** — adequação progressiva sem parar operação.
6. **Marca própria** — identidade visual ELEVA Locker (UI verde, totem profissional).

---

## 7. Matriz de maturidade (transparência interna)

Use na venda conforme o que já está **ligado naquele cliente**:

| Capacidade | Bancada / Matriz (validado) | Plataforma completa (branches) |
|------------|----------------------------|--------------------------------|
| Painel CRUD | Sim | Sim + filtros, detalhe armário |
| Depósito / retirada | Sim (painel + totem) | Sim |
| ESP32 real | Sim | Sim + firmware sync |
| WhatsApp | Sim (Evolution) | Sim + fila/retry |
| Multi-site / API v1 | Piloto documentado | Sim |
| Planos / faturas | Documentado | Implementado (fase 4) |
| LGPD flags | Parcial / config | Módulos admin |

**Regra de ouro comercial:** demonstrar o que está **no ambiente do cliente**; usar este catálogo como visão de **pacote completo** e roadmap.

---

## 8. Materiais de apoio

| Arquivo | Uso |
|---------|-----|
| `presentacao/apresentacao_clientes.html` | Slides autoplay para gravar ou apresentar em TV |
| `docs/ROTEIRO_VIDEO_APRESENTACAO.md` | Narração sugerida (voz Sandro) |
| Vídeo `eleva_locker_apresentacao_clientes.mp4` | Demo ~2 min com cenas: entregador, WhatsApp, retirada (fictícias) |
| `presentacao/cenas/*.jpg` | Imagens das cenas — regenere com `gerar_video_apresentacao.py` |

---

*Documento gerado para apoio comercial ELEVA LOCKER — revisar preços e módulos antes de proposta formal.*