# PLAN 20261214-0128: Motor editorial PDF e PPTX da homeostatica

## 1. Objetivo e escopo fechado

Criar um motor local que converte os textos em Markdown do cofre em PDF A4/A5 e em deck 16:9, aplicando a identidade visual vigente, com capa ilustrada, sumário automático paginado, colunas, figuras legendadas e controle de página.

Escopo fechado:
- Um kit técnico em `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/`.
- Uma skill fina em `~/.config/opencode/skills/editorial/SKILL.md`.
- Um piloto real com auditoria.
- Fora de escopo: Canva (fica para ciclo futuro), publicação web, EPUB, e-mail.

Decisões travadas na execução:
- PDF: Markdown -> HTML -> Paged.js -> PDF via Chrome 159.
- Deck: Marp, com PDF fiel, PPTX de imagem e PNG por slide.
- PPTX editável: Pandoc 3.14 com `--reference-doc` da marca.
- Typst, WeasyPrint e brew: descartados.
- `::: paisagem` descartado: o Paged.js não troca o tamanho da folha no meio do documento. Substituído por `::: compacta` (tabela densa).

## 2. Estado das ferramentas

- [x] Node 26 e npx disponíveis.
- [x] Google Chrome 159.
- [x] Pandoc 3.14 em `~/.local/bin/pandoc`.
- [x] Cormorant Garamond já instalada.
- [x] Public Sans e Montserrat em `ativos/fontes/` e em `~/Library/Fonts`.
- [x] `@marp-team/marp-cli` 4.5.1 instalado no kit.

## 3. Arquivos exatos

Lidos antes de executar:
- `02_Tatico/02.1_DiretrizesEDesign/ativos/design-tokens.css`
- `02_Tatico/02.1_DiretrizesEDesign/02.1.02_IdentidadeVisualEDesignSystem.md`
- `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md`
- `00_Nucleo/00.05_Constituicao.md`

Criados:
- `ativos/editorial/package.json`
- `ativos/editorial/build.mjs` (comandos `pdf`, `deck`, `pptx`)
- `ativos/editorial/qa.mjs`
- `ativos/editorial/styles/pdf.css`
- `ativos/editorial/styles/deck.css`
- `ativos/editorial/styles/referencia.pptx`
- `ativos/editorial/tools/referencia-pptx.py`
- `ativos/editorial/templates/exemplo.md`
- `ativos/editorial/templates/deck-exemplo.md`
- `ativos/editorial/assets/capa-abstrata.svg`
- `~/.config/opencode/skills/editorial/SKILL.md`

Editar ao final (propagação):
- `02_Tatico/02.1_DiretrizesEDesign/02.1.00_mapa.md`
- `02_Tatico/02.1_DiretrizesEDesign/02.1.02_IdentidadeVisualEDesignSystem.md`
- `PROJECT_STATE.md`, se existir.

## 4. Contrato de autoria no Markdown

```yaml
---
titulo: "Título da peça"
subtitulo: "Linha de apoio"
colecao: "Coleção Emoção Única"
formato: A5             # A5 | A4
capa_imagem: assets/fundo.svg
capa_layout: cheia      # cheia | split | tipografica (padrão)
sumario: true
sumario_profundidade: 2
rodape: "CVV 188 · SAMU 192"
cabecalho_esq: "Título curto"
cabecalho_dir: "Coleção"
quebra_secao: false
---
```

Blocos: `::: cols-2`, `::: cols-3` (com `+++`), `::: figura`, `::: destaque`, `::: compacta`, `::: pagina`.

## 5. Tarefas

### Fase 1, base técnica
- [x] 1.1 `package.json` com `markdown-it`, `markdown-it-container`, `gray-matter`, `pagedjs`, `puppeteer-core`, `@marp-team/marp-cli`.
- [x] 1.2 `npm install` e Chrome encontrado por `puppeteer-core`.
- [x] 1.3 `build.mjs` com `pdf`, `deck` e `pptx`. O comando `todos` foi descartado: encadear saídas esconde falha parcial.
- [x] 1.4 Fontes carregadas por `@font-face` com `file://` absoluto, independentes do sistema.

