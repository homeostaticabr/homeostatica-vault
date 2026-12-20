---
tipo: referencia
bloco: Tático
resumo: "Contrato dos blocos visuais do motor editorial: código exato, regra de uso e prova renderizada."
revisado: 15/12/2026 00:55
tags:
  - design
  - editorial
  - catalogo
---

# Catálogo de composição

Contrato dos blocos visuais do motor editorial. Cada item traz o código exato e a hora de usar. A prova renderizada é `templates/catalogo.md`, que compila com `node build.mjs catalogo` para `out/catalogo.pdf` e um PNG por página em `out/catalogo/`.

Regra geral: no máximo dois blocos visuais por página de texto. O QA reprova a peça quando a contagem passa disso.

## 1. Figura

Uma imagem que acompanha o argumento. A legenda vem do texto alternativo e é numerada automaticamente.

```markdown
::: figura
![Descrição objetiva da imagem](assets/foto.jpg)
:::
```

- Padrão: coluna útil, altura máxima de 118 mm.
- Use quando o texto estiver explicando o que a imagem mostra.

## 2. Figura larga

Ocupa a margem e serve para abrir seção com imagem.

```markdown
::: figura larga
![Descrição](assets/abertura.jpg)
:::
```

- Avança 8 mm para cada lado, altura máxima de 132 mm.
- Use uma vez por capítulo, no início.

## 3. Figura lado

Imagem e explicação na mesma faixa horizontal.

```markdown
::: figura lado
![Descrição](assets/detalhe.jpg)
Parágrafo que explica a imagem, alinhado à esquerda.
:::
```

- Duas colunas iguais, imagem à esquerda e texto à direita.
- Use quando a imagem precisa de explicação imediata, sem quebrar o ritmo do corpo.

## 4. Figura galeria

Duas imagens comparadas, com legenda própria.

```markdown
::: figura galeria
![Primeira variação](assets/a.jpg)
![Segunda variação](assets/b.jpg)
:::
```

- Duas colunas de 52 mm de altura, legendas alinhadas.
- Use só em comparação. Três imagens viram poluição no A5.

## 5. Figura fundo

Imagem cheia com véu azul e texto por cima.

```markdown
::: figura fundo
![Fundo](assets/fundo.jpg)
Frase curta que merece pausa.
:::
```

- Altura mínima de 96 mm, texto em bege sobre véu azul.
- Use no máximo uma vez por capítulo, sempre com frase curta.
- A legenda da imagem fica oculta e não entra na numeração de figuras.

## 6. Diagrama Mermaid

Desenhado no build e entregue em vetor.

```markdown
::: mermaid Legenda que acrescenta informação
flowchart LR
  A[Sinal] --> B[Alerta]
  B --> C[Hábito]
  C --> D[Alívio]
:::
```

- Limite prático no A5: quatro nós curtos na horizontal. Cinco nós longos em linha derrubam o texto para menos de 6 pt.
- Para fluxo maior, use `flowchart TD` com até três níveis ou divida em dois diagramas.
- Paleta, fonte e espaçamento já vêm do motor. Não passe cor no código.
- Se a renderização falhar, o build avisa, grava o código como texto e o QA reprova.

## 7. Número

Abre um dado que merece pausa.

```markdown
::: numero
72%
+++
Pessoas que relatam medo de abandono em algum vínculo afetivo
+++
Fonte: estudo interno, 2026
:::
```

- Campos separados por `+++`: valor, rótulo e fonte.
- Valor em corpo grande, fundo azul, fonte pequena em caixa alta.
- Use um por página, sempre com fonte. Sem fonte, o número vira ornamento.

## 8. Citação

Destaque com atribuição.

```markdown
::: citacao
Frase citada que o texto já preparou.
+++
Autora, obra
:::
```

- Campos separados por `+++`: texto e atribuição.
- Fio dourado em cima e embaixo, serifada em itálico.
- Sem atribuição, não use: vira frase solta.

## 9. Checklist

Lista de conferência com marca desenhada no CSS.

```markdown
::: checklist
- Primeiro item.
- Segundo item.
- Terceiro item.
:::
```

- Use no fechamento de um bloco, nunca no meio de um argumento.
- Três a cinco itens. Acima disso, vira lista comum.

