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
- **Planos ativos:** `_planos/PLAN-20261220-1451_Tema4_DesignSystem_Voz_PilotoAB.md` (`em_execucao_etapa4a_copy_lab`), `_planos/COPYLAB-Tema4_Pilotos_Home_Dashboard.md` (`rodada2_validacao_final`) e `_planos/BACKLOG-IconesAutorais_Homeostatica.md` (`backlog_estruturado`, 3 ondas / ~75+ ativos). Planos `PLAN-20261220-1240_RoteiroMacro_Etapa0_Tema1.md`, `PLAN-20261220-1405_Tema2_I18n_Dominios_Checkout.md` e `PLAN-20261220-1415_Tema3_Blog_CMS_SEO_Sobre.md` arquivados em `99_Arquivo/99.6_PlanosExecutados/`.

## 3. Design Tokens vigentes (cores/fontes)
- **Fonte oficial:** `02_Tatico/02.03_DesignSystem.md` e `02_Tatico/02.09_Brand/ativos/design-tokens.css`.
- **Cores da marca:** `#121C4F` (`--color-brand-blue`), `#2C3B8E` (`--color-brand-blue-secondary`), `#24327A` (`--color-brand-blue-tertiary`), `#392E22` (`--color-brand-brown`, corpo de texto), `#EDC967` (`--color-golden-light`, CTA ouro com texto `#121C4F`).
- **Superfícies:** `#FAF7F2` (`--color-extra-soft-beige`, área logada), `#F6F1E7` (`--color-cream-light`, área pública), `#E9DFC8` (`--color-warm-sand`), `#DCCFB6` (`--color-soft-beige`), `#FFFFFF` (exclusivo impressão PDF).
- **Grupos emocionais:** Ameaça `#6F8FA6`, Autoimagem `#D49A73`, Perda `#8A7A9B`, Conflito `#A24444`, Estresse `#7F9F88`.
- **Tipografia:** `Cormorant Garamond` (títulos e wordmark `homeostatica` em minúsculas, peso 600+), `Public Sans` (corpo/UI e números com `tabular-nums lining-nums`; `Capriola` e `Montserrat` removidas).

## 4. Última entrega e próximo passo exato
- **Entregue (20/12/2026 — Tema 4 `4A.2`/`4A.3` Rodada 2):** Copy Lab atualizado (Hero travado, `Regulação Emocional`/`Psicologia evolucionista`, 5 etapas MAPRI, destaque dos 14 Dossiês Bônus B2H e ref. `supershrimp.io` na Carta do Futuro). Criado `BACKLOG-IconesAutorais_Homeostatica.md` (3 ondas). Registrada pendência de Comunidade Internacional com tradução em `03.1.12`/`03.1.11`. Piloto `4B` atualizado para alto raciocínio em 2 cenários estéticos (`Polish` × `Reimaginado`). Incluído artigo Marketing Engineer (`99.6.05`).
- **Próximo passo exato:** Confirmar Copy Lab Rodada 2 (`C1`) e formato do Duelo A/B (`C2`: 2 chats vs. 4 chats) para gerar `PRODUCT.md`/`DESIGN.md` e os briefs finais (`4A.4`). Na sequência: **Tema 5** (BMAD BMM `planning-artifacts`).
