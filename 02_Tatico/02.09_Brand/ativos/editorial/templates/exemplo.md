---
titulo: "Exemplo de composição"
subtitulo: "Recursos do motor editorial"
colecao: "Demonstração"
capa_imagem: ../assets/capa-abstrata.svg
capa_layout: cheia
formato: A5
sumario: true
sumario_profundidade: 2
rodape: "Exemplo interno de composição"
---

# Exemplo de composição

Este arquivo existe para mostrar, em poucas páginas, o que o motor editorial faz com um Markdown comum. A capa usa uma imagem com véu azul, o sumário é montado a partir dos títulos e cada bloco abaixo tem um efeito próprio na diagramação.

O texto que você lê aqui é apenas demonstração. O conteúdo real continua sendo escrito no cofre, com a mesma estrutura de sempre: títulos, parágrafos, listas e tabelas.

## 1. Duas colunas

Blocos de coluna servem para comparar ideias lado a lado, sem criar tabelas. O motor divide o conteúdo no marcador de três sinais de mais.

::: cols-2
**Coluna esquerda.** Use para o antes, para o problema ou para o que a pessoa sente no dia a dia. O texto aqui é curto e direto, com respiração própria.

A coluna aceita parágrafos, listas e negrito sem perder o alinhamento.
+++
**Coluna direita.** Use para o depois, para a solução ou para o que muda na prática. O contraste fica visível sem esforço de leitura.

Duas colunas funcionam bem em página A5 e continuam legíveis em impressão.
:::

Três colunas também estão disponíveis para listas curtas, critérios ou etapas.

## 2. Imagens no meio do texto

Uma figura comum ocupa a coluna útil, com legenda numerada automática e sem quebrar entre páginas.

::: figura
![Composição abstrata na paleta oficial, usada como capa e como figura interna](../assets/capa-abstrata.svg)
:::

A versão larga aproveita um pouco da margem e serve para imagem de abertura de seção, quando o desenho é o argumento mais forte do trecho.

::: figura larga
![Ondas sobre fundo creme, versão larga para abertura de seção](../assets/figura-ondas.svg)
:::

Quando o texto explica a imagem, a versão lado coloca os dois na mesma faixa de leitura. A imagem entra à esquerda e a explicação fica na coluna da direita, com alinhamento à esquerda.

::: figura lado
![Recorte vertical da composição abstrata](../assets/figura-ondas.svg)
A imagem não ilustra o texto: ela sustenta uma ideia que o parágrafo sozinho não carrega. Por isso o par figura e explicação ocupa a mesma faixa horizontal, sem competir com o corpo do texto.
:::

Duas imagens que se comparam pedem galeria, com legenda própria em cada uma.

::: figura galeria
![Primeira variação da composição](../assets/capa-abstrata.svg)
![Segunda variação, com ondas verdes e azuis](../assets/figura-ondas.svg)
:::

Para abrir uma seção com impacto, a versão fundo coloca o texto sobre a imagem, com véu azul para garantir contraste de leitura.

::: figura fundo
![Fundo abstrato com ondas](../assets/figura-ondas.svg)
Toda regulação começa na percepção de que algo mudou.
:::

## 3. Diagramas

Diagramas são escritos em Mermaid e chegam ao PDF como vetor, com as cores da paleta. O desenho é resolvido no build, não no leitor: o que você vê no PDF é o mesmo que fica no arquivo final.

::: mermaid O caminho entre o sinal e a resposta
flowchart LR
  A[Sinal] --> B[Ameaça]
  B --> C[Defesa]
  C --> D[Regulação]
:::

O mesmo recurso serve para mapas de decisão, com ramificações e agrupamentos.

::: mermaid Onde a defesa se organiza
flowchart TD
  S[Pressão do ambiente] --> P{Percebo a pressão?}
  P -->|sim| R[Resposta regulada]
  P -->|não| T[Resposta automática]
  R --> C[Corpo]
  R --> V[Vínculo]
  T --> F[Fuga]
  T --> E[Explosão]
:::

## 4. Tabela e destaque

Tabelas recebem cabeçalho dourado, linhas alternadas e nunca são cortadas no meio.

| Recurso | Efeito no PDF | Efeito no deck |
| :--- | :--- | :--- |
| Capa | Imagem com véu ou split | Slide de abertura |
| Sumário | Páginas reais | Não se aplica |
| Colunas | Grid de 2 ou 3 | Grid de 2 ou 3 |
| Diagrama | Vetor com paleta | Imagem vetorial |

Um trecho que precisa de pausa visual pode virar destaque.

::: destaque
A leitura entrega clareza. A regulação se constrói com repetição prática, no corpo, na hora da pressão.
:::

Quando a tabela tem muitas colunas, o bloco compacto reduz corpo e respiro para caber.

::: compacta
### Tabela densa sem estourar a página

| Recurso | A5 | A4 | Uso típico | Observação |
| :--- | :--- | :--- | :--- | :--- |
| Coluna útil | 116 mm | 178 mm | Texto corrido | Medida entre margens |
| Tabela normal | 8 pt | 8 pt | Até 4 colunas | Padrão do motor |
| Tabela compacta | 7,2 pt | 7,2 pt | 5 colunas ou mais | Ajuste automático |
:::

## 5. Fechamento

O rodapé com o aviso educativo e o número da página continua em todas as páginas, sem repetir trabalho. Seções podem começar em página nova quando isso serve ao texto, nunca por reflexo.

O mesmo Markdown gera o PDF e o deck. A diferença está só no motor de saída.
