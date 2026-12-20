---
tipo: plano
bloco: Planos
status: pronto_para_execucao
resumo: "Brief autocontido em 2 prompts para o Chat 2 do Piloto A/B (modelo de alto raciocínio + skill impeccable): Cenário 1 (Polish) e Cenário 2 (Proposta Reimaginada) em previews HTML isolados."
revisado: 20/12/2026
tags:
  - plano
  - tema-4
  - brief
  - piloto-ab
  - impeccable
---

# Brief Chat 2 — `impeccable` (Piloto A/B: Home + Dashboard)

## Como usar

1. Abra um **chat novo** no workspace `/Users/brunoblanco/saude-mental` usando **modelo de alto raciocínio** (ex.: Neon High / Pro).
2. Cole o **Prompt 1 (Etapa 1: Cenário 1 — Evolução & Polishing)**. Abra os 2 previews HTML gerados no navegador e avalie.
3. **No mesmo chat**, cole o **Prompt 2 (Etapa 2: Cenário 2 — Proposta Visual Reimaginada)**.
4. Traga o veredito consolidado dos 4 previews (Chat 1 + Chat 2) de volta ao Hub em uma única mensagem.

---

## Prompt 1 — Etapa 1: Cenário 1 (Evolução & Polishing da estrutura atual)

```text
Ative e siga rigorosamente a skill `/Users/brunoblanco/.agents/skills/impeccable/SKILL.md`.

### Setup Rápido (Sem desperdiçar cota)
Os arquivos `/Users/brunoblanco/saude-mental/.agents/context/PRODUCT.md` e `/Users/brunoblanco/saude-mental/.agents/context/DESIGN.md` já estão prontos e populados. Leia-os diretamente (ou via `load-context.mjs`). **NÃO** execute `impeccable teach`.

### TRAVA CRÍTICA DO BRAND BOOK (Neutralizar troca no Category-reflex check)
A paleta oficial de cores (`DESIGN.md`), a tipografia (`Cormorant Garamond` + `Public Sans` com `tabular-nums lining-nums`) e o logotipo Flor de Lótus (`homeostatica` minúscula) são **IMUTÁVEIS**. NÃO substitua paleta ou fontes no *Category-reflex check*. Direcione 100% da excelência anti-AI-slop da `impeccable` (zero side-stripe borders, zero identical card grids, zero gradient text, zero glassmorphism decorativo, ritmo assimétrico, micro-interações expo-out) para dentro dos tokens oficiais!

### Missão Sistêmica
Você está definindo a **identidade visual-mãe de TODO o ecossistema da `homeostatica`** (~26 rotas públicas e logadas), usando **2 telas-piloto** com registros distintos:
- **Home Institucional B2H (`/`)** → **`brand` register** (revista editorial e científica impressa em papel algodão quente `#F6F1E7`).
- **Dashboard Logada (`/dashboard`)** → **`product` register** (refúgio silencioso e tátil `#FAF7F2` / `#F6F1E7`, zero frieza de planilha).
Inclua espaço discreto para seletor de idioma (`PT / EN / ES`) previsto na arquitetura.

### Leituras Obrigatórias
1. `/Users/brunoblanco/saude-mental/.agents/context/PRODUCT.md`
2. `/Users/brunoblanco/saude-mental/.agents/context/DESIGN.md`
3. `/Users/brunoblanco/Obsidian Vault/Grupo Marab/02_Homeostatica/_planos/COPYLAB-Tema4_Pilotos_Home_Dashboard.md` (copy TRAVADA `verbatim` — proibido reescrever!)
4. Logos oficiais SVG (inclua inline no HTML): `/Users/brunoblanco/Obsidian Vault/Grupo Marab/02_Homeostatica/02_Tatico/02.09_Brand/ativos/logos/` (`logo-horizontal.svg`, `logo-mono-light.svg`, `logo-simbolo.svg`)
5. Estrutura atual (SOMENTE LEITURA): `src/app/(public)/page.tsx` e `src/app/(auth)/dashboard/page.tsx`

