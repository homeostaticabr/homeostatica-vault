---
tipo: plano
bloco: Planos
status: pronto_para_duelo_ab_4b
resumo: "Plano mestre do Tema 4: reconciliação Brand Book vs. código, espectro de voz por momento da jornada, arquitetura de páginas (Institucional, Vendas e LPs de Tráfego), spec de ícones únicos e protocolo do Duelo A/B (design-web-e-produto vs. impeccable) em Home e Dashboard."
revisado: 20/12/2026
tags:
  - plano
  - tema-4
  - design-system
  - copy
  - icones
  - piloto-ab
---

# Plano Mestre do Tema 4: Design System, Voz, Ícones Únicos e Piloto A/B

## Objetivo e escopo fechado

Transformar o protótipo `saude-mental` em uma experiência visual e verbal encantadora, 100% aderente ao Brand Book (`02_Tatico/02.03_DesignSystem.md` e `02_Tatico/02.09_Brand/ativos/design-tokens.css`), às Diretrizes de Comunicação (`02_Tatico/02.04_DiretrizDeComunicacao.md`) e ao teto regulatório (`01_Estrategia/01.12_Regulatorio.md`).

O escopo desta rodada protege a cota de tokens e a qualidade editorial ao delegar **exclusivamente a execução visual isolada** aos agentes paralelos, mantendo estratégia, copy, arquitetura de página, compliance e validação QA centralizados neste Hub. Nenhuma edição no repositório `saude-mental` ou em documentos de negócio do cofre ocorre antes da aprovação do **Gate 4A**.

---

## 1. Modelo de delegação (Hub Cérebro + Chats Paralelos Protegidos)

### O que FICA no Hub (Fundador + agente de alto raciocínio)

- Reconciliação oficial dos tokens do Brand Book contra o código atual.
- Calibração do espectro de voz por momento da jornada.
- **Laboratório Interativo de Copy:** redação de rascunhos reais, leitura sensorial pelo fundador, iteração e travamento `verbatim` de cada tela antes de delegar design.
- Decisões comerciais e de arquitetura de páginas (o que pertence ao Institucional, à Página de Vendas interna e às futuras Landing Pages de Tráfego Pago).
- Especificação fechada da biblioteca de ícones únicos em SVG.
- Preparação do pacote enxuto de contexto e dos briefs autocontidos para cada chat paralelo.
- Validação QA final (`audit_ui.py`, `audit_sync.py`, `npm run build`, conferência de marca e compliance) antes de mesclar na branch `main`.

### O que VAI para os chats paralelos (agentes executores isolados)

- Exclusivamente engenharia visual: composição de layout, ritmo espacial, hierarquia tipográfica, aplicação de superfícies dentro dos tokens oficiais, micro-interações, responsividade, estados extremos e geração de **Preview HTML Isolado** ou branch Git própria (`feat/ui-...` / `exp/...`).
- **Proibição expressa nos briefs paralelos:** nenhum agente executor pode reescrever copy travada (`verbatim`), inventar cores ou fontes fora do Brand Book, alterar preços ou criar claims clínicos.

### Estratégia de tier de modelo para o Piloto A/B (`4B`) vs. escala (`4C`)

- **Etapa `4B` (Piloto A/B — definição da identidade visual-mãe):** utiliza **agentes de alto raciocínio** para estabelecer a identidade visual sistêmica de **todo o ecossistema** (~26 rotas públicas e logadas, nunca isolada a 2 páginas soltas), testando **2 cenários estéticos** dentro do Brand Book e da copy travada:
  - *Cenário 1:* Evolução & Polishing da estrutura atual existente.
  - *Cenário 2:* Proposta visual reimaginada do zero.
- **Etapa `4C` (Ondas 0 a 4 — aplicação tela a tela):** após aprovação da identidade visual-mãe, a execução das demais telas escala em agentes isolados mais econômicos.

### Cuidados técnicos obrigatórios das 2 skills confirmadas

