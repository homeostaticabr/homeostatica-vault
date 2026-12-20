# PLAN 20261216-0950: PPTX editável gerado a partir do deck 16:9

## 1. Objetivo e escopo fechado

Fazer o comando `node build.mjs deck` gerar PPTX com elementos nativos editáveis (caixas de texto, tabelas, formas e linhas) no lugar do PPTX de imagens do Marp. O PDF e o HTML seguem iguais. O PPTX de imagem vira opção explícita `--imagem`, salvo como `out/<nome>.deck-imagem.pptx`.

Fora de escopo: alterar o tema visual aprovado, mudar o comando `build.mjs pptx` (Pandoc, para documentos) ou instalar LibreOffice.

## 2. Arquivos exatos

Criar:

- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/lib/deck-pptx.mjs`: converte o deck em PPTX nativo editável.
- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/templates/deck-editavel.md` (opcional, só se precisar de amostra própria; preferir reaproveitar `deck-exemplo.md`).

Editar:

- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/build.mjs`: ligar o novo gerador ao comando `deck` e aceitar `--imagem`.
- `02_Tatico/02.1_DiretrizesEDesign/ativos/editorial/package.json` e `package-lock.json`: dependência `pptxgenjs`.
- `02_Tatico/02.1_DiretrizesEDesign/02.1.02_IdentidadeVisualEDesignSystem.md` (Seção 5.3, linha do Deck, e histórico).
- `02_Tatico/02.1_DiretrizesEDesign/02.1.00_mapa.md` (histórico).
- `~/.config/opencode/skills/editorial/SKILL.md` (comandos e regra de PPTX editável).
- `00_Nucleo/00.08_RegistroDeDecisoesADR.md` (ADR-008, nota de que o PPTX do deck passa a ser nativo editável via pptxgenjs, mantendo Pandoc no `pptx` de documentos; avaliar se é alteração de decisão ou refinamento).

Gerar e revisar:

- `out/deck-exemplo.deck.pptx` editável, `out/deck-exemplo.deck.pdf` e `out/deck-exemplo.deck.html`.
- Capturas temporárias via Quick Look de cada slide para revisão, apagadas ao final.

## 3. Tarefas

- [x] 3.1 Instalar `pptxgenjs` e conferir a API de texto, tabela, forma e imagem.
- [x] 3.2 Renderizar o deck com `@marp-team/marp-core` e medir no Chrome cada seção e elemento: posição, tamanho, fonte, cor, fundo, fio dourado, paginação, colunas, citação, lista e tabela.
- [x] 3.3 Montar o PPTX nativo: fundo e fios como formas, títulos e parágrafos como caixas de texto, negrito em runs, listas com marcador, citação com bloco e fio, colunas com dois blocos e dois fios, tabela nativa do PowerPoint e número do slide em caixa de texto no canto inferior esquerdo.
- [x] 3.4 Ligar o gerador ao comando `deck`; manter `--imagem` para o PPTX de imagem do Marp. Critério: `node build.mjs deck templates/deck-exemplo.md --saida deck-exemplo` gera PDF, HTML e PPTX editável com 9 slides.
- [x] 3.5 Validar: PPTX sem imagens de slide em `ppt/media`, texto presente em `ppt/slides/slideN.xml`, tabela como `a:tbl` nativa, arquivo abre sem erro (`unzip -t`) e capturas dos 9 slides conferem com o PDF.
- [x] 3.6 Atualizar documentação (skill, 02.1.02, mapa e ADR se couber). Critério: descrição do deck cita PPTX nativo editável e o fallback `--imagem`; datas coerentes.
- [x] 3.7 Auditar com subagente de contexto limpo, corrigir divergências, apagar temporários, marcar 3.7 e arquivar em `99_Arquivo/99.6_PlanosExecutados/` com registro em `99_Arquivo/99.00_mapa.md`. Critério: auditoria sem divergências e `_planos/` vazio.

Nota de execução: a medição da tarefa 3.2 usa o HTML gerado pelo Marp CLI (`out/<nome>.deck.html`), sem importar `@marp-team/marp-core` diretamente.

## 4. Abordagem econômica

Agente único em Node. Reaproveita `@marp-team/marp-core` e o Chrome do motor para medir o layout real, sem reimplementar CSS em coordenadas fixas. A única dependência nova é `pptxgenjs`, já usada pelo próprio Marp CLI para PPTX de imagem. Não vale instalar LibreOffice para o modo experimental do Marp, pesado e sem garantia de fidelidade.

## 5. Critério de conclusão

`out/deck-exemplo.deck.pptx` abre no PowerPoint com cada texto, tabela e forma selecionável e editável, mantendo a composição visual do PDF de referência em todos os 9 slides.
