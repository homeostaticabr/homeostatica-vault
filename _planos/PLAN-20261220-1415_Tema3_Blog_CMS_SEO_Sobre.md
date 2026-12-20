---
tipo: plano
bloco: Núcleo
responsavel: Founder (Bruno) e Escritor do Cofre
status: concluido_tema3
resumo: Plano detalhado do Tema 3 — arquitetura do Blog em 4 blocos e CMS simples, taxonomia multilíngue de 6 categorias, requisitos SEO/AEO/GEO e leitura por agentes de IA, além das melhorias na página Sobre.
revisado: 20/12/2026
tags:
  - plano
  - blog
  - cms
  - seo
  - aeo
  - geo
  - sobre
  - tema-3
---

# Plano de Execução — Tema 3: Blog, CMS, SEO/AEO/GEO e Página Sobre

## 1. Objetivo e Escopo Fechado

Este plano estrutura a execução do **Tema 3** do roteiro macro da Homeostatica (`02_Homeostatica` + contrato técnico para `/Users/brunoblanco/saude-mental`):

1. **Blog em 4 blocos obrigatórios (`DIV-03`):** definir a arquitetura ponta a ponta da página principal (`/blog`), das páginas de categorias (`/blog/categoria/[slug]`), da página de artigos (`/blog/[slug]`) e do CMS administrativo (`/dashboard/cms/blog`), eliminando qualquer fluxo manual de copiar e colar HTML.
2. **Taxonomia editorial multilíngue (`pt-BR`, `en-US`, `es-419`, extensível):** organizar categorias pilar voltadas à autoridade temática (*Topical Authority*), integradas à `ADR-003` ([[00.05_Decisoes]]) e [[03.1.12_ArquiteturaI18nEDominios]].
3. **SEO, AEO, GEO e leitura por agentes de IA:** especificar requisitos técnicos e editoriais para busca tradicional, motores de resposta e agentes (`/llms.txt`, `/llms-full.txt`, versão Markdown limpa por artigo, JSON-LD, RSS multilíngue e política de `robots.txt`).
4. **Melhorias na página Sobre (`/sobre`):** consolidar as correções estruturais, de copy, compliance, SEO e E-E-A-T/YMYL identificadas na auditoria real da página.

### Restrições preservadas

- Nenhuma alteração em documentos de negócio do Vault, artefatos BMAD ou código em `/Users/brunoblanco/saude-mental` ocorre antes da aprovação do **Gate 3A**.
- As decisões vigentes de gateways (`03.1.05_TechStack`), expansão comercial (`02.01_Analytics`) e `ADR-003` (`00.05_Decisoes`) permanecem inalteradas.

## 2. Diagnóstico do Estado Atual (Achados Reais de Auditoria)

### Blog e CMS (`saude-mental`)

- As 3 rotas públicas (`/blog`, `/blog/categoria/[slug]` e `/blog/[slug]`) ainda não existem no App Router.
- `src/lib/blogService.ts` persiste dados em `localStorage` com HTML bruto inline e mantém como artigo padrão `"A Teoria Polivagal na Regulação Emocional Prática"` — tema restrito pela diretriz científica de [[01.12_Regulatorio]] e [[02.04_DiretrizDeComunicacao]] (evitar afirmações categóricas contestadas da teoria polivagal).

### Página Sobre (`saude-mental/src/app/(public)/sobre/page.tsx`)

- **SEO e metadados:** o Hero renderiza `as="h2"` (ausência de `<h1>` na página) e o arquivo `"use client"` não exporta `metadata` (`title`, `description`, `OpenGraph`, `hreflang`, JSON-LD `AboutPage`/`Organization`/`Person`).
- **Ortografia e duplicidade:** `"Porque fazemos?"` (forma correta: `"Por que fazemos?"`), `"autoregulação"` (forma correta: `"autorregulação"`) e frase literalmente duplicada entre `"Acolhimento sem Julgamento"` e `"Acessibilidade Emocional"`.
- **Compliance e léxico ([[01.12_Regulatorio]] e [[02.04_DiretrizDeComunicacao]]):**
  - Substituir `"causas profundas das doenças"` e `"Atuar preventivamente na raiz das desregulações que alimentam as DCNTs"` por enquadramento associativo educativo.
  - Substituir `"em formato self-service"` por `"acesso autônomo à plataforma digital, no seu tempo"`.
  - Substituir `"Metodologia Validada"` por `"Metodologia aplicada e refinada na prática com mais de 1.000 pessoas, apoiada em curadoria científica"`.
  - Substituir `"Comunidade e Suporte Coletivo"` por `"Comunidade"`.
