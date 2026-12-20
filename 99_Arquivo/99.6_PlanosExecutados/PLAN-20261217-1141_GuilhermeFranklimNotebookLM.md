# Plano: NotebookLM Guilherme Franklim (processo v2)

Data de criação: 17/12/2026 11:41
Status: em execução

## 1. Objetivo e escopo fechado

Mapear o canal `https://www.youtube.com/@franklimgui` (Guilherme Franklim) no NotebookLM seguindo a skill `youtube-mentor`: Python para descoberta e limpeza, motor do NotebookLM para gerar as escritas, agente atuando na versão final, validação e entrega, operação retomável e consumo mínimo de tokens.

Seleção: 30 vídeos mais recentes e 70 mais vistos, 100 únicos, somente vídeos longos da aba normal, sem Shorts e sem lives, mínimo de 9 minutos. Resumos em português, proibido travessão longo ou médio, nenhum texto de síntese colado no chat.

Saídas no NotebookLM: notebook do canal com fontes de vídeo, 100 sínteses menores, 10 intermediárias por lote e síntese mestra M.E.C.E.

Guardrails: pausar com janela rolante acima de 70 por cento ou semanal acima de 80 por cento. Não apagar scripts, seleção, progresso, runbook nem o plano. Ao final, arquivar este plano em `99_Arquivo/99.6_PlanosExecutados/` e registrar em `99_Arquivo/99.00_mapa.md`.

## 2. Arquivos exatos

Kit preservado em `/private/var/folders/zg/9gv_69n1431fvcxdphkgrp500000gn/T/opencode/mapa-canais-notebooklm/`:

- `descoberta.py`, `limpar_travessoes.py`, `RUNBOOK.md`, `venv/`
- `franklimgui/selected.json`, `raw_flat.jsonl`, `progresso.json`

Downloads transitórios em `~/Downloads/gemini-notebook/GuilhermeFranklim/`, removidos após a conversão em fonte.

## 3. Tarefas

### 3.1. Descoberta por Python

- [x] 1.1. Rodar `descoberta.py` com recentes 30, populares 70 e duração mínima 540.
- [x] 1.2. Conferir o resumo. Resultado: 184 vídeos na aba, 152 elegíveis, 30 recentes e 70 populares, 100 distintos. Corte de populares em 11000 visualizações, empatado com o próximo, desempate pela ordem da aba.

Critério de conclusão: `franklimgui/selected.json` com a seleção única.

### 3.2. Notebook e configuração

- [x] 2.1. Conferir autenticação, plano e uso. Pausar se a janela rolante passar de 70 por cento. Resultado: rolante em 0 por cento, semanal em 4,91 por cento.
- [x] 2.2. Criar o notebook `Guilherme Franklim | Modelo Mental e Empreendedorismo` se não existir e configurar o chat com neutralidade, base somente na fala, citação por título, respostas em português e proibição de travessão.

Critério de conclusão: notebook sem duplicidade e chat configurado.

### 3.3. Ingestão dos vídeos

- [x] 3.1. Adicionar as URLs em programas de 20 que só incluem URLs ausentes, em lotes de 10 por chamada.
- [x] 3.2. Registrar falhas e substituir somente falhas concretas pelo próximo elegível do mesmo grupo. Resultado: nenhuma falha de ingestão.
- [x] 3.3. Verificar indexação antes das sínteses: sinalizar fontes suspeitas e medir conteúdo das sinalizadas, substituindo as não indexadas pela reserva seguinte com conteúdo acima de 5000 caracteres. Resultado: R16 reindexou após reingestão (10918 caracteres); R19 e P42 não reindexaram e foram substituídos por ChTrFedFha0 (11117 caracteres) e 8nZ3GTB8g2c (24033 caracteres).

Critério de conclusão: contagem de fontes de vídeo igual à seleção, sem duplicados e sem não indexadas.

### 3.4. Sínteses menores pelo chat do NotebookLM

- [x] 4.1. Gerar síntese por vídeo com consulta restrita à fonte e template enxuto de 9 seções, alvo de 350 a 500 palavras, proibido travessão.
- [x] 4.2. Persistir como nota `Resumo NN` e fonte textual `Síntese NN`, devolvendo somente métricas.
- [x] 4.3. Processar em programas de 10 vídeos, retomáveis, com conferência de cota entre programas. Resultado: 100 sínteses persistidas, zero travessões, janela rolante em 3,01 por cento ao final.

Critério de conclusão: uma síntese menor persistida por vídeo selecionado.

### 3.5. Sínteses intermediárias pelo Studio

- [x] 5.1. Disparar os 10 relatórios de Studio em um único programa, um por lote de 10 sínteses menores.
- [x] 5.2. Acompanhar o status até concluir ou falhar. Resultado: 10 de 10 concluídos.
- [x] 5.3. Baixar os concluídos, limpar travessões por script, adicionar como fontes `Intermediária NN` e remover os downloads transitórios. Resultado: travessões zerados nos 10 lotes e downloads removidos.

Critério de conclusão: 10 fontes intermediárias rastreáveis aos lotes.

### 3.6. Síntese mestra M.E.C.E.

- [x] 6.1. Gerar uma única mestra pelo chat restrita às 10 intermediárias, com taxonomia M.E.C.E., cobertura dos 10 lotes, evolução populares e recentes, contradições, transversais e lacunas, zero travessões após limpeza. Resultado: 6969 palavras, zero travessões e cobertura confirmada dos 10 lotes.
- [x] 6.2. Persistir como nota `Síntese Mestra MECE | Guilherme Franklim` e fonte textual homônima.

Critério de conclusão: mestra salva com cobertura declarada dos 10 lotes.

### 3.7. Validação

- [x] 7.1. Conferir contagens finais. Resultado: 212 itens detectados incluindo o próprio notebook, 211 fontes, sendo 100 sínteses menores, 10 intermediárias e 1 mestra, e 101 notas.
- [x] 7.2. Rodar os quatro testes de uso da mestra, devolvendo somente métricas. Resultado: 4 de 4 aprovados.

Critério de conclusão: contagens íntegras e testes aprovados.

### 3.8. Auditoria, preservação e entrega

- [x] 8.1. Auditar com subagente de contexto limpo somente por contagens, títulos e status. Resultado: sem divergências de entrega, com uma pendência de registro corrigida nas tarefas 6.1, 6.2, 7.1 e 7.2.
- [x] 8.2. Atualizar o `RUNBOOK.md` com a execução deste canal e o `franklimgui/progresso.json` com o resumo final.
- [x] 8.3. Arquivar este plano em `99_Arquivo/99.6_PlanosExecutados/`, registrar em `99_Arquivo/99.00_mapa.md` e atualizar o campo `revisado` do mapa.
- [x] 8.4. Entregar no chat somente título do notebook, contagens, onde ler no NotebookLM, caminho do kit preservado e divergências.
