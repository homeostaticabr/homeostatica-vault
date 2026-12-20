# Plano: NotebookLM Alfredo Soares (processo v2)

Data de criação: 16/12/2026 23:53
Status: em execução

## 1. Objetivo e escopo fechado

Repetir o processo do canal Bruno Faggion no canal `https://www.youtube.com/@canaldoalfredosoares/`, com os aprendizados da primeira execução: Python para descoberta e limpeza, motor do NotebookLM para gerar as escritas, agente atuando somente na versão final, na validação e na entrega, operação retomável e consumo mínimo de tokens e de cota.

Seleção alvo, idêntica à primeira execução: 30 vídeos mais recentes e 70 mais vistos, sem repetição, somente vídeos longos da aba normal, sem Shorts e sem lives, com pelo menos 9 minutos. Se o canal tiver menos elegíveis que 100, selecionar todos os elegíveis únicos e registrar a divergência.

Saídas no NotebookLM: notebook do canal com as fontes de vídeo, sínteses menores por vídeo, 10 sínteses intermediárias por lote e síntese mestra M.E.C.E. orientadora. Nenhum texto de síntese será colado no chat.

## 2. Aprendizados incorporados do processamento anterior

1. O formato Relatório de Briefing do Studio impõe estrutura própria e não segue seções por vídeo. Por isso as sínteses menores continuam sendo geradas pelo chat do NotebookLM, que segue o template, mas agora embutidas em programas em lote no Code Mode: cada programa verifica o que já existe, pula itens concluídos, gera, salva dentro do NotebookLM e devolve somente métricas ao agente.
2. As sínteses intermediárias seguem como relatórios de Studio por lote, disparados em um único programa para todos os lotes, com acompanhamento de status e conversão dos concluídos em fontes. Travessões residualmente gerados pelo Studio são limpos por script Python determinístico antes da conversão, sem leitura humana ou do agente.
3. A síntese mestra é a versão final e concentra a atuação do agente: prompt estruturado M.E.C.E., limpeza determinística, salvamento como nota e fonte, e testes de uso. É uma única consulta de chat, não cem.
4. Operações retomáveis por contagem real: todo programa de lote confere títulos e URLs já presentes no notebook antes de agir, para retomada após queda de energia ou estouro de cota sem duplicar.
5. Guardrail de cota: conferir o uso antes de cada etapa. Pausar e reportar se a janela rolante passar de 70 por cento ou se a semanal passar de 80 por cento. Alvo das sínteses menores reduzido para 350 a 500 palavras para baratear geração.
6. Arquivos preservados: ao contrário da execução anterior, nada será apagado ao final. Scripts reutilizáveis, seleção, progresso e este plano permanecem para mapear outros canais.

## 3. Arquivos exatos

Leitura obrigatória já feita na sessão anterior do mesmo workspace: `01.0_mapa.md`, `00_Nucleo/00.05_Constituicao.md`, `00_Nucleo/00.04_Convencoes.md`, `00_Nucleo/00.03_IndiceDePerguntas.md`, `00_Nucleo/00.02_Agentes.md`.

Preservados em `/private/var/folders/zg/9gv_69n1431fvcxdphkgrp500000gn/T/opencode/mapa-canais-notebooklm/`:

- `descoberta.py` (genérico por canal)
- `limpar_travessoes.py` (genérico)
- `venv/` do `yt-dlp`
- `alfredo-soares/selected.json`, `raw_flat.jsonl`, `progresso.json`
- `RUNBOOK.md` ao final, com o método reutilizável para outros canais

Criação nesta execução:

- Este plano em `_planos/PLAN-20261216-2353_AlfredoSoaresNotebookLM.md` (preservado ao final por instrução expressa do Founder, sem arquivamento nem exclusão)
- Notebook externo `Alfredo Soares | Modelo Mental e Empreendedorismo` no NotebookLM
- Downloads temporários de relatórios em `~/Downloads/gemini-notebook/AlfredoSoares/`, removidos lote a lote após a conversão em fonte, por serem cópias transitórias e não os arquivos de trabalho preservados

Nenhum arquivo temático do cofre será editado, além deste plano.

## 4. Tarefas

### 4.1. Descoberta por Python

- [x] 1.1. Preparar `yt-dlp` no ambiente preservado e rodar `descoberta.py` para o canal.
- [x] 1.2. Conferir o resumo: total na aba, elegíveis com pelo menos 9 minutos, selecionados recentes e populares, distintos e corte de populares. Resultado: 127 elegíveis, 30 recentes e 70 populares, 100 distintos.

Critério de conclusão: `alfredo-soares/selected.json` com a seleção única ou divergência registrada de elegíveis insuficientes.