- **Lacunas de E-E-A-T/YMYL e conversão:** ausência de bloco do fundador (`Bruno Blanco`, trajetória verificável em [[01.01_Identidade]], sem título clínico), ausência de política editorial/curadoria científica e compromisso explícito de privacidade (`LGPD`, `AES-256-GCM`, zero dados enviados a IA externa) e ausência de CTA final para o Mapeamento Inicial gratuito (atualmente termina apenas na Newsletter).

## 3. Arquitetura Proposta

### 3.1 Comparativo de Arquitetura do CMS (para decisão na Q3.1)

| Opção | Arquitetura | Pontos fortes | Limitações |
| :--- | :--- | :--- | :--- |
| **Opção A (Recomendada)** | **CMS Nativo em `/dashboard/cms/blog`** sobre **Supabase PostgreSQL + Markdown + importação `.md` com 1 clique** | Zero custo extra de SaaS; reaproveita Supabase, Auth/RBAC e Cloudflare R2 da [[03.1.05_TechStack]]; botão **"Importar arquivo `.md`"** lê frontmatter gerado por IA/NotebookLM e preenche todos os campos; preview e publicação instantânea via `revalidateTag`/`revalidatePath` sem depender de GitHub; suporta `locale`, `translation_group_id`, agendamento e fluxo obrigatório `rascunho → em_revisao_humana → publicado → arquivado`. | Exige modelagem de 2 tabelas simples no Supabase (`blog_categories` e `blog_posts`) na fase de produção. |
| **Opção B** | Markdown no Git + CMS Git-based (`Keystatic` / `Pages CMS`) | Gratuito e direto para quem trabalha com Git. | Cada edição exige rebuild/deploy na Vercel; dificulta vínculo relacional com emoções e agendamento; gera atrito de GitHub/branches para equipe não técnica. |
| **Opção C** | Headless CMS externo (`Sanity` / `Strapi` / `Ghost`) | Painéis prontos de mercado. | Custo recorrente adicional, login separado fora de `/dashboard/cms` e duplicação de governança RBAC. |

### 3.2 Especificação dos 4 Blocos Obrigatórios do Blog (`DIV-03`)

1. **`/blog` (Página Principal):** renderização SSR/ISR, destaque editorial, busca textual, filtros por categoria pilar e por emoção/público, paginação limpa e CTA contextual para o Mapeamento Inicial.
2. **`/blog/categoria/[slug]` (Páginas de Categorias):** hub de autoridade temática (*Pillar Page*) com introdução editorial otimizada por idioma, listagem dos artigos do cluster, links internos entre categorias e JSON-LD `CollectionPage` + `BreadcrumbList`.
3. **`/blog/[slug]` (Página de Artigos):** renderização segura de Markdown (sem HTML manual), bloco **Resumo Direto (AEO/GEO)** nas primeiras 80–120 palavras, hierarquia `<h1>`/`<h2>` clara, selo de autoria e revisão humana + data de atualização (E-E-A-T/YMYL), seção de **Referências Científicas** (PubMed/DOI), bloco de **Perguntas Frequentes** (`FAQPage` JSON-LD), aviso educativo visível (`STJ REsp 1.802.787/SP`), artigos relacionados do cluster e CTA contextual para o Mapeamento Inicial.
4. **`/dashboard/cms/blog` (CMS Administrativo):** CRUD completo restrito a `Admin`, importação de `.md` com frontmatter em 1 clique, checklist visual pré-publicação (Anti-AI Tells + Matriz 3/4/5 + aviso educativo + referências), vínculo multilíngue (`translation_group_id`) para `hreflang` automático e upload de capa otimizada no Cloudflare R2.

