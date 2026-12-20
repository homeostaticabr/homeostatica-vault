---
tipo: plano
bloco: DemandasPontuais
responsavel: Founder (Bruno) e [NOME_DO_AGENTE]
status: concluido
resumo: "Quebra e resumo de 16 playbooks de operadores GTM para aplicação no lançamento da Homeostatica."
revisado: 19/12/2026 01:48
tags:
  - plano
  - gtm
  - playbooks
  - demandas-pontuais
---

# Plano: Playbooks de Operadores GTM

## 1. Objetivo e escopo fechado

Produzir um único documento de referência em `99_Arquivo/99.6_DemandasPontuais/` com a quebra dos 16 playbooks listados pelo Founder, cada um resumido em até 10 linhas, incluindo o que o caso ensina e como a lógica pode apoiar o lançamento da Homeostatica. O documento deve abrir com a descrição da tarefa, porque a conversa original será perdida. Não altera diretrizes vigentes, não cria campanhas e não promete resultados.

## 2. Arquivos exatos

Leitura obrigatória já cumprida:
- `01.0_mapa.md`
- `00_Nucleo/00.05_Constituicao.md`
- `00_Nucleo/00.04_Convencoes.md`
- `00_Nucleo/00.03_IndiceDePerguntas.md`
- `99_Arquivo/99.6_DemandasPontuais/99.6.00_mapa.md`
- `99_Arquivo/99.00_mapa.md`

Criação:
- `99_Arquivo/99.6_DemandasPontuais/99.6.03_PlaybooksOperadoresGTM.md`

Edição:
- `99_Arquivo/99.6_DemandasPontuais/99.6.00_mapa.md`
- `99_Arquivo/99.00_mapa.md`
- `00_Nucleo/00.03_IndiceDePerguntas.md`

Fechamento:
- mover este plano para `99_Arquivo/99.6_PlanosExecutados/`

## 3. Abordagem econômica

Pesquisa paralela com quatro subagentes de contexto isolado, cada um com 2 a 4 fontes e retorno compacto. Isso evita carregar 14 páginas longas no contexto principal. A redação, a publicação e a governança ficam em agente único. A auditoria final usa subagente com contexto limpo. Não há script em Python porque o volume é pequeno e a extração exige julgamento editorial, não transformação repetitiva de dados.

## 4. Tarefas

### Etapa 1: Pesquisa

- [x] 1.1 Confirmar os 16 casos e as URLs primárias na página Operator Playbooks do AICMOHQ Hub.
  - Conclusão: lista fechada com 16 nomes e 16 links.
- [x] 1.2 Coletar, para cada caso, de 4 a 6 pontos factuais sobre a mecânica do playbook.
  - Conclusão: todos os 16 casos com pontos-chave rastreáveis à fonte.
- [x] 1.3 Registrar limitações de fontes paywalled ou perfis sociais sem conteúdo aberto.
  - Conclusão: limitações anotadas antes da redação.

### Etapa 2: Redação

- [x] 2.1 Escrever o cabeçalho com descrição da tarefa, data, origem da lista e instrução de uso.
  - Conclusão: cabeçalho permite entender o documento sem a conversa original.
- [x] 2.2 Redigir os 16 resumos, cada um com no máximo 10 linhas, contendo caso, mecânica e aplicação à Homeostatica.
  - Conclusão: 16 blocos completos, sem repetição e sem extrapolar a fonte.
- [x] 2.3 Revisar PT-BR, ausência de travessão, ausência de claims clínicos e alinhamento com a Constituição.
  - Conclusão: nenhuma ocorrência de travessão e nenhuma promessa vedada.

### Etapa 3: Publicação e governança

- [x] 3.1 Criar `99.6.03_PlaybooksOperadoresGTM.md` com frontmatter válido.
  - Conclusão: arquivo existe, abre e segue o padrão de metadados.
- [x] 3.2 Atualizar `99.6.00_mapa.md` com o novo arquivo e o histórico.
  - Conclusão: wikilink presente e data de revisão atualizada.
- [x] 3.3 Atualizar `99.00_mapa.md` e `00.03_IndiceDePerguntas.md` com o ponteiro de consulta.
  - Conclusão: documento localizável pelos mapas e pelo índice.

### Etapa 4: Auditoria

- [x] 4.1 Acionar subagente com contexto limpo para cruzar plano, fontes e entrega.
  - Conclusão: relatório de auditoria recebido.
- [x] 4.2 Corrigir qualquer divergência apontada antes de concluir.
  - Conclusão: divergências zeradas ou justificadas.

### Etapa 5: Fechamento

- [x] 5.1 Mover este plano para `99_Arquivo/99.6_PlanosExecutados/`.
  - Conclusão: plano fora de `_planos/`.
- [x] 5.2 Registrar o plano executado em `99.00_mapa.md`.
  - Conclusão: entrada na seção 3 e no histórico.
- [x] 5.3 Remover arquivos temporários ou intermediários.
  - Conclusão: nenhum temporário restante.

## 5. Critério de conclusão

A tarefa termina quando o documento `99.6.03_PlaybooksOperadoresGTM.md` estiver publicado, indexado, auditado por subagente independente e o plano estiver arquivado.
