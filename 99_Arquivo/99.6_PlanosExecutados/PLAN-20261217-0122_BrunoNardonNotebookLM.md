# Plano: NotebookLM Bruno Nardon (processo v2)

Data de criação: 17/12/2026 01:22
Status: em execução

## 1. Objetivo e escopo fechado

Repetir o processo v2 no canal `https://www.youtube.com/channel/UCUfjqJW3A_xkdsHo1IgUzYw` (Bruno Nardon): Python para descoberta e limpeza, motor do NotebookLM para gerar as escritas, agente atuando somente na versão final, na validação e na entrega, operação retomável, consumo mínimo de tokens e sem apagar os arquivos ao final.

Seleção alvo: 30 vídeos mais recentes e 70 mais vistos, sem repetição, somente vídeos longos da aba normal, sem Shorts e sem lives, com pelo menos 9 minutos. Se houver menos elegíveis, selecionar todos os únicos e registrar a divergência.

Saídas no NotebookLM: notebook do canal com fontes de vídeo, sínteses menores por vídeo, 10 intermediárias por lote e síntese mestra M.E.C.E. orientadora. Nenhum texto de síntese será colado no chat. Resumos em português, mesmo quando a fala do vídeo for em outro idioma.

## 2. Guardrails de cota e preservação

1. Conferir o uso antes de cada etapa. Pausar se a janela rolante passar de 70 por cento ou a semanal de 80 por cento.
2. Programas em lote retomáveis: conferem títulos e URLs existentes antes de agir e devolvem somente métricas ao agente.
3. Proibido travessão longo ou médio em qualquer texto gerado; limpeza determinística por script antes da conversão em fonte.
4. Não apagar scripts, seleção, progresso, runbook nem este plano ao final. Apagar somente downloads transitórios de relatórios já convertidos em fonte.
5. Exceção pontual desta execução, a pedido do Founder: excluir desta análise vídeos já mapeados no notebook do canal Alfredo Soares em razão de colaborações publicadas nos dois canais. Checagem feita por ID do vídeo em todos os 171 elegíveis e por título normalizado entre as seleções, além de candidatos por duração e tema: zero duplicidades demonstráveis, seleção inalterada. Esta regra é excepcional e não deve ser registrada como regra geral no kit nem no runbook.

## 3. Arquivos exatos

Kit preservado em `/private/var/folders/zg/9gv_69n1431fvcxdphkgrp500000gn/T/opencode/mapa-canais-notebooklm/`:

- `descoberta.py`, `limpar_travessoes.py`, `RUNBOOK.md`, `venv/`
- `bruno-nardon/selected.json`, `raw_flat.jsonl`, `progresso.json`

Criação nesta execução:

- Este plano em `_planos/PLAN-20261217-0122_BrunoNardonNotebookLM.md` (preservado ao final)
- Notebook externo `Bruno Nardon | Modelo Mental e Empreendedorismo` no NotebookLM
- Downloads transitórios em `~/Downloads/gemini-notebook/BrunoNardon/`, removidos após a conversão

Nenhum arquivo temático do cofre será editado, além deste plano e da atualização do runbook preservado ao final.

## 4. Tarefas

### 4.1. Descoberta por Python

- [x] 1.1. Rodar `descoberta.py` para o canal com recentes 30, populares 70, duração mínima 540.
- [x] 1.2. Conferir o resumo. Resultado: 175 vídeos na aba, 171 elegíveis, 30 recentes e 70 populares, 100 distintos, corte de populares em 5400 visualizações contra 5183 do próximo.

Critério de conclusão: `bruno-nardon/selected.json` com a seleção única.

### 4.2. Notebook e configuração

- [x] 2.1. Conferir autenticação, plano e uso. Pausar se a janela rolante passar de 70 por cento. Resultado: janela rolante em 38,17 por cento, abaixo do guardrail.
- [x] 2.2. Criar o notebook do canal se não existir e configurar o chat com neutralidade, base somente na fala, citação por título, respostas em português e proibição de travessão.

Critério de conclusão: notebook sem duplicidade e chat configurado.

### 4.3. Ingestão dos vídeos