## 10. Passos

Sequência numerada com fio condutor.

```markdown
::: passos
Primeiro passo.
+++
Segundo passo.
+++
Terceiro passo.
:::
```

- Cada trecho separado por `+++` vira um passo numerado no build.
- Três a cinco passos. Acima disso, divida em dois blocos.

## 11. Comparação

Duas leituras do mesmo fato, com rótulos simétricos.

```markdown
::: comparacao
Antes
+++
Texto da primeira leitura.
+++
Depois
+++
Texto da segunda leitura.
:::
```

- Quatro campos separados por `+++`: rótulo A, texto A, rótulo B, texto B.
- Rótulos curtos e simétricos. A coluna da esquerda recebe fundo creme.

## 12. Definição

Verbete com termo e explicação.

```markdown
::: definicao
Abandono
+++
Medo e dor de perder a presença de alguém importante.
:::
```

- Dois campos separados por `+++`: termo e texto.
- Termo curto, explicação direta, fio dourado à esquerda.

## 13. Nota

Nota lateral com corpo menor.

```markdown
::: nota Quando procurar ajuda
Texto da nota em corpo reduzido.
:::
```

- Título curto na linha de abertura, depois do nome do bloco.
- Serve para ressalva, contexto ou orientação de cuidado, não para o argumento principal.

## 14. Abertura de capítulo

Numeral, título e sinopse em página nova.

```markdown
::: abertura
08
## 8. Abertura de capítulo
Sinopse curta em uma frase.
:::
```

- O `H2` dentro do bloco entra no sumário normalmente.
- O bloco força página nova e concentra numeral, título e sinopse.
- Use só na abertura de capítulo, nunca no meio de uma seção.

## 15. Colunas

```markdown
::: cols-2
Comparação à esquerda.
+++
Comparação à direita.
:::
```

- `cols-2` e `cols-3`, separadas por `+++`.
- Use para contraste curto, nunca para parágrafo longo.

## 16. Destaque

```markdown
::: destaque
Frase que merece pausa visual.
:::
```

- Fundo creme, corpo serifado, fio dourado.
- Use para uma ideia por página, no máximo.

## 17. Tabela compacta

```markdown
::: compacta
| Coluna | Coluna | Coluna | Coluna | Coluna |
| :--- | :--- | :--- | :--- | :--- |
| Dado | Dado | Dado | Dado | Dado |
:::
```

- Reduz corpo e respiro para cinco colunas ou mais.
- Tabela normal já não quebra no meio. A compacta existe só para largura.

## 18. Quebra de página

```markdown
::: pagina
Conteúdo que começa em página nova.
:::
```

- Use quando a peça exige respiro, não por reflexo.

## 19. Regras de paginação automática

- Título e primeiro bloco andam juntos: o motor agrupa `h2` e `h3` com o bloco seguinte e nunca deixa título no pé da página.
- Tabela longa e lista com mais de três itens ficam fora desse grupo, para não abrir vão grande.
- `quebra_secao: true` no frontmatter força todo `h2` a começar página nova.
- A abertura de capítulo cuida da própria quebra e não duplica a regra de seção.
- `orphans` e `widows` estão em três linhas: nenhum parágrafo deixa uma linha solta no topo ou no pé.

## 20. Imagens

- Texto alternativo é obrigatório: vira legenda e entra no PDF.
- Imagem raster abaixo de 1000 px de largura gera aviso no build.
- SVG entra como vetor e não recebe o aviso.
- `numerar_figuras: false` no frontmatter desliga a numeração automática.

## 21. Contenção visual

- No máximo dois componentes por página de texto: figura, diagrama, destaque, número, citação, checklist, passos, comparação, definição, nota, colunas e abertura entram na conta.
- O QA reprova com a lista de páginas que passaram do limite.
- A regra existe porque visual em excesso derruba a leitura, não porque falta espaço.

## 22. Revisão de gosto

- `referencias/SWIPE.md` reúne doze publicações com o que copiar e o que evitar em cada uma.
- A revisão visual usa `node build.mjs catalogo` e compara página por página.
- Ajuste espaçamento, hierarquia e peso até o conjunto parecer coeso. Não acrescente bloco novo para resolver problema de ritmo.