### Fase 2, estilos de PDF
- [x] 2.1 `@page` A5 `20/16/18mm`, página nomeada `capa` e `abertura`, A4 por frontmatter.
- [x] 2.2 Capa tipográfica, `split` e `cheia` com véu e fio dourado.
- [x] 2.3 Sumário automático com numeração de página, hierarquia por `sumario_profundidade` e fio pontilhado.
- [x] 2.4 Cabeçalho e rodapé vindos do frontmatter, com fallback no título e na coleção.
- [x] 2.5 `cols-2`, `cols-3`, `figura` com legenda, `destaque`, `compacta`, quebra de página.
- [x] 2.6 Cormorant em títulos, Public Sans no corpo, Montserrat em rótulos.
- [x] 2.7 Sem branco puro e sem preto puro.
- [x] 2.8 `::: compacta` no lugar de `paisagem`, no build, no CSS, nos templates e na Seção 5.3 do `02.1.02`.

### Fase 3, deck e PPTX
- [x] 3.1 `styles/deck.css` como tema Marp 16:9.
- [x] 3.2 Layouts `abertura`, `divisor`, `citacao`, `duas`, conteúdo padrão.
- [x] 3.3 `templates/deck-exemplo.md` como modelo.
- [x] 3.4 `styles/referencia.pptx` com tema da marca, gerado por `tools/referencia-pptx.py`.
- [x] 3.5 `pandoc --slide-level=2 --reference-doc` gerando PPTX nativo: 7 slides do eBook de Abandono.

### Fase 4, controle de qualidade
- [x] 4.1 `qa.mjs` reprovando travessão, dossiê, branco puro, preto puro, imagem sem `alt` e rodapé ausente.
- [x] 4.2 Tabela no terminal e código de saída diferente de zero em caso de falha.

### Fase 5, skill
- [x] 5.1 `SKILL.md` com gatilhos, comandos, contrato e regras da marca.
- [x] 5.2 Skill instalada em `~/.config/opencode/skills/editorial/`.

### Fase 6, piloto e auditoria
- [x] 6.1 PDF A5 com capa, sumário e seções em duas colunas a partir do eBook de Abandono.
- [x] 6.2 Deck 16:9 de demonstração (`templates/deck-exemplo.md`, 9 slides) e PPTX nativo do eBook de Abandono com 7 slides. O deck Marp do eBook não foi gerado porque prosa longa não vira slide sem reescrita: o deck é autoral, com `---` entre slides.
- [x] 6.3 Conferência visual de capa, numeração, sumário e rodapé.
- [x] 6.4 Auditoria com subagente de contexto limpo.
- [x] 6.5 Divergências corrigidas: regra de rodapé e numeração do QA, HTML de prévia estável, Cormorant embutida, histórico do `02.1.02`, propagação em `00.03`, `00.08` e `03.01`.
- [x] 6.6 Propagação nos mapas, no `02.1.02`, no `PROJECT_STATE.md`, no `00.03`, no `00.08` e no `03.01`.
- [x] 6.7 Temporários removidos e plano movido para `99_Arquivo/99.6_PlanosExecutados/`.

## 6. Comandos de uso

```bash
cd "02_Tatico/02.1_DiretrizesEDesign/ativos/editorial"
node build.mjs pdf  "caminho/arquivo.md"
node build.mjs deck "caminho/deck.md"
node build.mjs pptx "caminho/arquivo.md"
node qa.mjs out/arquivo.html
```

Saída em `editorial/out/`. Destino final previsto: `03_Operacional/03.2_ProdutoConteudo/entregaveis/<slug>/`.

## 7. Critério de conclusão

Um `.md` real do cofre produz, sem ajuste manual, um PDF com capa, sumário paginado e duas colunas, mais um deck 16:9 e um PPTX editável, passando no `qa.mjs` e aprovados na auditoria de contexto limpo.
