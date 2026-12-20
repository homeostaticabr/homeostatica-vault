# PLAN 20261215-0012: Refino visual do motor editorial (componentes, imagens, mermaid e quebras)

## 1. Objetivo e escopo fechado

Tornar os PDFs do motor editorial visualmente atraentes, sem sair do Markdown do cofre. Entram: imagens no meio do texto com tratamento próprio, diagramas Mermaid, controle de quebra de página perto de títulos, abertura de capítulo e uma biblioteca de componentes visuais.

Fora de escopo: Canva, EPUB, publicação web, geração de fotos por IA, mudança de paleta ou de fontes.

## 2. Resposta conceitual (o que é skill, o que é motor, o que é swipe file)

Três camadas, com papéis distintos:

- **Motor (`ativos/editorial/`)**: implementa. Adiciona containers, CSS, renderização de Mermaid e regras de quebra. É onde o visual acontece de fato.
- **Skill (`~/.config/opencode/skills/editorial/`)**: decide. Diz quando usar cada componente, quantos por página, o que nunca fazer. Sem skill, o motor vira um menu sem critério.
- **Swipe file (`ativos/editorial/referencias/`)**: calibra gosto. Capturas de publicações boas com uma nota de duas linhas sobre o que copiar. Não gera código, só orienta escolha.

Swipe file sozinho não deixa o ebook bonito. Skill sozinha não desenha nada. O ganho real vem de implementar componentes e usar a skill para escolher entre eles.

## 3. Diagnóstico do estado atual

- `figura` existe, mas só em largura de coluna, com `max-height: 118mm`, sem variação de layout.
- Não existe abertura de capítulo nem divisor de seção.
- `h2` e `h3` têm `break-after: avoid`, mas o Paged.js não respeita isso de forma confiável quando o primeiro bloco seguinte é grande. Falta agrupar título e primeiro bloco.
- Não existe Mermaid, card de número, citação de destaque, linha do tempo, checklist, comparação ou verbete.
- Legenda de figura não é numerada.
- Não existe catálogo navegável nem revisão visual rápida.

## 4. Arquivos exatos

Editar:
- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/build.mjs`
- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/styles/pdf.css`
- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/qa.mjs`
- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/package.json`
- `~/.config/opencode/skills/editorial/SKILL.md`
- `02_Tatico/02.1_DiretrizesEDesign/02.1.02_IdentidadeVisualEDesignSystem.md` (Seção 5.3)
- `02_Tatico/02.1_DiretrizesEDesign/02.1.00_mapa.md`

Criar:
- `ativos/editorial/CATALOGO.md` (contrato de componentes, com exemplo de código de cada um)
- `ativos/editorial/templates/catalogo.md` (documento que renderiza todos os componentes)
- `ativos/editorial/referencias/` (swipe file com capturas e notas)
- `ativos/editorial/lib/mermaid.mjs` (renderização de Mermaid para SVG no build)
- `ativos/editorial/.gitignore` (out, node_modules, cache)

## 5. Tarefas

### Fase 1, controle de quebra e ritmo de leitura
- [x] 1.1 Pós-processar o HTML em `build.mjs`: envolver cada `h2` e `h3` com o primeiro bloco seguinte em `<div class="keep">`, com `break-inside: avoid`, para o título nunca ficar sozinho no pé da página.
- [x] 1.2 Revisar `orphans` e `widows` com 3 linhas e testar em documento real.
- [x] 1.3 Garantir que `figure`, `.destaque`, `.keep`, tabela e componentes novos nunca quebrem no meio.
- [x] 1.4 Remover página em branco acidental ao final de seção (rodapé e fechamento).
- [x] 1.5 Critério: no eBook de Abandono, nenhuma página começa com título isolado e nenhuma seção termina com linha solta.