### Restrições Inegociáveis
- **REGRA DE OURO:** PROIBIDO editar, criar ou apagar qualquer arquivo dentro de `src/`!
- **Copy travada `verbatim`:** use exatamente os textos do `COPYLAB-Tema4_Pilotos_Home_Dashboard.md` (Hero aprovado, 4 pilares com `Regulação Emocional` e `Psicologia evolucionista`, `46% sintomas depressivos`, Manifesto terminando no `Algoritmo Emocional®`, 7º item `Jornada, Desafios e Conquistas` no Bloco 6, **5 etapas MAPRI**, **Bloco 8B comparativo B2H**, destaque **Bônus 14 Dossiês Científicos** no Plano Completo B2H `R$ 890,00`, e Dashboard delicada com Mensagem #19 e botões funcionais). Não gaste tempo reescrevendo depoimentos ou posts de blog (apenas layout limpo).
- **Par Cromático Tom-sobre-Tom nos ícones:** use as cores do Brand Book como superfície suave/borda e os tons escurecidos de alto contraste nos ícones/traços SVG (`Ameaça` `#036FBC`, `Autoimagem` `#D25400`, `Perda` `#490096`, `Conflito` `#A20000`, `Estresse` `#009B2C`).
- **Ícones autorais em SVG (~15 do piloto):** traço orgânico-geométrico fino e coerente com a Flor de Lótus (`stroke-width: 1.5`, legíveis em `375px` e `1440px`), substituindo PNGs `mix-blend-multiply` e a cruz médica do clipboard inline.
- **Carta do Futuro (Home):** reengenheirar uma interação limpa e tátil de abertura de envelope inspirada em `https://www.supershrimp.io/` (CSS/JS puro, sem texturas externas), com selo de cera estampado com `logo-simbolo.svg` (Flor de Lótus) no lugar do `"H"`.

### Etapa 1 — Cenário 1: Evolução & Polishing da Estrutura Atual
Preserve a sequência e lógica macro das seções atuais, eliminando todo AI-slop e elevando radicalmente hierarquia, contraste, espaçamento, ícones autorais e micro-interações.

Gere os **2 previews HTML autocontidos** (com Google Fonts `Cormorant Garamond` e `Public Sans`, responsivos `375px` + `1440px`):
- `/Users/brunoblanco/saude-mental/design-artifacts/previews/skill-b-cenario1-home.html`
- `/Users/brunoblanco/saude-mental/design-artifacts/previews/skill-b-cenario1-dashboard.html`

Ao concluir, pare e aguarde meu feedback antes de iniciar o Cenário 2.
```

---

## Prompt 2 — Etapa 2: Cenário 2 (Proposta Visual Reimaginada — colar no MESMO chat)

```text
Agora vamos executar a **Etapa 2 — Cenário 2: Proposta Visual Reimaginada**.

### CLÁUSULA DE RUPTURA ESTRUTURAL (Obrigatória)
Esqueça o grid, o layout e a composição do Cenário 1. É **proibido** fazer apenas uma versão 1.2 polida do que você acabou de gerar. Crie uma **proposta visual completamente diferente, ousada e memorável** para a identidade-mãe do ecossistema `homeostatica` (~26 rotas):
- Reimagine a arquitetura e a composição do Hero da Home (`brand` register).
- Reimagine completamente a apresentação dos **5 Grupos Emocionais**, das **5 etapas MAPRI**, do **Comparativo (Bloco 8B)** e da **Precificação com destaque ao Bônus dos 14 Dossiês**.
- Reimagine a abertura, hierarquia espacial e organização da **Dashboard** (`product` register) como um refúgio silencioso e tátil.
- Mantenha **100% IMUTÁVEIS** os tokens de `DESIGN.md` (incluindo o Par Cromático Tom-sobre-Tom), o logotipo Flor de Lótus (`homeostatica` minúscula), a copy `verbatim` do `COPYLAB`, a Carta do Futuro interativa com Flor de Lótus e a **REGRA DE OURO** (proibido editar qualquer arquivo em `src/`).

Gere exclusivamente os **2 novos previews HTML autocontidos** (sem sobrescrever os do Cenário 1):
- `/Users/brunoblanco/saude-mental/design-artifacts/previews/skill-b-cenario2-home.html`
- `/Users/brunoblanco/saude-mental/design-artifacts/previews/skill-b-cenario2-dashboard.html`

Ao finalizar, faça um resumo objetivo de 5 linhas contrastando a filosofia do Cenário 1 vs. Cenário 2 e como cada um escala para o restante das ~26 rotas.
```
