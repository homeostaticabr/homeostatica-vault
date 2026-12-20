---
titulo: Roteiro Macro e Plano Detalhado — Etapa 0 e Tema 1
camada: _planos
status: concluido_etapa0_tema1
criado_em: 2026-12-20
escopo: Roteiro macro leve do ciclo completo + plano detalhado executável apenas da Etapa 0 e Tema 1
---

# Roteiro Macro e Plano Detalhado — Etapa 0 e Tema 1

## 1. Objetivo e Escopo Fechado

- **Objetivo:** Estabelecer um roteiro macro leve para alinhar e evoluir a plataforma **homeostatica / Algoritmo Emocional®** entre o Second Brain (`02_Homeostatica`) e o ambiente de desenvolvimento/BMAD (`/Users/brunoblanco/saude-mental`), detalhando **apenas a Etapa 0 e o Tema 1** para execução segura após aprovação expressa do fundador.
- **Princípio de governança:** Nenhuma alteração em arquivos de código, Vault ou artefatos BMAD ocorre sem autorização explícita. Toda decisão impactante ou revisão de artefato BMAD anterior exige **parada obrigatória (Gate)** antes da edição.
- **O que NÃO entra na execução deste plano (escopo negativo):** Alterações em produção, backend/banco de dados, DNS na GoDaddy, implementação de i18n no código, construção de Blog/CMS e repaginação visual do Design System. Esses itens constam apenas no roteiro macro e receberão planos próprios após o encerramento do Tema 1.

---

## 2. Diagnóstico Factual do Levantamento Somente Leitura

O levantamento read-only nos dois ambientes confirmou fatos críticos que orientam a Etapa 0 e o Tema 1:

1. **Estado real de Git/GitHub e alerta crítico de segurança:**
   - `02_Homeostatica` (Vault) **não** possui repositório Git.
   - `/Users/brunoblanco/saude-mental` **já é um repositório Git** conectado ao GitHub (`homeostaticabr/algoritmoemocional.git`), com duas branches (`main` e `refactor/design-system`) e **alterações não commitadas em `main`** (7 arquivos modificados + `.agents/skills/openaeo/` + `src/app/(auth)/dashboard/relatorios/_data/`).
   - **Alerta crítico:** `.git/config` em `/Users/brunoblanco/saude-mental` contém um **token pessoal do GitHub (`ghp_...`) em texto claro** na URL do `origin`. Esse token precisa ser revogado imediatamente no GitHub e substituído por autenticação via SSH ou Keychain do macOS.
2. **Estado técnico real de `/Users/brunoblanco/saude-mental`:**
   - Já é uma aplicação **Next.js 16.4.6 (App Router, Turbopack) + React 19.3.1 + TypeScript 7 (`tsgo`) + Tailwind CSS 4.3.5 + Motion 15** com páginas públicas (`/`, `/pessoas`, `/empresas`, `/sobre`, `/login`, `/mapeamento_inicial`) e área logada prototipada (`/dashboard/*`), alimentada por mocks/`localStorage` (`src/lib/blogService.ts`, `src/lib/auth.ts`).
   - Ainda conserva arquivos legados/soltos: `temp-prototype/*.html`, `original-code-imports/*.md`, `Gamificação.md`, `docs/mapeamento_completo.txt` e `.obsidian/`.
3. **Posição exata no framework BMAD (janela de ouro para alinhamento):**
   - Os artefatos WDS (`A-Product-Brief`, `B-Trigger-Map`, `C-UX-Scenarios` com 6 cenários / 26 páginas, `D-Design-System`, `E-Development`) estão preenchidos entre `design-artifacts/` e `_bmad-output/`.
   - As pastas BMM (`_bmad-output/planning-artifacts/`, `implementation-artifacts/`, `test-artifacts/`) estão **totalmente vazias**, assim como `03.1.01_PRD.md` e `03.1.02_Specs.md` no Vault. Corrigir divergências agora evita quebrar dependências de PRD, Arquitetura e Épicos antes que eles existam.