- **`design-web-e-produto`:** consome `design-tokens.css` e `brand-book.md` (mais Swipe File local opcional), e respeita dois portões obrigatórios: Portão 1 (plano visual em 4 a 6 eixos) e Portão 2 (**Preview HTML Isolado** aprovado no navegador antes de editar código de produção).
- **`impeccable`:** exige `PRODUCT.md` e `DESIGN.md` pré-populados (em `saude-mental/.agents/context/` ou via `IMPECCABLE_CONTEXT_DIR`) para evitar que a skill dispare `impeccable teach` e desperdice cota. O brief também inclui cláusula explícita de **travamento de paleta e tipografia** para neutralizar o *"Category-reflex check"* da skill, direcionando 100% da criatividade para composição, hierarquia, ritmo e micro-interações dentro dos tokens oficiais da Homeostatica.

---

## 2. Espectro de voz da marca (1 marca, 3 registros por momento da jornada)

A voz permanece ancorada em [[02.04_DiretrizDeComunicacao]] (Briefing de estilo de escrita nas linhas 64 a 76 e Referência canônica de voz B2H nas linhas 78 a 87), modulando proximidade e intensidade conforme o momento da pessoa:

| Registro | Superfícies | Tom e função | Limites inegociáveis |
| :--- | :--- | :--- | :--- |
| **Registro A: Verdade Sóbria e Guia Lúcido** | Exterior, Institucional e Aquisição (`/`, `/pessoas`, `/empresas`, `/sobre`, `/blog`) | Fala a verdade sem evasão nem anestesia, abre pela cena cotidiana e fisiológica concreta, usa contrastes lúcidos que geram identificação real e aponta uma saída prática. | Zero clichês de bem-estar, zero travessão (`—`), zero fórmulas binárias (`"não é X, é Y"`), zero tom sensacionalista ou promessa clínica. |
| **Registro B: Clareza Decisória e Transparência** | Conversão interna (`/dashboard/vendas` e checkout) | Estrutura a oferta mista (`Algoritmo Emocional®` + acervo editorial + 14 Dossiês Científicos no B2H), apresenta preços oficiais de [[01.06_Portfolio]], responde objeções reais sem pressão artificial e exibe aviso transparente `BRL` / áudio em português (`ADR-003`). | Preços exatamente iguais a [[01.06_Portfolio]], zero escassez inventada, zero garantia clínica, aviso educativo visível. |
| **Registro C: Guia Delicado, Carinhoso e Silencioso** | Interior da plataforma (`/dashboard`, Diário, Farmácia Emocional, Jornada, Comunidade) | Acolhimento humano, delicado e concreto para quem já está em jornada prática, conectado às 420 mensagens de [[03.1.08_MensagensPlataforma]]. | Zero pieguice paternalista, zero frieza clínica, zero cobrança de produtividade ou comparação competitiva. |

---

## 3. Separação dos 3 tipos de página e pendência de LPs de tráfego pago

- **Site Institucional (`/`, `/pessoas`, `/empresas`, `/sobre`, `/blog`):** apresenta a visão completa, sóbria e autoritativa do negócio, da tese e do ecossistema.
- **Página de Vendas Interna (`/dashboard/vendas`):** receberá discussão estratégica própria na Onda 2 para definir quais blocos, provas e comparações entram após o Mapeamento Inicial.
- **Pendência registrada — Geração de Landing Pages de Campanhas de Tráfego Pago (`/lp/[campanha]`):** páginas enxutas e focadas em 1 dor, 1 nicho e 1 ação para Search, Meta, TikTok, YouTube e LinkedIn, respeitando integralmente as travas de pixels e remarketing em saúde de [[01.12_Regulatorio]] e [[02.04_DiretrizDeComunicacao]] (linha 190). A pendência será formalizada em [[03.1.06_MapaDoSite]] e [[03.1.11_CatalogoDeFuncionalidades]] na Etapa 4A.

---

## 4. Auditoria real Brand Book vs. código atual (Gate 4A)