### Fase 2, imagens com tratamento
- [x] 2.1 Variações de figura: padrão, `larga` (ocupa a coluna útil inteira com respiro menor), `lado` (texto à esquerda, imagem à direita em 50/50), `galeria` (duas imagens com legenda cada), `fundo` (imagem cheia com texto sobreposto e véu).
- [x] 2.2 Legenda numerada automática (`Figura 3`), com `numerar_figuras: false` no frontmatter. Resolvida no build, porque o contador CSS não sobrevive à paginação do Paged.js.
- [x] 2.3 Regras de imagem: arredondamento de 1,5 mm, sem distorção (`object-fit: cover` só em `fundo`), altura máxima por variação e `break-inside: avoid`.
- [x] 2.4 Perfil de qualidade no QA: aviso no build quando a imagem raster tiver menos de 1000 px de largura para A5.
- [x] 2.5 Imagem abstrata de exemplo em `assets/figura-ondas.svg`. O eBook de Abandono ainda não tem acervo de imagem, então não há pasta de assets dele.

### Fase 3, Mermaid
- [x] 3.1 Instalar `mermaid` e reusar `puppeteer-core` como renderizador.
- [x] 3.2 Criar `lib/mermaid.mjs`: recebe o código, renderiza em Chrome headless, devolve SVG com `themeVariables` da paleta oficial, layout compacto para A5 e cache por hash em `out/.mermaid/`.
- [x] 3.3 Container `::: mermaid` no `build.mjs`, com legenda opcional, fallback para bloco monoespaçado e aviso no terminal se a renderização falhar.
- [x] 3.4 Diagramas de exemplo no `templates/exemplo.md`: fluxo linear e mapa de decisão.
- [x] 3.5 Critério: diagrama vetorial no PDF, texto legível a 8 pt, cores da paleta, sem corte de borda.

### Fase 4, biblioteca de componentes
- [x] 4.1 `::: numero` (número grande, rótulo e fonte).
- [x] 4.2 `::: citacao` (citação de destaque com atribuição).
- [x] 4.3 `::: checklist` (itens com marcador de verificação).
- [x] 4.4 `::: passos` (sequência numerada com fio condutor).
- [x] 4.5 `::: comparacao` (antes e depois, com rótulos nas colunas).
- [x] 4.6 `::: definicao` (termo e explicação em formato de verbete).
- [x] 4.7 `::: nota` (nota lateral com fio dourado, corpo menor).
- [x] 4.8 Abertura de capítulo: numeral grande, título, sinopse curta e respiro, sempre em página nova.
- [x] 4.9 Regra de contenção: no máximo 2 componentes visuais por página de texto, validada no QA.
- [x] 4.10 Critério: catálogo renderizado em PDF mostra todos os componentes sem estourar página.

### Fase 5, catálogo, revisão visual e swipe file
- [x] 5.1 `templates/catalogo.md` com todos os componentes em contexto de uso.
- [x] 5.2 Comando `node build.mjs catalogo` gerando PDF e PNG por página em `out/catalogo/`.
- [x] 5.3 Revisar as capturas, ajustar espaçamento, hierarquia e peso até o conjunto parecer coeso.
- [x] 5.4 Swipe file: 10 a 15 referências em `referencias/` com nota de duas linhas cada (o que copiar e o que evitar).
- [x] 5.5 `CATALOGO.md` com o código de cada componente e uma frase de quando usar.

### Fase 6, skill e propagação
- [x] 6.1 Atualizar a skill `editorial` com o catálogo, a regra de contenção e o fluxo de revisão visual.
- [x] 6.2 Atualizar a Seção 5.3 do `02.1.02` com os novos componentes e o Mermaid.
- [x] 6.3 Registrar `CATALOGO.md` no `02.1.00_mapa.md`.
- [x] 6.4 Rodar o eBook de Abandono com um diagrama real e comparar antes e depois.
- [x] 6.5 Auditoria com subagente de contexto limpo e correção de divergências.
- [x] 6.6 Remover temporários, arquivar este plano e registrar em `99_Arquivo/99.00_mapa.md`.

## 6. Abordagem econômica