4. **Primeiras divergências concretas já identificadas (amostra para o Tema 1):**
   - **Marketplace vs. Transferência Externa:** `_bmad-output/C-UX-Scenarios/05-marina-suporte-marketplace/05.2-marketplace-consultas` conflita com `01.02_Core`, `01.06_Portfolio`, `01.12_Regulatorio` e `03.1.06_MapaDoSite` (onde Acompanhamento Individual é transferência externa independente, sem marketplace/CRM interno).
   - **Comunidade única vs. 2 Comunidades segregadas:** `02.4-comunidade-apoio` e `src/app/(auth)/dashboard/comunidade` conflitam com as duas comunidades separadas (`B2C` e `B2H`) do Vault.
   - **Blog e E-E-A-T:** `src/lib/blogService.ts` armazena HTML cru com classes Tailwind em `localStorage` e autor fictício (`Dr. Winston Alves`), e não há rota pública `/blog` em `src/app/(public)/`.
   - **Stack e dependências:** `package.json` ainda não instala `zustand` nem `@supabase/supabase-js` (embora citados em `saude-mental/PROJECT_STATE.md` e `03.1.05_TechStack.md`).
   - **Consumo de tokens e governança duplicada:** `saude-mental/PROJECT_STATE.md` cresceu para **53 KB** (~13–15k tokens por leitura), existem dois `AGENTS.md` distintos e um `Gamificação.md` solto na raiz duplicando `01.09_Engajamento.md`.
   - **Design System (para o Tema 4):** `src/app/globals.css` traz cores (`#14572A`, `#00674F`, alertas planos) divergentes do Brand Book saneado em `02.03_DesignSystem.md` e `02.09_Brand/ativos/design-tokens.css`.

---

## 3. Premissas e Decisões Pré-Validadas pelo Fundador (Q1–Q7)

- **Escopo aprovado:** Etapa 0 (Fundação, Segurança, Git e Baixo Consumo de Tokens) + Tema 1 (Arquitetura, Divergências e Convergência BMAD).
- **Internacionalização e Checkout Único (reconciliação Q3 + Q4 + Q5):**
  - A plataforma nasce com **interface e conteúdo comutáveis para PT, EN e ES** (extensível a novos idiomas) desde o início, permitindo que qualquer usuário traduza tudo na tela para espanhol ou inglês.
  - **Desacoplamento arquitetural obrigatório:** separar `locale` (idioma da interface/conteúdo) de `market/billing` (país e gateway de cobrança). Assim, uma pessoa no Brasil pode trocar o site para espanhol ou inglês mantendo o **mesmo checkout brasileiro**, sem alterar nenhuma decisão estratégica já registrada no Vault (`03.1.05_TechStack.md` mantém `Guru + Pagar.me` BR e `Stripe` Internacional atrás de `PaymentService`; `02.01_Analytics.md` mantém a trava de expansão comercial internacional como chave de marketing, não de retrabalho técnico).
  - Não existe "agente separado para espanhol": o requisito é suporte completo de tradução na interface/conteúdo para espanhol.
- **Domínios e DNS:** `.com.br` e `.com` atualmente registrados na **GoDaddy**; fundador aprovou apontar o DNS da GoDaddy para o **Cloudflare DNS (plano gratuito)** na etapa de domínios.
- **Blog/CMS:** Prioridade para **simplicidade operacional máxima** (zero copiar/colar HTML manual), combinando geração de artigos por IA (amigável a Markdown/Git) com operação simples para usuários não técnicos e alinhamento ao CMS previsto em `03.1.06_MapaDoSite.md`.
- **Governança de execução:** Plano aprovado pelo fundador; novas telas/features em `/Users/brunoblanco/saude-mental` estão **congeladas** até o encerramento da Etapa 0 e do Tema 1; repositório `homeostaticabr/algoritmoemocional` confirmado como **Private**; token `ghp_...` confirmado como **ausente do histórico de commits Git** (presente apenas no `.git/config` local).

---

## 4. Roteiro Macro Leve do Ciclo Completo