## 23. Lições práticas de exportação HTML e PDF (Chrome e Puppeteer)

Aprendizados consolidados para evitar quebras silenciosas em qualquer peça HTML/CSS ou PDF gerada por agentes no cofre:

- **Caminho oficial atual do motor:** `02_Tatico/02.09_Brand/ativos/editorial/` (a referência antiga `02.1_DiretrizesEDesign/ativos/editorial/` não existe mais).
- **Arquitetura definitiva de folha fixa (para Brand Books, decks e catálogos):** nunca pagine um site de rolagem contínua com `break-before: page` em cima de `@media print`. Use um template próprio com contêineres `.sheet` travados em tamanho físico exato (`width: 297mm; height: 210mm; padding: 15mm 18mm; overflow: hidden; page-break-after: always;`), garantindo margens idênticas em 100% das páginas e eliminando vazamentos e páginas com duas cores de fundo.
- **Portão obrigatório de inspeção visual (`PDF → PNG → olhar`):** jamais declare um PDF pronto olhando apenas contagem de páginas ou altura em pixels. Exporte PNG de cada folha via Puppeteer (`sheet.screenshot()`) e inspecione visualmente cada página antes de entregar.
- **Alternativa gratuita para livros e relatórios longos:** quando o projeto exigir diagramação complexa de texto corrido (nível InDesign, mais previsível que HTML/Paged.js), avalie **Typst** (gratuito, open-source e determinístico).
- **Isolar breakpoints responsivos na tela:** declare sempre `@media screen and (max-width: ...)` em páginas HTML que também viram PDF. Sem a palavra `screen`, o motor de impressão do Chrome aciona regras de celular mesmo em A4 paisagem (`297mm`), empilhando grades e multiplicando páginas.
- **Exportação determinística com Puppeteer:** o diálogo `Cmd+P` aplica heurísticas próprias de margem e escala. Sempre que precisar de fidelidade exata, use `puppeteer-core` com `preferCSSPageSize: true`, `printBackground: true` e `margin: { top: 0, right: 0, bottom: 0, left: 0 }` (mesmo padrão de `build.mjs`).
- **A4 paisagem e seções duplas:** materiais horizontais estilo Brand Book ou deck usam `@page { size: A4 landscape; margin: 0; }`. Quando uma `<section>` tiver uma quebra interna intencional (`break-before: page`), mantenha `break-inside: auto` na `<section>` pai para evitar páginas em branco.
- **Cuidado com `min-height: 210mm` e conteúdo alto:** se uma faixa tiver mais conteúdo do que `210mm` descontando padding, o excesso vaza para uma página extra quase vazia. Ajuste padding, altura dos blocos e margens no `@media print` até cada spread fechar inteiro em uma única folha.
- **Validação XML de SVGs:** comentários XML com duplo hífen (`--` dentro de `<!-- ... -->`) invalidam o SVG quando carregado via `<img>` (causa silenciosa de logo quebrada em HTML e PDF). Valide todos os SVGs com parser XML antes de publicar.
- **Tipografia numérica:** use `Public Sans` com `font-variant-numeric: tabular-nums lining-nums` para métricas, porcentagens e preços alinhados (`%` limpo e alinhamento tabular sem depender de `Montserrat`).
- **Piso tipográfico mínimo em A4 paisagem:** mantenha `body` em `14.5px` a `15px`, legendas e descrições de apoio em pelo menos `12px` a `13px`, e metadados/rodapés/labels em pelo menos `10.5px` a `11px`. Nunca use `8px` ou `9px` em conteúdo de leitura.
- **Distribuição vertical sem buracos:** em folhas com 2 ou 3 blocos, prefira `justify-content: center` com `gap` controlado (`10mm` a `14mm`). Evite `justify-content: space-between` dentro de `.sheet-body` (empurra os blocos para os extremos e abre vazio no meio) e `justify-content: flex-start` quando houver sobra vertical grande no rodapé.
- **Sombras e rótulos em PDF:** evite `box-shadow` difuso em mockups sobre fundos coloridos (no PDF costuma virar borda borrada); prefira contraste plano ou borda sutil de `1px`. Mantenha respiro mínimo de `4mm` entre rótulo (`.mock-label`) e objeto.
