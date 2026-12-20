# PROJECT_STATE.md

> Fonte única de continuidade técnica enxuta entre sessões (<6 KB). Atualizado em 20/12/2026.

## 1. Stack técnica ativa
- **Cofre Obsidian (Markdown)** em 5 camadas achatadas: `00_Nucleo/`, `01_Estrategia/`, `02_Tatico/`, `03_Operacional/` e `99_Arquivo/`.
- **Governança de agentes:** fonte única em `AGENTS.md` (acionada pelo gatilho `always_on` em `.agent/rules/00-governanca-vault.md`).
- **Auditoria determinística local (Python 3 stdlib, zero tokens):** `auditoria/audit.py`, `auditoria/auditar_conteudo.py`, `auditoria/auditar_traducao.py`.
- **Motor editorial local:** `02_Tatico/02.09_Brand/ativos/editorial/` (Node, Paged.js, Chrome, Marp, Pandoc/pptxgenjs) para PDF A5/A4, decks 16:9 e PPTX editáveis.

## 2. Localização dos arquivos principais
- **Entrada e normas:** `00_Nucleo/00.00_mapa.md`, `00.01_Agentes.md`, `00.02_IndiceDePerguntas.md`, `00.03_Convencoes.md`, `00.04_Glossario.md`, `00.05_Decisoes.md`, `00.06_LivroRazao.md`.
- **Layout / Ativos visuais (marca):** `02_Tatico/02.09_Brand/ativos/` (`design-tokens.css`, `logos/` com 12 SVGs atuais, `fontes/`, `editorial/`).
- **Diretrizes táticas:** `02_Tatico/02.01_Analytics.md`, `02.02_Governanca.md`, `02.03_DesignSystem.md`, `02.04_DiretrizDeComunicacao.md`, `02.05_Organograma.md`.
- **Brand e ativos visuais:** `02_Tatico/02.09_Brand/` ([brand-book.md](file:///Users/brunoblanco/Obsidian%20Vault/Grupo%20Marab/02_Homeostatica/02_Tatico/02.09_Brand/brand-book.md), [brand-book.html](file:///Users/brunoblanco/Obsidian%20Vault/Grupo%20Marab/02_Homeostatica/02_Tatico/02.09_Brand/brand-book.html), `ativos/design-tokens.css` e `ativos/logos/`).
- **Projetos, playbooks e PDCA:** `02_Tatico/02.06_Projetos/` (`02.6.*`), `02.07_Playbooks/` (`02.7.*`), `02.08_PDCA/` (`02.8.*`).
- **Execução operacional:** `03_Operacional/03.00_mapa.md`, `03.01_HotStateSnapshots.md` e áreas `03.1` a `03.8` (`03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/`, `03.2.04_RoteirosDeVideo/`, `03.2.07_LivrosEEbooks/`, `03.2.08_Dossies/`).
- **Planos ativos:** `_planos/PLAN-20261220-1451_Tema4_DesignSystem_Voz_PilotoAB.md` (`pronto_para_duelo_ab_4b`), `_planos/COPYLAB-Tema4_Pilotos_Home_Dashboard.md` (`travado_verbatim`), `_planos/BACKLOG-IconesAutorais_Homeostatica.md` (`backlog_estruturado`, Par Cromático Tom-sobre-Tom), `_planos/BRIEF-Chat1_DesignWebEProduto_PilotoAB.md` e `_planos/BRIEF-Chat2_Impeccable_PilotoAB.md`. Planos de Etapa 0 e Temas 1–3 arquivados em `99_Arquivo/99.6_PlanosExecutados/`.

## 3. Design Tokens vigentes (cores/fontes)
- **Fonte oficial:** `02_Tatico/02.03_DesignSystem.md` e `02_Tatico/02.09_Brand/ativos/design-tokens.css`.
- **Cores da marca:** `#121C4F` (`--color-brand-blue`), `#2C3B8E` (`--color-brand-blue-secondary`), `#24327A` (`--color-brand-blue-tertiary`), `#392E22` (`--color-brand-brown`, corpo de texto), `#EDC967` (`--color-golden-light`, CTA ouro com texto `#121C4F`).
- **Superfícies:** `#FAF7F2` (`--color-extra-soft-beige`, área logada), `#F6F1E7` (`--color-cream-light`, área pública), `#E9DFC8` (`--color-warm-sand`), `#DCCFB6` (`--color-soft-beige`), `#FFFFFF` (exclusivo impressão PDF).
- **Grupos emocionais:** Ameaça `#6F8FA6`, Autoimagem `#D49A73`, Perda `#8A7A9B`, Conflito `#A24444`, Estresse `#7F9F88`.
- **Tipografia:** `Cormorant Garamond` (títulos e wordmark `homeostatica` em minúsculas, peso 600+), `Public Sans` (corpo/UI e números com `tabular-nums lining-nums`; `Capriola` e `Montserrat` removidas).

## 4. Última entrega e próximo passo exato
- **Entregue (20/12/2026 — Etapa 4A 100% concluída):** `COPYLAB` travado `verbatim` (`46% sintomas depressivos`, Manifesto focado no `Algoritmo Emocional®`, Bloco 6 com Gamificação/Jornada, Bloco 8B comparativo B2H, 5 etapas MAPRI, Bônus 14 Dossiês). Regra de Par Cromático Tom-sobre-Tom formalizada no backlog de ícones (`#036FBC`/`#D25400`/`#490096`/`#A20000`/`#009B2C` nos ícones). Criados `saude-mental/.agents/context/PRODUCT.md` e `DESIGN.md` + 2 briefs de alto raciocínio (`BRIEF-Chat1` `design-web-e-produto` e `BRIEF-Chat2` `impeccable`) com Cláusula de Ruptura Estrutural.
- **Próximo passo exato:** Fundador executa **Etapa 4B (Duelo A/B)** em 2 chats novos de alto raciocínio (Cenário 1 Polish → Cenário 2 Reimaginado em previews HTML isolados) e retorna com feedback consolidado para travar o padrão vencedor e escalar as Ondas 0–4 (`4C`). Na sequência: **Tema 5** (BMAD BMM `planning-artifacts`).