| Fase | Foco Principal | Entregável-Chave | Dependência |
| :--- | :--- | :--- | :--- |
| **Etapa 0** *(detalhada abaixo)* | Segurança Git/GitHub, blindagem de notas internas, backup do estado atual e protocolo anti-desperdício de tokens | Repositórios protegidos, token revogado, snapshot seguro e contrato operacional enxuto | Aprovação deste plano *(aprovado)* |
| **Tema 1** *(detalhado abaixo)* | Separar vs. Unificar, Mapa de Divergências (com fonte de cada conflito), Fonte Única de Funcionalidades e Convergência BMAD segura | Matriz de Decisão aprovada + artefatos WDS/BMAD convergentes + `PROJECT_STATE.md` enxuto | Conclusão da Etapa 0 |
| **Tema 2** *(plano futuro)* | Arquitetura i18n (PT/EN/ES extensível), desacoplamento `locale` vs. `market/checkout BR`, domínios `.com.br`/`.com` (GoDaddy → Cloudflare DNS) e atualizações internas do Vault (crise/território/privacidade) | Spec de i18n + mapa de rotas/domínios + dicionário extensível + atualizações no Vault (ver 4.1) | Conclusão do Tema 1 |
| **Tema 3** *(plano futuro)* | Arquitetura Blog/CMS simples (comparativo objetivo: **Markdown no Git + Editor Visual leve [ex.: Keystatic]** vs. **CMS no Admin/Supabase** vs. **Headless CMS**), taxonomia editorial multilíngue, SEO/AEO/GEO (`llms.txt`, Schema.org JSON-LD, E-E-A-T, autoria verificada) e melhoria da página **Sobre** | Decisão de CMS + taxonomia multilíngue + spec SEO/AEO/GEO + briefing revisado da página Sobre | Conclusão do Tema 2 |
| **Tema 4** *(plano futuro)* | Comparação sistemática Brand Book (`02.03_DesignSystem.md` + `02.09_Brand/`) vs. `saude-mental/globals.css` e `00-design-system.md`, validação de diferenças, atualização do Design System e repaginação do protótipo com skills de design (`design-web-e-produto`, `impeccable`, `modern-web-guidance`) | Diff validado + Design System único + Preview HTML validado + protótipo repaginado | Conclusão dos Temas 1–3 |
| **Tema 5** *(plano futuro)* | Retomada do BMAD BMM (`planning-artifacts`: PRD, Arquitetura, Épicos/Stories) sincronizado com `03.1.01_PRD.md` e `03.1.02_Specs.md` para entrada em produção | PRD + Arquitetura + Backlog executável sem divergência | Conclusão dos Temas 1–4 |

### 4.1 Atualizações Internas Previstas no Vault para o Modo "PT/EN/ES no Dia 1 + Venda Só no Brasil" (executadas no Tema 2, sob aprovação)

Para que o Second Brain registre oficialmente o desacoplamento entre idioma (`locale`) e operação comercial (`market = BR`), mantendo intactas as decisões de gateway (`03.1.05_TechStack.md`) e a trava comercial internacional (`02.01_Analytics.md`), o plano do Tema 2 incluirá as seguintes atualizações pontuais no Vault:

1. **`00_Nucleo/00.05_Decisoes.md`:** Registrar nova ADR formalizando o desacoplamento `locale (PT/EN/ES extensível)` vs. `market/billing (BR único)` — troca de idioma na interface não altera gateway/moeda nem libera faturamento internacional antes da trava de PMF.
2. **`01_Estrategia/01.12_Regulatorio.md`:** Adicionar diretrizes explícitas para visitantes internacionais acessando `.com` em EN/ES antes da expansão comercial:
   - Aviso claro de disponibilidade comercial restrita ao Brasil no checkout e no seletor/cabeçalho quando fora do BR;
   - Regra de consentimento de privacidade/cookies e aviso territorial caso usuário fora do Brasil responda ao **Mapeamento Inicial** (dados emocionais sensíveis), marcando os pontos que exigem chancela jurídica `⚖️`;
   - Regra de parametrização dos canais de crise por idioma/país (para não exibir apenas `CVV 188 / SAMU 192` a quem está fora do Brasil).
3. **`03_Operacional/03.7_AtendimentoEComunidade/03.7.02_ProtocoloDeCrise.md`:** Incluir tabela parametrizada de linhas de apoio à crise por região/idioma (`BR: CVV 188 / SAMU 192 / UBS`; `EN/ES/Global: 988 EUA, 024 Espanha e diretório internacional findahelpline.com`).
4. **`03_Operacional/03.1_ProdutoTecnologia/03.1.06_MapaDoSite.md` e `03.1.09_ArquiteturaBancoECompliance.md`:** Documentar a separação entre `locale` e `market=BR`, a detecção de região via Cloudflare (`CF-IPCountry`) + domínio `.com.br`/`.com`, e o comportamento do Mapeamento Inicial e de cookies para acessos originados fora do Brasil.