- Agente único com edições diretas em CSS e JS. Não vale subagente para desenhar componente: o custo de contexto supera o ganho.
- Nenhum script em Python é necessário. O motor já é Node e o Chrome já está instalado.
- O único gasto novo de dependência é `mermaid` (alguns MB). `mmdc` completo é evitado para não baixar um segundo Chrome.
- A revisão visual usa captura de página, que custa pouco e resolve gosto mais rápido do que descrever em texto.

## 7. Critério de conclusão

O eBook de Abandono sai com abertura de capítulo, pelo menos um diagrama Mermaid, imagens com legenda numerada, nenhum título órfão no pé da página e um catálogo que qualquer sessão futura consegue consultar para compor uma peça nova sem redescobrir as regras.

## 8. Aprendizados registrados durante a execução

- **Quebra no Paged.js:** o módulo de quebras resolve `break-before` por `querySelectorAll` dentro do conteúdo. Regra presa a `body` nunca casa e a quebra é silenciosamente ignorada. Por isso a classe `quebra-antes` vai no próprio grupo, nunca no `body`.
- **Título e primeiro bloco:** o `break-after: avoid` do título não basta. O agrupamento em `.keep` com `break-inside: avoid` é o que segura o título na mesma página do primeiro parágrafo.
- **Contador CSS não sobrevive:** `counter-increment` em `figcaption::before` zera a cada página paginada. A numeração de figuras é feita no build, com atributo `data-figura`.
- **Diagrama alto quebra o ritmo:** bloco de 112 mm mais margens e legenda ocupa cerca de 143 mm e nunca cabe no meio da página, o que abre vão de meia página. No A5, o padrão seguro é fluxo horizontal de até quatro nós curtos.
- **Espaçamento do Mermaid infla a largura:** com o layout padrão, quatro nós longos passam de 750 px e o texto cai para menos de 6 pt. `nodeSpacing` e `rankSpacing` reduzidos no `lib/mermaid.mjs` devolvem a legibilidade.
- **`<figure>` dentro de `<p>`:** imagem seguida de texto na linha de baixo gera figura dentro de parágrafo e quebra o layout do bloco `fundo`. O build extrai a figura e devolve o texto restante em parágrafo próprio.
- **Contador CSS some na paginação:** o Paged.js limpa `counter-reset` e `counter-increment` do autor ao montar as páginas. A numeração dos `passos` é escrita no build, com `01`, `02` e `03` em elemento próprio, nunca por contador CSS.
- **Contenção medida, não estimada:** o QA conta os componentes por página no HTML paginado e reprova com a lista de páginas acima de dois. A regra pega excesso real, não intenção.
- **Uma prova por componente:** o catálogo usa `quebra_secao: true` e uma seção por componente. Assim cada página é uma ficha limpa, sem precisar de captura recortada.

## 9. Registro da comparação antes e depois (item 6.4)

O eBook de Abandono foi compilado duas vezes a partir do mesmo arquivo, uma com o bloco `::: mermaid` removido e outra com ele, e as páginas 4 e 5 foram capturadas para conferência.

- **Antes:** 16 páginas, seção 1.1 abria com dois parágrafos de texto corrido e a reação aguda ocupava a coluna sem apoio visual. Página 4 era só texto.
- **Depois:** 16 páginas, mesma contagem, pois o fluxo horizontal curto ocupou um vão que já existia. O diagrama do ciclo entrou vetorial, com texto legível na coluna de 108 mm e a legenda explicando o retorno do ciclo. A página 4 passou a ter respiro visual sem empurrar o capítulo.
- Nenhum título órfão apareceu nas duas versões e o QA aprovou a versão final.
- Comparação visual descartada ao final para não deixar artefato intermediário, como prevê o item 6.6.

### 9.1 Estado final com abertura de capítulo

Depois da comparação acima, os cinco capítulos receberam `::: abertura` com numeral, título e sinopse. O eBook fechou em 18 páginas, com o capítulo 1 abrindo na página 4 e os demais em página própria. O texto de apresentação foi ajustado em duas frases para caber na página 3, sem sobra de duas linhas na página seguinte. Páginas de fim de capítulo ficam curtas por desenho: a abertura sempre começa página nova, regra registrada no item 4.8.