Auditoria direta comparando `02_Tatico/02.03_DesignSystem.md`, `02_Tatico/02.09_Brand/ativos/design-tokens.css`, `saude-mental/src/app/globals.css`, `saude-mental/design-artifacts/D-Design-System/00-design-system.md`, `saude-mental/src/app/layout.tsx`, `saude-mental/src/components/Navbar.tsx`, `saude-mental/src/app/(public)/page.tsx`, `saude-mental/src/app/(auth)/dashboard/page.tsx` e `npm run audit:ui`.

| ID | Eixo | Estado atual no código (`saude-mental`) | Padrão oficial no Brand Book / Vault |
| :--- | :--- | :--- | :--- |
| **DS-01** | Cores do Brand Core e estados | `globals.css` e `00-design-system.md` expõem `--color-brand-green: #14572A`, `--color-brand-violet: #8A7A9B`, `--color-success: #2D8A4E`, `--color-positive: #00674F` e `--color-warning: #C9A227`. | `design-tokens.css` reserva `#14572A` apenas para `--color-alert-success-text`, `#8A7A9B` exclusivamente para o grupo emocional `Perda` e adota 4 escalas tom sobre tom (`*-bg`, `*-border`, `*-text`). |
| **DS-02** | Tipografia | `layout.tsx`, `globals.css` e `00-design-system.md` ainda carregam `Capriola` e `Montserrat`. | Apenas `Cormorant Garamond` (títulos e wordmark) e `Public Sans` (corpo, interface e números com `tabular-nums lining-nums`). |
| **DS-03** | Logotipo e Navbar | `Navbar.tsx` renderiza `"Homeostatica"` maiúscula em `Capriola` e usa `bg-white/40 backdrop-blur-xl` ao rolar. | 12 SVGs oficiais da Flor de Lótus + wordmark `homeostatica` minúscula em `Cormorant Garamond 600` (`02.09_Brand/ativos/logos/`), hoje ausentes em `saude-mental/public/`. |
| **DS-04** | Metadata global | `layout.tsx` (linha 48) exibe `title: "Alento — Saúde Emocional"`. | Título e descrição oficiais da `homeostatica` / `Algoritmo Emocional®`. |
| **DS-05** | Raios de card | `globals.css` (linhas 142 e 143) sobrescreve `:root` no público para `--radius-card: 2.25rem` e `--radius-card-sm: 1.5rem`. | Padrão unificado `--radius-card: 1.5rem` e `--radius-card-sm: 1rem`. |
| **DS-06** | Violações cromáticas e simbólicas no Dashboard | `dashboard/page.tsx` usa `#A3E635` verde neon (L584), `#b08b26` (L297), `#1a2b75` (L518), `bg-gray-100/50` (L117), `bg-brand-violet` fora de `Perda` (L533 e L657) e cruz médica em SVG inline (L485). | Uso exclusivo da paleta oficial, respeito à regra sem branco puro na área logada e remoção de simbologia médica. |
| **DS-07** | Bugs de UX e copy no Dashboard | `"Bem vindo, Bruno"` sem hífen (L291); ícones trocados (`Users` em Farmácia Emocional L586 e `Clock` em Comunidade L620); botões `"Ir para a Farmácia Emocional"` (L677) e `"Ver emoções"` (L124) sem `href` ou `onClick`. | Português revisado (`"Bem-vindo"`), ícones coerentes por módulo e navegação funcional em todos os botões. |
| **DS-08** | Violações regulatórias na Home | `(public)/page.tsx` (L182) exibe `"Teoria polivagal"` com `polyvagal.png` e L744 exibe `"Conformidade com NR-1"`. | Remoção de referência à teoria polivagal (vetada em [[01.12_Regulatorio]] e [[02.04_DiretrizDeComunicacao]] L136) e ajuste para `"Apoio complementar à NR-1"`. |
| **DS-09** | Preços desatualizados na Home | `(public)/page.tsx` (L698 e L716) exibe `R$ 79` e `R$ 790`. | Tabela oficial de [[01.06_Portfolio]]: Workshop Estresse Clínico `R$ 89,00` e Core B2H `R$ 890,00` (com 14 Dossiês Científicos). |
| **DS-10** | Higiene visual e textual na Home | `(public)/page.tsx` contém typo `"tension"` (L414), dependência externa `grainy-gradients.vercel.app/noise.svg` (L266), hexes hardcoded (`#9e8338ff`, `#596fdfff` em L297 a L311) e mistura de Lucide com PNGs em `mix-blend-multiply`. | Texto revisado em PT-BR, zero dependência externa de textura, cores 100% via tokens CSS e linguagem iconográfica unificada em SVG. |
| **DS-11** | Dívida de acessibilidade (`npm run audit:ui`) | 58 arquivos escaneados, 33 com achados: `119 low-contrast`, `19 font-mono`, `9 raw-date-locale`, `9 typo-override`, `4 raw-heading`, `3 min-h-screen/100vh`, `1 narrow-subtitle`, `1 window.confirm/alert`. | Redução sistemática durante a Onda 0 e as Ondas 1 a 4, com checagem automática a custo zero de tokens. |
| **DS-12** | Contexto para a skill `impeccable` | `PRODUCT.md` e `DESIGN.md` ausentes em `saude-mental/.agents/context/`. | Arquivos pré-populados a partir do Vault na Etapa 4A antes do Duelo A/B. |