---

## 5. Estratégia Transversal de Baixo Consumo de Tokens, Coordenação e Automação

Para evitar desperdício de contexto e regressões silenciosas em todo o ciclo:

1. **Automação determinística local (0 tokens de LLM):**
   - Usar scripts Python/Node para tudo que é verificável mecanicamente: inventário de pastas/rotas, diff de tokens CSS (`design-tokens.css` vs. `globals.css`), checagem de links (`auditoria/audit.py`), qualidade editorial (`auditoria/auditar_conteudo.py`), auditoria de UI (`scripts/audit_ui.py`), lint e `npm run build`.
   - Criar 1 script leve (`scripts/audit_sync.py` ou similar, no Tema 1) que verifica divergências estruturais básicas entre Vault e `saude-mental` sem precisar pedir à IA para reler arquivos grandes.
2. **Divisão inteligente de papéis e modelos:**
   - **Modelo forte (Planejamento/Decisão):** apenas para arquitetura, mediação de conflitos entre Vault e BMAD e validação de portões.
   - **Modelo rápido (Execução):** executa planos fechados com checkboxes, caminhos exatos e critérios objetivos de conclusão.
   - **Subagente Auditor sem contexto (`research` ou auditoria pontual):** valida `git diff` contra a lista aprovada ao fim de blocos multi-arquivo, sem carregar histórico longo da conversa.
   - **Motor NotebookLM (`notebooklm` MCP):** obrigatório para qualquer verificação científica ou ajuste de conteúdo vinculado às fontes do NotebookLM (economia direta de tokens e rastreabilidade).
3. **Higiene permanente de contexto:**
   - Manter `PROJECT_STATE.md` com **no máximo 6 KB** em ambos os ambientes (enxugando o atual de 53 KB em `saude-mental`).
   - Ler sempre `00.02_IndiceDePerguntas.md` e `## Síntese decisória` antes de abrir qualquer arquivo longo; nunca reler corpora de `03.2_ProdutoConteudo/` ou `99_Arquivo/`.

---

## 6. Plano Detalhado — Etapa 0: Fundação, Segurança, Git/GitHub e Blindagem

### Objetivo da Etapa 0
Eliminar o risco imediato de segurança e perda de trabalho, instituir versionamento Git/GitHub limpo para os dois ambientes e impedir qualquer vazamento de notas internas do Vault para o repositório de código ou deploys futuros.

### Estratégia Recomendada de Versionamento e Proteção (para validação na execução)
- **Dois repositórios privados distintos no GitHub (não misturar Vault dentro do repo do app):**
  1. `homeostaticabr/algoritmoemocional` (**Privado**) → código Next.js + artefatos BMAD/WDS estritamente necessários à engenharia/UI.
  2. `homeostaticabr/homeostatica-vault` (**Privado**, a criar) → versionamento e backup completo do Second Brain `02_Homeostatica`, totalmente isolado do pipeline da Vercel.
- **Camadas de blindagem contra vazamento:**
  - `.gitignore` estrito no Vault (ignorando `.obsidian/workspace*.json`, `.trash/`, segredos e temporários) e em `saude-mental` (garantindo que `.obsidian/`, `.env*`, credenciais e dumps locais nunca entrem).
  - `.vercelignore` (quando entrar em deploy) bloqueando `_bmad/`, `_bmad-output/`, `design-artifacts/`, `docs/`, `original-code-imports/` e `temp-prototype/` do bundle de publicação.
  - Remoção definitiva de tokens em texto claro do `.git/config`, migrando para SSH ou `gh auth login` (macOS Keychain).

### Arquivos Exatos a Ler / Inspecionar / Editar na Etapa 0
- **Leitura/inspeção:**
  - `/Users/brunoblanco/saude-mental/.git/config` *(somente verificação de remoção de credencial)*
  - `/Users/brunoblanco/saude-mental/.gitignore`
  - `/Users/brunoblanco/Obsidian Vault/Grupo Marab/02_Homeostatica/.gitignore` *(verificar se existe)*