### 4.2. Notebook e configuração

- [x] 2.1. Conferir autenticação, plano e uso. Pausar se a janela rolante passar de 70 por cento. Resultado: janela rolante em 6,95 por cento na retomada.
- [x] 2.2. Criar o notebook do canal se não existir e configurar o chat com neutralidade, base somente na fala, citação por título e proibição de travessão.

Critério de conclusão: notebook vazio ou retomado sem duplicidade, chat configurado.

### 4.3. Ingestão dos vídeos

- [x] 3.1. Adicionar as URLs dos selecionados em programas em lote que primeiro leem as fontes existentes e só adicionam URLs ausentes, em lotes de 10 por chamada de fonte.
- [x] 3.2. Registrar falhas por lote e substituir somente falhas concretas pelo próximo elegível do mesmo grupo, se houver reserva. Resultado: nenhuma falha e nenhuma substituição.

Critério de conclusão: contagem de fontes de vídeo igual à seleção, sem duplicados.

### 4.4. Sínteses menores pelo chat do NotebookLM

- [x] 4.1. Para cada vídeo, gerar a síntese com consulta restrita àquela fonte e template enxuto: tese central, problema, framework, mecânica prática, exemplos e números, alertas e limites, frase literal, termos recorrentes e temas livres. Alvo de 350 a 500 palavras, proibido travessão longo ou médio.
- [x] 4.2. Persistir cada resposta dentro do mesmo programa como nota `Resumo NN` e fonte textual `Síntese NN`, devolvendo ao agente somente rótulo, caracteres, contagem de travessões e status.
- [x] 4.3. Processar em programas de 10 vídeos, retomáveis por conferência de títulos existentes, com conferência de cota entre programas. Resultado: 100 sínteses persistidas, janela rolante em 32,1 por cento ao final.

Critério de conclusão: uma síntese menor persistida por vídeo selecionado.

### 4.5. Sínteses intermediárias pelo Studio

- [x] 5.1. Disparar em um único programa os 10 relatórios de Studio, um por lote de 10 sínteses menores, com prompt de lote, proibição de travessão, preservação de rótulos e alvo enxuto.
- [x] 5.2. Acompanhar o status dos artefatos até concluir ou falhar, sem receber texto. Resultado: 10 de 10 concluídos.
- [x] 5.3. Baixar os concluídos, limpar travessões com `limpar_travessoes.py`, adicionar como fontes `Intermediária NN` e remover os downloads transitórios. Resultado: travessões zerados por script em todos os lotes e downloads removidos.

Critério de conclusão: 10 fontes intermediárias rastreáveis aos lotes.

### 4.6. Síntese mestra M.E.C.E. (versão final)

- [x] 6.1. Gerar uma única síntese mestra pelo chat do NotebookLM restrita às 10 intermediárias, com taxonomia M.E.C.E., subcategorias, cobertura dos 10 lotes, evolução populares e recentes, contradições, transversais e lacunas, alvo de 3000 a 4000 palavras e zero travessões após limpeza determinística interna ao programa. Resultado: 6531 palavras, zero travessões, cobertura com menções às 10 intermediárias.
- [x] 6.2. Persistir como nota `Síntese Mestra MECE | Alfredo Soares` e fonte textual homônima.

Critério de conclusão: mestra salva com cobertura declarada dos 10 lotes.

### 4.7. Validação

- [x] 7.1. Conferir contagens finais de vídeos, sínteses menores, intermediárias e mestra. Resultado: 212 itens detectados incluindo o próprio notebook, 100 sínteses menores, 10 intermediárias, mestra presente como fonte e como nota, 101 notas no total.
- [x] 7.2. Rodar testes de uso restritos à mestra: frameworks, exemplo com rótulo, evolução e ausência de afirmação inexistente, usando o campo de resposta correto e devolvendo somente métricas. Resultado: 4 de 4 aprovados.

Critério de conclusão: contagens íntegras e testes aprovados.

### 4.8. Auditoria, preservação e entrega

- [x] 8.1. Auditar com subagente de contexto limpo somente por contagens, títulos e status, sem conteúdo. Resultado: sem divergências.
- [x] 8.2. Escrever o `RUNBOOK.md` preservado com método, comandos e guardrails para repetir em outros canais.
- [x] 8.3. NÃO apagar scripts, seleção, progresso nem este plano. Conferir que só os downloads transitórios sumiram. Resultado: kit preservado conferido e downloads transitórios zerados.
- [x] 8.4. Entregar no chat somente título do notebook, contagens, onde ler no NotebookLM, caminho dos arquivos preservados e divergências.

Critério de conclusão: mapeamento utilizável por conversa, com o kit preservado para o próximo canal.