---

## 5. Spec preliminar de ícones únicos em SVG

O inventário completo (~75+ ícones, emblemas, PDFs de resultados, práticas bônus, 5 badges de nível e 16 etapas de conquista), organizado em **3 ondas de execução** (Onda Piloto com ~15 ativos, Onda Ícones 1 com 22 ativos e Onda Ícones 2 com ~47 ativos) e conciliado com os hexes oficiais do Brand Book, está centralizado em `_planos/BACKLOG-IconesAutorais_Homeostatica.md`.

Linguagem vetorial única derivada das curvas orgânicas e simetria da Flor de Lótus (`stroke-width: 1.5`, `stroke-linecap: round`, `stroke-linejoin: round`, `currentColor`, grid `24×24` para UI e `48×48` para emblemas, sem PNGs em `mix-blend-multiply` e sem branco ou preto puro):

- **5 emblemas dos Grupos Emocionais:** `Ameaça`, `Autoimagem`, `Perda`, `Conflito` e `Estresse`.
- **14 selos sutis das 14 Emoções:** assinatura visual leve para cards, tags e trilha personalizada.
- **8 ícones de Módulos da Plataforma:** `Mapeamento`, `Videoaulas`, `Farmácia Emocional`, `Diário`, `Comunidade`, `Jornada`, `Dossiês` e `Relatórios`.
- **4 ícones de Bases de Conhecimento na Home:** substituindo o conjunto atual e removendo `polyvagal.png`.

---

## 6. Plano de execução por etapas

### Etapa 4A — Fundação, Voz e Laboratório de Copy (no Hub)

- [x] 4A.1 Obter aprovação explícita do fundador para as 4 decisões do Gate 4A (`Q4A.1=Sim`, `Q4A.2=A`, `Q4A.3=Sim`, `Q4A.4=Traço fino orgânico / Sem Swipe File`).
- [x] 4A.2 Registrar a pendência de **Landing Pages de Campanhas de Tráfego Pago** (`/lp/[campanha]`) em [[03.1.06_MapaDoSite]] e [[03.1.11_CatalogoDeFuncionalidades]], e formalizar o **Espectro de Voz em 3 Registros** em [[02.04_DiretrizDeComunicacao]] (mediante aprovação).
- [x] 4A.3 Conduzir o **Laboratório Interativo de Copy** dos 2 pilotos aqui no Hub: copy travada `verbatim` em `_planos/COPYLAB-Tema4_Pilotos_Home_Dashboard.md` (`46% sintomas depressivos`, Manifesto focado no `Algoritmo Emocional®`, 7 pilares incluindo Gamificação/Jornada, Bloco 8B comparativo B2H de [[01.04_Concorrencia]], 5 etapas MAPRI, Bônus 14 Dossiês B2H, Dashboard delicada).
- [x] 4A.4 Gerar o **Pacote de Contexto Único** em `saude-mental/.agents/context/` (`PRODUCT.md` e `DESIGN.md`), fechar o Par Cromático Tom-sobre-Tom em `_planos/BACKLOG-IconesAutorais_Homeostatica.md` e entregar os **2 briefs prontos para copiar e colar** (`_planos/BRIEF-Chat1_DesignWebEProduto_PilotoAB.md` e `_planos/BRIEF-Chat2_Impeccable_PilotoAB.md`), exigindo Preview HTML Isolado sem tocar em `src/`.