- **Edição/criação (somente após aprovação):**
  - `/Users/brunoblanco/saude-mental/.gitignore` *(se faltar alguma regra de blindagem)*
  - `/Users/brunoblanco/Obsidian Vault/Grupo Marab/02_Homeostatica/.gitignore` *(novo)*
  - Branches/commits de segurança em `/Users/brunoblanco/saude-mental` e inicialização Git em `02_Homeostatica` *(somente após aprovação)*

### Tarefas da Etapa 0
- [x] **0.1 [AÇÃO HUMANA URGENTE — Fundador]:** Revogar no GitHub o token `ghp_...` atualmente exposto em texto claro em `/Users/brunoblanco/saude-mental/.git/config` *(repositório já confirmado como **Private** e token confirmado como ausente do histórico Git)* e configurar autenticação segura via **SSH** (geração da chave local + cadastro da chave pública `.pub` no GitHub).
- [x] **0.2 [Agente — após 0.1]:** Limpar a URL do `origin` em `/Users/brunoblanco/saude-mental` (removendo qualquer credencial embutida) e testar conectividade segura com o GitHub sem alterar histórico.
- [x] **0.3 [Agente]:** Proteger 100% do trabalho atual em `/Users/brunoblanco/saude-mental` antes de qualquer mudança: inspecionar `git diff` dos 7 arquivos modificados + arquivos untracked em `main`, e criar uma branch/commit de snapshot de segurança (`backup/pre-alinhamento-2026-12-20`) mantendo a branch `refactor/design-system` intacta para conferência.
- [x] **0.4 [Agente — somente leitura]:** Auditar quais arquivos sensíveis ou internos já estão rastreados pelo Git em `/Users/brunoblanco/saude-mental` (`_bmad-output/`, `design-artifacts/`, `original-code-imports/`, `docs/mapeamento_completo.txt`, `Gamificação.md`, `src/data/questionarios/`) e classificar risco de exposição.
- [x] **0.5 [PARADA OBRIGATÓRIA — Gate 0]:** Apresentar ao fundador o relatório de `0.3` e `0.4` e solicitar aprovação para: (a) manter 2 repositórios privados separados (`algoritmoemocional` + novo `homeostatica-vault`), (b) regras finais de `.gitignore` / `.vercelignore` e (c) destinação da branch `refactor/design-system` e dos arquivos não commitados. *(Aprovado pelo fundador em 20/12/2026: G0.1 push fast-forward, G0.2 2 repos privados, G0.3 `.gitignore`+`.vercelignore`, G0.4 manter snapshot e remover branch já incorporada `refactor/design-system`.)*
- [x] **0.6 [Agente — após Gate 0]:** Inicializar Git em `02_Homeostatica` com `.gitignore` adequado ao Obsidian (excluindo `.obsidian/workspace*.json`, `.trash/`, `.DS_Store`, segredos), fazer commit inicial de baseline e conectar ao repositório privado `homeostaticabr/homeostatica-vault` (após criação pelo fundador no GitHub).
- [x] **0.7 [Verificação da Etapa 0]:** Confirmar `git status` limpo em ambos os repositórios, ausência de credenciais em `.git/config`, ambos remotos privados e snapshot de segurança preservado.

### Critério de Conclusão da Etapa 0
- Zero credenciais em texto claro no disco; ambos os repositórios sob controle de versão Git com backup privado no GitHub; trabalho pré-existente em `saude-mental` salvo em snapshot seguro; fronteira de blindagem contra vazamento aprovada pelo fundador.

---

## 7. Plano Detalhado — Tema 1: Arquitetura de Pastas, Mapa de Divergências e Convergência BMAD

### Objetivo do Tema 1
Decidir com base factual se os ambientes ficam separados ou unificados, mapear todas as divergências entre Vault e `/Users/brunoblanco/saude-mental` apontando a fonte exata de cada uma, definir a **fonte única de funcionalidades** e executar (somente após aprovação) o ajuste seguro nos artefatos BMAD anteriores sem quebrar dependências.

