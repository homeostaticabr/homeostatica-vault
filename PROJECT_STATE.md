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
- **Planos ativos:** `_planos/PLAN-20261220-1415_Tema3_Blog_CMS_SEO_Sobre.md` (`aguardando_aprovacao` no Gate 3A). Planos `PLAN-20261220-1240_RoteiroMacro_Etapa0_Tema1.md` e `PLAN-20261220-1405_Tema2_I18n_Dominios_Checkout.md` arquivados em `99_Arquivo/99.6_PlanosExecutados/`.

## 3. Design Tokens vigentes (cores/fontes)
- **Fonte oficial:** `02_Tatico/02.03_DesignSystem.md` e `02_Tatico/02.09_Brand/ativos/design-tokens.css`.
- **Cores da marca:** `#121C4F` (`--color-brand-blue`), `#2C3B8E` (`--color-brand-blue-secondary`), `#24327A` (`--color-brand-blue-tertiary`), `#392E22` (`--color-brand-brown`, corpo de texto), `#EDC967` (`--color-golden-light`, CTA ouro com texto `#121C4F`).
- **Superfícies:** `#FAF7F2` (`--color-extra-soft-beige`, área logada), `#F6F1E7` (`--color-cream-light`, área pública), `#E9DFC8` (`--color-warm-sand`), `#DCCFB6` (`--color-soft-beige`), `#FFFFFF` (exclusivo impressão PDF).
- **Grupos emocionais:** Ameaça `#6F8FA6`, Autoimagem `#D49A73`, Perda `#8A7A9B`, Conflito `#A24444`, Estresse `#7F9F88`.
- **Tipografia:** `Cormorant Garamond` (títulos e wordmark `homeostatica` em minúsculas, peso 600+), `Public Sans` (corpo/UI), `Montserrat` (números com `tabular-nums`).

## 4. Última entrega e próximo passo exato
- **Entregue (20/12/2026 — Etapa 0, Tema 1 e Tema 2 concluídos):** Etapa 0/Tema 1 arquivados em `99_Arquivo/99.6_PlanosExecutados/`. No **Tema 2** (Gate 2A aprovado: `Q2.1`–`Q2.4` Opção A + aviso áudio/vídeo em PT sem travar venda): registrada `ADR-003` em `00.05_Decisoes.md`; criada `03.1.12_ArquiteturaI18nEDominios.md` (`homeostatica.com.br` + `homeostatica.com`, `pt-BR`/`en-US`/`es-419`, `next-intl`, `hreflang` e guia GoDaddy → Cloudflare DNS Free → Vercel); atualizados `01.12_Regulatorio.md`, `03.7.02_ProtocoloDeCrise.md` (tabela de crise por país/idioma), `03.1.05_TechStack.md`, `03.1.06_MapaDoSite.md`, `03.1.09_ArquiteturaBancoECompliance.md`, `03.1.11_CatalogoDeFuncionalidades.md`, `03.1.00_mapa.md` e `00.02_IndiceDePerguntas.md`. Código de `saude-mental` mantido congelado (`PROJECT_STATE.md` sincronizado).
- **Próximo passo exato:** Aguardar respostas do fundador no **Gate 3A** (`Q3.1`–`Q3.4`) de `_planos/PLAN-20261220-1415_Tema3_Blog_CMS_SEO_Sobre.md` para executar o **Tema 3** (Blog/CMS em 4 blocos, taxonomia multilíngue, SEO/AEO/GEO + `/llms.txt` e melhorias na página Sobre). Na sequência: **Tema 4** (Brand Book × `globals.css` + repaginação visual) e **Tema 5** (BMAD BMM `planning-artifacts`).