### Etapa 4B — Duelo A/B paralelo (Home `/` e Dashboard `/dashboard`)

- [ ] 4B.1 Fundador executa Chat A (`design-web-e-produto`) e Chat B (`impeccable`) em paralelo com o mesmo brief travado e a mesma copy `verbatim`.
- [ ] 4B.2 Comparação visual lado a lado no navegador pelo fundador e escolha do padrão vencedor (ou síntese híbrida combinando o melhor das duas abordagens).
- [ ] 4B.3 Consolidação do padrão vencedor em `saude-mental/design-artifacts/D-Design-System/00-design-system.md` e ampliação de `saude-mental/scripts/audit_ui.py` com regras automáticas de tokens proibidos e compliance (validação de baixo custo).

### Etapa 4C — Produção tela a tela por ondas e QA central no Hub

- [ ] 4C.0 **Onda 0 (Fundação compartilhada, sequencial):** `globals.css`, `layout.tsx`, `Navbar` (logo SVG oficial `homeostatica` + seletor de idioma previsto na `ADR-003`), `Footer` (aviso educativo e canais de crise), `AppShell`, `Sidebar`, biblioteca de Ícones Únicos SVG e componentes base.
- [ ] 4C.1 **Onda 1 (Público Institucional e Autoridade):** `/`, `/pessoas`, `/empresas`, `/sobre` (com saneamento completo do Tema 3) e Blog (`/blog`, `/blog/categoria/[slug]`, `/blog/[slug]`).
- [ ] 4C.2 **Onda 2 (Entrada e Página de Vendas):** `/mapeamento_inicial`, resultados, `/login` e discussão profunda + execução de `/dashboard/vendas` (preços oficiais, oferta mista, aviso `BRL`/áudio PT e remoção de `"teoria polivagal"` do depoimento).
- [ ] 4C.3 **Onda 3 (Core Logado):** `/dashboard` (integrado às 420 mensagens de [[03.1.08_MensagensPlataforma]]), `mapa_emocional/*`, `video-aulas`, `farmacia`, `diario`, `comunidade` e `jornada`.
- [ ] 4C.4 **Onda 4 (Relatórios, Utilidades e CMS):** `relatorios`, `ajuda`, `configuracoes` e `cms/*` (incluindo `/dashboard/cms/blog`).
- [ ] 4C.5 **Gate Final do Tema 4:** executar `npm run audit:ui`, `scripts/audit_sync.py` e `npm run build` em `saude-mental`; executar `auditoria/auditar_conteudo.py` no Vault; atualizar ambos os `PROJECT_STATE.md` (`<= 6 KB`); e arquivar este plano após autorização.

---

## 7. Decisões pendentes para destravar a Etapa 4A (Gate 4A)