### Recomendação Preliminar de Arquitetura (a validar no Gate 1A)
- **Manter os dois ambientes separados com papéis claros e contrato unidirecional:**
  - `02_Homeostatica` (Vault) = **Fonte Única de Verdade de Negócio** (Estratégia, Compliance/Regulatório, Conteúdo Científico/Editorial, Brand Book, Decisões/ADRs).
  - `/Users/brunoblanco/saude-mental` (App + BMAD) = **Fonte Única de Verdade de Implementação** (Código Next.js, rotas, componentes e artefatos BMAD derivados), sem duplicar documentos estratégicos soltos na raiz (como `Gamificação.md`).
- **Fonte Única de Funcionalidades:** Consolidar a lista canônica de features (com status `MVP / Pós-MVP / Removida` e referência cruzada às rotas e papéis RBAC) em um único ponto mestre — preparando o terreno limpo para gerar `03.1.01_PRD.md` e `_bmad-output/planning-artifacts/prd.md` no Tema 5 sem duplicidade divergente.

### Arquivos Exatos a Ler / Cruzar no Tema 1 (Leitura Cirúrgica — Baixo Token)
- **No Vault (`02_Homeostatica`) — consulta pontual apenas se necessário confirmar detalhes além do índice em memória:**
  - `01_Estrategia/01.02_Core.md` (síntese + comunidades/funcionalidades)
  - `01_Estrategia/01.05_Publicos.md`, `01.06_Portfolio.md`, `01.08_Jornada.md`, `01.09_Engajamento.md`, `01.12_Regulatorio.md`
  - `03_Operacional/03.1_ProdutoTecnologia/03.1.04_LogicaDosQuestionarios.md`, `03.1.05_TechStack.md`, `03.1.06_MapaDoSite.md`, `03.1.07_Permissoes.md`, `03.1.09_ArquiteturaBancoECompliance.md`
- **Em `/Users/brunoblanco/saude-mental`:**
  - `PROJECT_STATE.md`, `AGENTS.md`, `Gamificação.md`, `package.json`, `next.config.mjs`
  - `design-artifacts/A-Product-Brief/project-brief.md`
  - `_bmad-output/B-Trigger-Map/trigger-map.md`, `feature-impact-analysis.md` e índice das 5 personas
  - `_bmad-output/C-UX-Scenarios/00-ux-scenarios.md` e resumos dos 6 cenários (`01` a `06`)
  - `_bmad-output/_progress/00-design-log.md`
  - `src/lib/blogService.ts`, `src/lib/auth.ts`, `src/lib/emotions.ts`, `src/data/questionarios/` (apenas estrutura/cabeçalhos)

### Tarefas do Tema 1
- [x] **1.1 [Script determinístico local — 0 tokens]:** Gerar um inventário estruturado comparando automaticamente rotas existentes em `src/app/`, cenários em `_bmad-output/C-UX-Scenarios/`, páginas previstas em `03.1.06_MapaDoSite.md`, dependências de `package.json` vs. `03.1.05_TechStack.md` e arquivos legados/duplicados em `saude-mental` (`temp-prototype/`, `original-code-imports/`, `Gamificação.md`, diretórios vazios em `design-artifacts/`).
- [x] **1.2 [Agente — leitura cirúrgica]:** Produzir a **Matriz Completa de Divergências (Vault × `saude-mental`)** organizada em 6 eixos:
  1. **Produto, Escopo e Funcionalidades** (ex.: Marketplace de Consultas vs. Transferência Externa; Comunidade única vs. B2C/B2H; Blog público ausente; Questionários/Resultados e áreas logadas).
  2. **Stack Técnica e Dependências** (`03.1.05_TechStack.md` vs. `package.json` vs. `saude-mental/PROJECT_STATE.md`).
  3. **Personas, Públicos e Jornadas** (`01.05_Publicos` / `01.08_Jornada` vs. `B-Trigger-Map` / `C-UX-Scenarios`).
  4. **Gamificação, Engajamento e Regras de Negócio** (`01.09_Engajamento.md` vs. `Gamificação.md` e `src/app/(auth)/dashboard/jornada`).
  5. **Compliance, Conteúdo e Dados** (`01.12_Regulatorio.md` / `02.04_DiretrizDeComunicacao.md` vs. mocks em `blogService.ts`, autoria fictícia, avisos `18+` e crise).
  6. **Governança e Higiene de Contexto** (dois `AGENTS.md`, `PROJECT_STATE.md` de 53 KB, `.obsidian/` em `saude-mental`, artefatos legados).
  - *Regra obrigatória da matriz:* Para cada divergência, explicitar **ID (`DIV-01`...)**, **Fonte A (arquivo no Vault)**, **Fonte B (arquivo em `saude-mental`)**, **Impacto no BMAD** e **Recomendação**, sem inferir nenhuma decisão.