### 3.3 Taxonomia Editorial Multilíngue (6 Categorias Pilar Canônicas)

| # | Categoria | Slug `pt-BR` (`.com.br`) | Slug `en-US` (`.com/en`) | Slug `es-419` (`.com/es`) | Foco temático |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **1** | **Emoções e Fisiologia** | `emocoes-e-fisiologia` | `emotions-and-physiology` | `emociones-y-fisiologia` | 5 grupos, 14 emoções e sinais físicos ([[03.4.01.00_mapa]]) |
| **2** | **Práticas de Regulação Emocional** | `praticas-de-regulacao` | `emotional-regulation-practices` | `practicas-de-regulacion` | Práticas de 10 min, hábitos, sono, foco e autonomia |
| **3** | **Profissionais de Saúde** | `profissionais-de-saude` | `healthcare-professionals` | `profesionales-de-la-salud` | B2H, `Estresse Clínico`, Fadiga da Compaixão e rotina entre atendimentos |
| **4** | **Empresas, Liderança e NR-1** | `empresas-e-nr1` | `workplace-and-leadership` | `empresas-y-liderazgo` | B2B, riscos psicossociais, presenteísmo e conformidade complementar à NR-1 |
| **5** | **Ciência e Evidências** | `ciencia-e-evidencias` | `science-and-evidence` | `ciencia-y-evidencia` | Curadoria científica (HPA/SAM, HRV, carga alostática) com referências PubMed/DOI |
| **6** | **Jornada e Autoconhecimento** | `jornada-e-autoconhecimento` | `self-awareness-journey` | `camino-y-autoconocimiento` | Padrões comportamentais, vínculos, autoimagem e relatos educativos |

> Regra anti-canibalização: cada artigo recebe exatamente **1 categoria principal** e tags secundárias não indexadas (14 emoções e públicos).

### 3.4 Requisitos de SEO, AEO, GEO e Leitura por Agentes de IA

- **SEO técnico:** SSR/ISR em Next.js 16, `canonical` + `hreflang` recíprocos (`homeostatica.com.br` + `homeostatica.com/en` + `homeostatica.com/es` + `x-default`), `sitemap.xml` dinâmico multilíngue, OpenGraph dinâmico e imagens otimizadas (`next/image` AVIF/WebP).
- **AEO / GEO:** resumo direto citável (TL;DR), perguntas reais em `<h2>`, tabelas/listas claras, JSON-LD completo (`BlogPosting`/`Article`, `BreadcrumbList`, `CollectionPage`, `FAQPage`, `Organization`, `Person`, `AboutPage`), referências PubMed/DOI e revisão humana visível.
- **Leitura por agentes de IA:** `/llms.txt` e `/llms-full.txt` na raiz dos domínios (índice estruturado da marca, 14 emoções, limites educativos e mapa do Blog), entrega de versão Markdown limpa por artigo (`.md` ou `Accept: text/markdown`), feeds RSS/Atom multilíngues (`/blog/rss.xml`, `/en/blog/rss.xml`, `/es/blog/rss.xml`) e política explícita em `robots.txt`.

### 3.5 Arquitetura Revisada da Página Sobre (`/sobre`)

Envoltório Server Component em `src/app/(public)/sobre/page.tsx` para exportar `metadata`, `hreflang` e JSON-LD (`AboutPage` + `Organization` + `Person`), organizando o conteúdo em 6 blocos:

1. **Hero** com `<h1>` único e claro.
2. **Manifesto e tese corpo-emoção** em tom associativo educativo.
3. **Origem e trajetória verificável do fundador** (`Bruno Blanco`, sem título clínico).
4. **Como o `Algoritmo Emocional®` funciona e diferenciais metodológicos**, sem duplicidades e 100% aderentes à Matriz 3/4/5 e ao léxico de [[02.04_DiretrizDeComunicacao]].
5. **Política editorial, curadoria científica, privacidade (`LGPD`, `AES-256-GCM`, zero dados enviados a IA externa) e limite educativo.**
6. **Valores essenciais**, CTA para o Mapeamento Inicial gratuito e Newsletter.

## 4. Gate 3A — Decisões Obrigatórias do Fundador