- [x] 3.1. Adicionar as URLs em programas em lote que só incluem URLs ausentes, em lotes de 10 por chamada.
- [x] 3.2. Registrar falhas e substituir somente falhas concretas pelo próximo elegível do mesmo grupo, se houver reserva. Resultado: nenhuma duplicidade demonstrável com o canal Alfredo Soares na checagem excepcional do item 2.5. Os vídeos originais de P08 e P09 não foram indexados pelo NotebookLM, mesmo após reingestão individual, e foram substituídos pelas reservas populares seguintes, com transcrições completas conferidas.

Critério de conclusão: contagem de fontes de vídeo igual à seleção, sem duplicados.

### 4.4. Sínteses menores pelo chat do NotebookLM

- [x] 4.1. Para cada vídeo, gerar a síntese com consulta restrita àquela fonte e template enxuto: tese central, problema, framework, mecânica prática, exemplos e números, alertas e limites, frase literal, termos recorrentes e temas livres. Alvo de 350 a 500 palavras, proibido travessão.
- [x] 4.2. Persistir dentro do mesmo programa como nota `Resumo NN` e fonte textual `Síntese NN`, devolvendo ao agente somente rótulo, palavras, travessões e status.
- [x] 4.3. Processar em programas de 10 vídeos, retomáveis, com conferência de cota entre programas. Resultado: 100 sínteses persistidas, com três substituições por falta de indexação da fonte original, sempre pela reserva popular seguinte.

Critério de conclusão: uma síntese menor persistida por vídeo selecionado.

### 4.5. Sínteses intermediárias pelo Studio

- [x] 5.1. Disparar em um único programa os 10 relatórios de Studio, um por lote de 10 sínteses menores, com prompt de lote e proibição de travessão.
- [x] 5.2. Acompanhar o status até concluir ou falhar, sem receber texto. Resultado: 10 de 10 concluídos.
- [x] 5.3. Baixar os concluídos, limpar travessões com `limpar_travessoes.py`, adicionar como fontes `Intermediária NN` e remover os downloads transitórios. Resultado: travessões zerados por script nos 10 lotes.

Critério de conclusão: 10 fontes intermediárias rastreáveis aos lotes.

### 4.6. Síntese mestra M.E.C.E. (versão final)

- [x] 6.1. Gerar uma única síntese mestra pelo chat do NotebookLM restrita às 10 intermediárias, com taxonomia M.E.C.E., subcategorias, cobertura dos 10 lotes, evolução populares e recentes, contradições, transversais e lacunas, alvo de 3000 a 4000 palavras e zero travessões após limpeza determinística. Resultado: 3994 palavras geradas, zero travessões e tabela de cobertura dos 10 lotes presente.
- [x] 6.2. Persistir como nota `Síntese Mestra MECE | Bruno Nardon` e fonte textual homônima.

Critério de conclusão: mestra salva com cobertura declarada dos 10 lotes.

### 4.7. Validação

- [x] 7.1. Conferir contagens finais de vídeos, sínteses menores, intermediárias e mestra. Resultado: 212 itens detectados incluindo o próprio notebook, 100 sínteses menores, 10 intermediárias, mestra presente como fonte e como nota, 101 notas no total.
- [x] 7.2. Rodar testes de uso restritos à mestra: frameworks, exemplo com rótulo, evolução e ausência de afirmação inexistente, usando o campo de resposta correto e devolvendo somente métricas. Resultado: 4 de 4 aprovados.

Critério de conclusão: contagens íntegras e testes aprovados.

### 4.8. Auditoria, preservação e entrega

- [x] 8.1. Auditar com subagente de contexto limpo somente por contagens, títulos e status, sem conteúdo. Resultado: sem divergências.
- [x] 8.2. Atualizar o `RUNBOOK.md` preservado com a execução deste canal, sem registrar a regra excepcional do item 2.5, e NÃO apagar scripts, seleção, progresso nem este plano.
- [x] 8.3. Conferir que só os downloads transitórios sumiram. Resultado: kit preservado conferido e downloads transitórios zerados.
- [x] 8.4. Entregar no chat somente título do notebook, contagens, onde ler no NotebookLM, caminho dos arquivos preservados e divergências.

Critério de conclusão: mapeamento utilizável por conversa, com o kit preservado para o próximo canal.
