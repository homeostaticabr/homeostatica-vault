# PLAN 20261216-0935: Refino visual do deck 16:9 (escala tipográfica e numeração)

## 1. Objetivo e escopo fechado

Corrigir o PowerPoint 16:9 gerado pelo Marp (`deck.css`), apontado pelo Founder após avaliação do `out/deck-exemplo.deck.pptx`:

- A tipografia ocupa pouco do quadro: corpo e títulos pequenos para 1280 x 720, com grande vazio superior e inferior.
- O número do slide sai deslocado para o centro-direita em vez do canto inferior esquerdo.

Fora de escopo: mudar paleta, fontes, conteúdo do template, converter o deck para PPTX editável nativo ou alterar o motor PDF.

## 2. Arquivos exatos

Ler e editar:

- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/styles/deck.css`
- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/templates/deck-exemplo.md` (só leitura, salvo necessidade de ajuste de conteúdo)
- `02_Tatico/02.1_DiretrizesEDesign/02.1.02_IdentidadeVisualEDesignSystem.md` (Seção 5.3, linha Deck, e histórico)
- `02_Tatico/02.1_DiretrizesEDesign/02.1.00_mapa.md` (histórico, se a descrição do deck mudar)
- `~/.config/opencode/skills/editorial/SKILL.md` (se a regra de deck for listada)

Gerar e revisar:

- `out/deck-exemplo.deck.pdf`, `.pptx`, `.html` via `node build.mjs deck templates/deck-exemplo.md --saida deck-exemplo`
- Capturas temporárias das 9 páginas para revisão, apagadas ao final.

## 3. Tarefas

- [x] 3.1 Diagnosticar a posição do número: o `section::after` do tema herda `padding: inherit` do estilo base do Marp, o que desloca o texto para dentro. Fixar `padding: 0`, `left: 96px`, `right: auto`, `bottom: 40px` e manter `section.abertura::after` em creme. Critério: número de cada slide no canto inferior esquerdo, alinhado à margem do título.
- [x] 3.2 Escalar a tipografia do deck para preencher o quadro 1280 x 720: corpo e listas por volta de 30 px, `h2` por volta de 68 px, `h1` acima de 100 px, tabela e citações proporcionais, com margens e espaçamentos revistos. Critério: em todas as 9 páginas o conteúdo ocupa a área útil com hierarquia clara e sem corte, estouro ou colisão.
- [x] 3.3 Corrigir respiro entre blockquote e parágrafo seguinte (hoje colados). Critério: parágrafo após citação separado por margem visível.
- [x] 3.4 Recompilar o deck e revisar as 9 capturas, ajustando o que ficar apertado ou sobrando. Critério: nenhuma página com bloco cortado, texto encostando em borda ou vazio dominante.
- [x] 3.5 Atualizar a documentação do motor (Seção 5.3, histórico, mapa e skill se aplicável). Critério: descrição do deck cita a escala tipográfica e o número no canto inferior esquerdo; datas `revisado` e histórico coerentes.
- [x] 3.6 Auditar com subagente de contexto limpo, corrigir divergências, apagar temporários, marcar 3.6 e arquivar o plano em `99_Arquivo/99.6_PlanosExecutados/` com registro em `99_Arquivo/99.00_mapa.md`. Critério: auditoria sem divergências e `_planos/` vazio.

## 4. Abordagem econômica

Agente único com edição direta de um CSS e uma compilação Marp por iteração. Não há ganho em subagente de execução nem em script Python; o único subagente é o de auditoria final, exigido pela governança.

## 5. Critério de conclusão

O `out/deck-exemplo.deck.pptx` recompilado mostra o texto ocupando o quadro com proporção de palco e o número de cada slide no canto inferior esquerdo, com a documentação do motor alinhada ao novo padrão.