Responda aos 4 pontos abaixo antes do início da execução do Tema 3:

| Código | Decisão necessária | Opção A (Recomendada) | Opção B / C |
| :--- | :--- | :--- | :--- |
| **Q3.1** | Motor do CMS do Blog | **CMS nativo** em `/dashboard/cms/blog` no **Supabase PostgreSQL** + editor Markdown + importação `.md` em 1 clique + fluxo `Rascunho → Revisão Humana → Publicado` + revalidação instantânea no Next.js 16. | **B:** Markdown no Git + CMS Git-based (`Keystatic`/`Pages CMS`). **C:** Headless CMS externo (`Sanity`/`Strapi`). |
| **Q3.2** | Taxonomia de 6 categorias pilar multilíngues | Aprovar as 6 categorias pilar da Seção 3.3 com slugs `pt-BR`/`en-US`/`es-419` e tags secundárias não indexadas pelas 14 emoções. | Ajustar, renomear ou fundir alguma categoria (indicar quais). |
| **Q3.3** | Política de bots de IA (`robots.txt`) e autoria pública (`/blog` e `/sobre`) | **Bots:** liberar bots de busca/citação (`Googlebot`, `OAI-SearchBot`, `PerplexityBot`, `Claude-SearchBot`) + `/llms.txt` + Markdown limpo, bloqueando scrapers puros de treinamento sem citação (`CCBot`, etc.). **Autoria:** assinar artigos institucionais como `Equipe Editorial Homeostatica` (revisão: `Bruno Blanco`) + bio verificável de `Bruno Blanco` (sem título clínico) no `/sobre` e Schema `Person`. | **Bots (B):** liberar todos os bots sem restrição. **Autoria (B):** manter assinatura 100% institucional sem bloco nominal do fundador no `/sobre`. |
| **Q3.4** | Escopo de execução do Tema 3 (Documentação vs. Saneamento pontual) | Executar 100% da arquitetura no Vault (`ADR-004`, `03.1.13`, atualizações em `03.1.05`/`03.1.06`/`03.1.11`, especificação de copy/E-E-A-T do `/sobre` e `PROJECT_STATE.md`), mantendo o código congelado até o Tema 4. | Além da Opção A, já aplicar saneamento pontual de compliance/typos/duplicidade/`<h1>` em `src/app/(public)/sobre/page.tsx` e substituir o artigo demo em `src/lib/blogService.ts` (sem alterar visual nem criar rotas novas do Blog ainda). |

## 5. Lista Exata de Arquivos a Ler e Editar (após Gate 3A)

### Vault (`02_Homeostatica`)

- `00_Nucleo/00.05_Decisoes.md` — registrar `ADR-004` (arquitetura do CMS do Blog, Markdown e fluxo de revisão humana).
- `03_Operacional/03.1_ProdutoTecnologia/03.1.13_ArquiteturaBlogCMSEGEO.md` *(novo arquivo técnico-editorial canônico)* — especificação dos 4 blocos do Blog, modelo de dados (`blog_categories`, `blog_posts`, `locale`, `translation_group_id`, status editorial), importação `.md`, 6 categorias multilíngues, SEO/AEO/GEO, JSON-LD, `/llms.txt`, versão Markdown para agentes, `robots.txt` e arquitetura revisada + copy compliant da página `/sobre`.
- `03_Operacional/03.1_ProdutoTecnologia/03.1.00_mapa.md` e `00_Nucleo/00.02_IndiceDePerguntas.md` — propagar `03.1.13_ArquiteturaBlogCMSEGEO.md`.
- `03_Operacional/03.1_ProdutoTecnologia/03.1.05_TechStack.md` — registrar a camada do CMS escolhido e renderização Markdown segura (preservando gateways, banco e analytics).
- `03_Operacional/03.1_ProdutoTecnologia/03.1.06_MapaDoSite.md` — detalhar os 4 blocos do Blog (`/blog`, `/blog/categoria/[slug]`, `/blog/[slug]`, `/dashboard/cms/blog`), `/llms.txt`, RSS multilíngue e o papel E-E-A-T da página `/sobre`.
- `03_Operacional/03.1_ProdutoTecnologia/03.1.11_CatalogoDeFuncionalidades.md` — vincular `FEAT-PUB-04..07` e `FEAT-ADM-02` à `ADR-004` e `03.1.13_ArquiteturaBlogCMSEGEO.md`.