- **Q4A.1 — Brand Book como verdade única:** Adotar 100% o Brand Book oficial (`DS-01` a `DS-06`), removendo `Capriola`, `Montserrat`, `#14572A` fora de alertas, `#8A7A9B` fora de `Perda`, `#A3E635` neon, `"Alento"` e migrando a `Navbar` para o SVG oficial `homeostatica` em minúsculas?
- **Q4A.2 — Preços na Home Institucional (`/`):** (A) manter visão resumida de planos na Home já corrigida para `R$ 89` / `R$ 890` / B2B com CTA para o `Mapeamento Inicial`, OU (B) remover a tabela de preços da Home para deixá-la 100% institucional e autoritativa (conduzindo ao `Mapeamento Inicial` gratuito e concentrando a oferta comercial em `/dashboard/vendas` e nas futuras LPs de tráfego pago)?
- **Q4A.3 — Voz em 3 registros e pendência de LPs:** Aprova formalizar o Espectro de Voz (Verdade Sóbria fora / Clareza Decisória em vendas / Guia Delicado dentro) em [[02.04_DiretrizDeComunicacao]] e registrar a pendência de **Landing Pages de Campanhas de Tráfego Pago** em [[03.1.06_MapaDoSite]] e [[03.1.11_CatalogoDeFuncionalidades]]?
- **Q4A.4 — Estilo dos Ícones Únicos SVG e Swipe File:** Aprova a direção de traço fino orgânico alinhado à Flor de Lótus (`stroke-width: 1.5`, `currentColor`, grid `24×24` / `48×48`)? Você possui algum **Swipe File** (prints de referência visual) para incluirmos nos briefs do Duelo A/B?

---

## 8. Arquivos afetados na Etapa 4A e critério de conclusão

- **Lidos (somente leitura na concepção):** `02.03_DesignSystem.md`, `02.09_Brand/ativos/design-tokens.css`, `02.04_DiretrizDeComunicacao.md`, `01.06_Portfolio.md`, `03.1.06_MapaDoSite.md`, `saude-mental/src/app/globals.css`, `00-design-system.md`, `layout.tsx`, `Navbar.tsx`, `(public)/page.tsx`, `(auth)/dashboard/page.tsx`.
- **Editados/criados somente após aprovação do Gate 4A:** `02.04_DiretrizDeComunicacao.md`, `03.1.06_MapaDoSite.md`, `03.1.11_CatalogoDeFuncionalidades.md`, `saude-mental/.agents/context/PRODUCT.md`, `saude-mental/.agents/context/DESIGN.md`, briefs do Duelo A/B e ambos os `PROJECT_STATE.md`.
- **Critério de conclusão do Tema 4:** Home (`/`) e Dashboard (`/dashboard`) aprovadas após o Duelo A/B, Ondas 0 a 4 implementadas e validadas com `npm run build` limpo, `audit_ui.py` sem violações bloqueantes de Brand Book/compliance, `audit_sync.py` `OK` e `auditar_conteudo.py` com zero apontamentos.

## Histórico de alterações

- 20/12/2026: Etapa 4A 100% concluída (`COPYLAB` travado `verbatim`, regra de Par Cromático Tom-sobre-Tom no backlog de ícones, criação de `saude-mental/.agents/context/PRODUCT.md` e `DESIGN.md`, e entrega dos 2 briefs de alto raciocínio com Cláusula de Ruptura Estrutural para o Duelo A/B em `4B`).
- 20/12/2026: Atualização da estratégia do Piloto A/B (`4B` com agentes de alto raciocínio em 2 cenários estéticos e visão sistêmica de ~26 rotas; `4C` em agentes isolados econômicos) e vínculo ao backlog completo de ícones autorais (`_planos/BACKLOG-IconesAutorais_Homeostatica.md`).
- 20/12/2026: Gate 4A aprovado pelo fundador (Q4A.1=Sim, Q4A.2=A, Q4A.3=Sim, Q4A.4=Sem Swipe File), tarefa 4A.2 concluída no Vault e abertura do Laboratório de Copy (COPYLAB-Tema4_Pilotos_Home_Dashboard.md).
- 20/12/2026: Criação do plano mestre do Tema 4 após conclusão e arquivamento do Tema 3, consolidando a auditoria real Brand Book vs. código (`DS-01` a `DS-12`), o espectro de voz em 3 registros, a pendência de LPs de tráfego pago e o protocolo do Duelo A/B (`design-web-e-produto` vs. `impeccable`).