- [x] **1.3 [PARADA OBRIGATÓRIA — Gate 1A (Decisões de Arquitetura e Divergências)]:** Apresentar ao fundador:
  - Decisão **Separar vs. Unificar** os dois ambientes;
  - Definição da **Fonte Única de Funcionalidades**;
  - A **Matriz de Divergências (`DIV-01`...)** para deliberação explícita item a item.
  *(Aprovado pelo fundador em 20/12/2026: `ARQ-01/02` aprovados; `DIV-01` remover Cenário `05` inteiro; `DIV-03` incluir 4 blocos do Blog [home, categorias, artigos e CMS]; `DIV-04` trazer branch `backup/pre-alinhamento-2026-12-20` para `main`; `DIV-08` retroalimentar `03.1.05` + `PROJECT_STATE.md` com observabilidade e libs atuais; demais `DIV-*` conforme recomendação.)*
- [x] **1.4 [Agente — após Gate 1A]:** Desenhar o **Plano Cirúrgico de Convergência BMAD**, mapeando exatamente quais artefatos WDS (`A-Product-Brief`, `B-Trigger-Map`, `C-UX-Scenarios`, `00-design-log.md`) precisam de atualização (seguindo o fluxo seguro de correção de curso do BMAD, preservando integridade entre fases e mantendo `planning-artifacts/` limpo para o Tema 5) e quais arquivos legados serão arquivados ou removidos.
- [x] **1.5 [PARADA OBRIGATÓRIA — Gate 1B (Autorização Pré-Edição BMAD)]:** Apresentar a lista fechada *"O que entra/altera"* vs. *"O que sai/é arquivado"* (incluindo impacto em cada arquivo BMAD) e aguardar autorização expressa antes de aplicar qualquer edição. *(Aprovado integralmente pelo fundador em 20/12/2026, incluindo Better Stack/UptimeRobot, Vercel Speed Insights e Resend em `03.1.05_TechStack.md`.)*
- [x] **1.6 [Agente — somente após Gate 1B]:** Executar as atualizações convergentes aprovadas:
  - Atualizar artefatos BMAD aprovados e registrar o ajuste em `_bmad-output/_progress/00-design-log.md` (e em `00_Nucleo/00.05_Decisoes.md` no Vault, se houver ADR nova);
  - Publicar a **Fonte Única de Funcionalidades** e o contrato de fronteira entre `02_Homeostatica` e `saude-mental`;
  - Enxugar `saude-mental/PROJECT_STATE.md` de 53 KB para ≤ 6 KB e harmonizar os `AGENTS.md` (sem conflito entre si);
  - Aplicar a limpeza/arquivamento de arquivos legados aprovados (sem quebrar `npm run build`).
- [x] **1.7 [Auditoria e Fechamento do Tema 1]:** Executar verificações determinísticas (`python3 auditoria/audit.py` no Vault; `npm run audit:ui` e `npm run build` em `saude-mental`), acionar **Subagente Auditor sem contexto** para conferir o `git diff` contra cada decisão aprovada em `Gate 1A` e `Gate 1B`, atualizar `PROJECT_STATE.md` em ambos os ambientes e sinalizar prontidão para o plano detalhado do **Tema 2 (i18n + Domínios + Checkout Único)**.

### Critério de Conclusão do Tema 1
- Decisão separar vs. unificar formalizada; 100% das divergências `DIV-*` resolvidas por decisão explícita do fundador; artefatos BMAD `A–C` coerentes com o Vault e sem dependências quebradas; Fonte Única de Funcionalidades publicada; `saude-mental/PROJECT_STATE.md` ≤ 6 KB; `audit.py`, `npm run audit:ui` e `npm run build` passando sem erros novos; auditoria independente concluída.