### Repositório de Produto (`/Users/brunoblanco/saude-mental`)

- **Se Q3.4 = Opção A:** atualizar apenas `PROJECT_STATE.md` (código mantido congelado até o Tema 4).
- **Se Q3.4 = Opção B:** atualizar `PROJECT_STATE.md`, corrigir compliance/typos/duplicidade/`<h1>` em `src/app/(public)/sobre/page.tsx` e substituir o artigo demo em `src/lib/blogService.ts`, validando com `npm run build` e `scripts/audit_sync.py`.

## 6. Checklist de Tarefas Numeradas

- [x] 3.1 Validar respostas do fundador no **Gate 3A** (`Q3.1`–`Q3.4`).
  - **Q3.1:** **Opção A** (canal duplo confirmado: CMS nativo no **Supabase PostgreSQL** + Markdown + importação `.md` em 1 clique + entrega direta por agente de IA via API/CLI exclusivamente em `rascunho`/`em_revisao_humana`, sob revisão humana obrigatória).
  - **Q3.2:** **Opção A** (6 categorias pilar multilíngues `pt-BR`/`en-US`/`es-419` + tags secundárias não indexadas pelas 14 emoções).
  - **Q3.3:** **Opção A em ambas** (bots de busca/citação liberados + `/llms.txt` + Markdown limpo, scrapers puros de treino bloqueados; autoria `Equipe Editorial Homeostatica` / `Bruno Blanco` sem título clínico).
  - **Q3.4:** **Opção A** (100% documentação/arquitetura no Vault; código em `saude-mental` congelado até o Tema 4).
- [x] 3.2 Registrar `ADR-004` em `00_Nucleo/00.05_Decisoes.md` (motor do CMS e governança editorial).
- [x] 3.3 Criar `03_Operacional/03.1_ProdutoTecnologia/03.1.13_ArquiteturaBlogCMSEGEO.md`
- [x] 3.4 Propagar `03.1.13_ArquiteturaBlogCMSEGEO.md`
- [x] 3.5 Atualizar `03.1.05_TechStack.md`
- [x] 3.6 *(Condicional à Q3.4)* Atualizar `saude-mental/PROJECT_STATE.md` (Opção A — código mantido congelado).
- [x] 3.7 Executar auditoria determinística (`auditoria/auditar_conteudo.py`, `scripts/audit_sync.py` e, se houver alteração de código, `npm run build`). *(Aprovado: 0 apontamentos, `AUDIT_SYNC: OK`.)*
- [x] 3.8 Executar auditoria independente de diff (`research` subagent) validando compliance, integridade de decisões anteriores e zero regressões. *(Aprovado: `VERDICT: APPROVED`, 6/6.)*
- [x] 3.9 Atualizar `PROJECT_STATE.md`, realizar commit/push via SSH e solicitar autorização do fundador para arquivar o plano do Tema 3 e avançar ao **Tema 4** (Brand Book × `globals.css` + repaginação visual).

## 7. Critério de Conclusão

- `ADR-004` e `03.1.13_ArquiteturaBlogCMSEGEO.md` publicados cobrindo os 4 blocos do Blog, 6 categorias multilíngues, SEO/AEO/GEO, `/llms.txt` e plano completo de melhorias do `/sobre`.
- `auditar_conteudo.py` com 0 apontamentos e `audit_sync.py` verde (`npm run build` se aplicável).
- `PROJECT_STATE.md` atualizado e `<= 6 KB` em ambos os repositórios, com commits sincronizados em `origin/main`.

## Histórico de alterações

- 20/12/2026: Conclusão documental do Tema 3 após aprovação do Gate 3A (`Q3.1`–`Q3.4` Opção A, canal duplo `.md` + entrega direta por agente em `rascunho`).
- 20/12/2026: Criação do plano detalhado do Tema 3 aguardando respostas e aprovação do fundador no Gate 3A.
