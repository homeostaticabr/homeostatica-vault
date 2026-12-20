# Plano: NotebookLM Bruno Faggion

Data de criação: 16/12/2026 14:45
Status: concluído em 16/12/2026

## 1. Objetivo e escopo fechado

Criar um notebook no NotebookLM com 100 vídeos longos do canal `https://www.youtube.com/@bruno_faggion`: 30 mais recentes e 70 mais vistos, sem repetição, todos com pelo menos 9 minutos. Gerar uma síntese menor para cada vídeo, salvar essas sínteses no NotebookLM sem despejá-las no chat, e gerar a síntese mestra somente a partir das sínteses menores, organizada por categorias M.E.C.E. com subcategorias.

Fora de escopo nesta fase: catálogo local de resumos na Fase 2, aplicação aos projetos do Founder, uso de imagem, slides ou quadros dos vídeos.

## 2. Premissas travadas pelo Founder

1. Somente vídeos longos da aba normal de vídeos. Excluir Shorts e lives.
2. Duração mínima de 9 minutos por vídeo.
3. Seleção de 30 recentes mais 70 mais vistos, total de 100 vídeos únicos.
4. Deduplicação: recentes primeiro; mais vistos excluem os recentes e descem a lista até completar 70 únicos.
5. Extração neutra quanto aos projetos do Founder.
6. Conteúdo baseado somente na fala transcrita.
7. Resumos não serão colados no chat. O chat recebe somente contagens, status e o endereço de leitura no NotebookLM.
8. A síntese mestra nasce das sínteses menores, não diretamente das 100 transcrições.
9. A síntese mestra usa taxonomia M.E.C.E.: categorias principais mutuamente exclusivas e coletivamente exaustivas, com subcategorias dentro de cada categoria.
10. Proibido usar travessão longo ou travessão médio em qualquer síntese gerada. Usar vírgula, ponto, dois-pontos, parênteses ou frases curtas.
11. Funil hierárquico com orçamento de tamanho: síntese menor por vídeo para consulta pontual, síntese intermediária por lote para compressão, e síntese mestra curta e densa como norte consultável em conversa com agentes. As camadas inferiores permanecem no NotebookLM para aprofundamento sob demanda, sem serem carregadas por inteiro no contexto habitual.
12. A partir da retomada após o estouro da cota rolante, as sínteses intermediárias restantes e a síntese mestra serão geradas pelo próprio NotebookLM como relatórios de Studio (Studio Reports). O agente se limita a disparar cada geração com as fontes do lote, acompanhar o status, registrar títulos e IDs e converter o artefato concluído em fonte textual do nível seguinte, sem redigir os textos e sem recebê-los no contexto do chat.

## 3. Abordagem mais econômica em tokens

Escolhido: script Python local mais agente único coordenando o NotebookLM, com processamento intermediário dentro do Code Mode.

Justificativa:

1. O script roda fora do modelo e devolve somente contagens e a seleção final.
2. O NotebookLM lê e indexa as transcrições do lado dele.
3. As sínteses menores são geradas por consulta restrita a um vídeo por vez e persistidas dentro do NotebookLM na mesma operação, retornando ao chat apenas status e contagem.
4. As sínteses intermediárias restantes e a síntese mestra são geradas como artefatos de Studio pelo motor do NotebookLM, a partir somente do corpus hierárquico do nível anterior. O agente dispara, acompanha o status e registra IDs, sem que o texto gerado retorne ao contexto.
5. A síntese mestra consulta somente o corpus de sínteses intermediárias, o que reduz entrada bruta e melhora a qualidade hierárquica.
5. Subagente por vídeo foi rejeitado porque multiplicaria contexto, chamadas e custo sem necessidade.

## 4. Arquivos exatos

Leitura obrigatória já feita nesta sessão:

- `01.0_mapa.md`
- `00_Nucleo/00.05_Constituicao.md`
- `00_Nucleo/00.04_Convencoes.md`
- `00_Nucleo/00.03_IndiceDePerguntas.md`
- `00_Nucleo/00.02_Agentes.md`

Criação e edição nesta fase:

- `_planos/PLAN-20261216-1445_BrunoFaggionNotebookLM.md` (este arquivo)
- Notebook externo no NotebookLM criado para o canal
- Artefatos temporários fora do cofre em `/private/var/folders/zg/9gv_69n1431fvcxdphkgrp500000gn/T/opencode/bruno-faggion-nlm/`, a apagar após a auditoria final
- Downloads temporários de relatórios de Studio em `~/Downloads/gemini-notebook/BrunoFaggion/`, usados somente para converter cada artefato concluído em fonte textual do nível seguinte e apagados logo após essa conversão

Nenhum arquivo temático do cofre será editado na Fase 1.

## 5. Tarefas

### 5.1. Preparação e descoberta

- [x] 1.1. Preparar `yt-dlp` em ambiente virtual isolado com Python 3.12.
- [x] 1.2. Coletar metadados da aba `/videos`: ID, título, URL, duração, visualizações e posição na lista.
- [x] 1.3. Enriquecer somente candidatos com duração ou visualização ausente, por extração completa local, sem transcrições no chat. Resultado: nenhum candidato precisou de enriquecimento.
- [x] 1.4. Aplicar o filtro: vídeo da aba normal, não live, duração maior ou igual a 540 segundos.
- [x] 1.5. Selecionar 30 recentes elegíveis pela ordem da aba e 70 mais vistos elegíveis por visualizações, excluindo os recentes.
- [x] 1.6. Salvar a seleção somente no diretório temporário e reportar no chat apenas contagens por grupo.

Critério de conclusão: seleção temporária com 100 IDs distintos, 30 recentes e 70 mais vistos, todos com pelo menos 9 minutos.

### 5.2. Notebook e vídeo piloto

- [x] 2.1. Verificar autenticação, plano e uso do NotebookLM, e verificar se já existe notebook com o título alvo para não duplicar. Resultado: autenticação configurada, plano Pro, uso em 0 por cento.
- [x] 2.2. Criar o notebook `Bruno Faggion | Modelo Mental e Empreendedorismo`, se ainda não existir.
- [x] 2.3. Configurar o chat do notebook para respostas em português, baseadas somente nas fontes faladas, com citação do título do vídeo e vedação a afirmações visuais não sustentadas pela fala.
- [x] 2.4. Ingerir o piloto, definido como o vídeo mais visto elegível, e aguardar a indexação.
- [x] 2.5. Gerar a síntese piloto com o template da seção 6, restrita ao vídeo piloto, e persistir a resposta dentro do NotebookLM como nota de leitura e como fonte textual de síntese, retornando ao chat somente status.
- [x] 2.6. Apontar ao Founder onde ler a síntese piloto no NotebookLM e aguardar aprovação ou ajuste do template antes das sínteses em massa. Resultado: template aprovado pelo Founder em 16/12/2026, com o acréscimo da proibição de travessão longo nas próximas gerações.

Critério de conclusão: piloto ingerido, síntese piloto salva no notebook e leitura já apontada, sem texto da síntese no chat.

### 5.3. Ingestão completa dos 100 vídeos

- [x] 3.1. Adicionar as URLs restantes em lotes pequenos, com espera de indexação por lote.
- [x] 3.2. Conferir por lote se houve falha de legenda, idade menor que 72 horas ou outro bloqueio do NotebookLM. Resultado: nenhuma falha.
- [x] 3.3. Substituir cada falha pelo próximo elegível do mesmo grupo, mantendo 30 recentes e 70 mais vistos. Resultado: nenhuma substituição necessária.
- [x] 3.4. Registrar substituições somente no diretório temporário.
- [x] 3.5. Conferir a contagem final de fontes de vídeo dentro do NotebookLM. Resultado: 100 vídeos, 30 recentes e 70 mais vistos.

Critério de conclusão: 100 fontes de vídeo distintas no notebook, 30 recentes e 70 mais vistos, sem Shorts.

### 5.4. Sínteses menores dos 100 vídeos

- [x] 4.1. Para cada vídeo, gerar a síntese com o template da seção 6, com consulta restrita àquela fonte.
- [x] 4.2. Persistir cada síntese dentro do NotebookLM como nota legível do vídeo e como fonte textual própria, assim o corpus de sínteses fica separado do corpus de transcrições.
- [x] 4.3. Processar em lotes pequenos sequenciais, com registro temporário de progresso entre lotes para permitir retomada sem repetir chamadas.
- [x] 4.4. Em caso de falha de uma síntese, repetir somente aquela chamada após ajuste de tempo limite, sem reiniciar o lote inteiro. Resultado: retomada após queda de energia refeita a partir da contagem real do notebook, com correção pontual de P40 e P41.

Critério de conclusão: 100 sínteses menores persistidas no NotebookLM, uma por vídeo, com títulos padronizados que permitam localizar cada resumo.

### 5.5. Sínteses intermediárias por lote

- [x] 5.1. Agrupar as 100 sínteses menores em 10 lotes de 10.
- [x] 5.2. Lotes 01 a 03 já gerados e persistidos como notas e fontes textuais próprias antes da retomada. Não regenerar esses três lotes.
- [x] 5.3. Para os lotes 04 a 10, gerar a síntese intermediária como relatório de Studio do próprio NotebookLM, com `source_ids` restritos às 10 sínteses menores do lote e com prompt de lote contendo: uso exclusivo dessas fontes, proibição de travessão longo ou médio, alvo de 1000 a 1300 palavras, preservação de título e rótulo de origem, frameworks, mecânicas, exemplos, números, alertas e ideias únicas. O agente apenas dispara a geração, consulta o status até concluir ou falhar e registra título, ID do artefato e status, sem receber o texto no contexto. Resultado: lotes 04 a 10 disparados e concluídos no Studio, sem falhas.
- [x] 5.4. Para cada relatório de Studio concluído, baixar o arquivo para a pasta temporária de downloads, adicionar esse arquivo como fonte textual `Intermediária NN` do lote no mesmo notebook, retornando ao chat somente ID e status, e apagar o arquivo baixado após a conversão.
- [x] 5.5. Se um lote de Studio falhar, registrar a falha e repetir somente aquele lote, sem tocar nos lotes concluídos. Resultado: nenhuma repetição necessária.

Critério de conclusão: 10 sínteses intermediárias no notebook, sendo 3 já salvas como notas e fontes e 7 geradas como artefatos de Studio com fonte textual correspondente, cada uma rastreável às sínteses menores e aos vídeos de origem, com nenhum texto intermediário tendo passado pelo contexto do agente.

### 5.6. Síntese mestra M.E.C.E. a partir das sínteses menores

- [x] 6.1. Gerar a taxonomia M.E.C.E. e a síntese mestra pelo motor de chat do NotebookLM, com `source_ids` restritos somente às 10 sínteses intermediárias, com uma categoria primária por ideia e subcategorias dentro de cada categoria. O agente apenas formula a consulta estruturada, persiste a resposta dentro do NotebookLM e registra somente métricas de validação, sem receber o texto no contexto. Registro da retomada: um relatório de Studio também foi gerado a partir das intermediárias e ficará no painel Studio como briefing complementar, mas seu formato genérico não substitui esta síntese mestra M.E.C.E.
- [x] 6.2. O prompt da síntese mestra deve exigir: tese de cada categoria, frameworks do autor, mecânicas práticas, exemplos repetidos, alertas e limites, frequência relativa entre os lotes e vídeos representativos por título. Alvo de 3000 a 4000 palavras, densa e consultável como base de conversa, sem travessão longo ou médio. Resultado: 7171 palavras geradas, acima do alvo, com zero travessões após limpeza determinística local.
- [x] 6.3. O prompt deve exigir seções analíticas separadas da taxonomia para evolução entre mais vistos antigos e recentes, contradições, temas transversais por referência cruzada e lacunas, sem criar categorias sobrepostas.
- [x] 6.4. O prompt deve exigir cobertura completa: cada síntese intermediária representada em uma categoria primária, com tabela de cobertura dos 10 lotes e sem resíduo sem destino ao final. Resultado: as 10 intermediárias aparecem na cobertura gerada.
- [x] 6.5. Persistir a síntese mestra concluída como nota principal do notebook e como fonte textual `Síntese Mestra MECE` para consulta posterior.

Critério de conclusão: síntese mestra M.E.C.E. salva como nota e fonte textual no NotebookLM, construída hierarquicamente a partir das 10 sínteses intermediárias e com cobertura declarada dos 10 lotes. O relatório de Studio gerado na retomada permanece como briefing complementar, sem substituir este critério.

### 5.7. Validação

- [x] 7.1. Conferir contagens finais: 100 vídeos, 100 sínteses menores e 10 sínteses intermediárias. Resultado: 100 vídeos, 100 fontes de síntese menor, 10 fontes intermediárias e 1 fonte mestra, total de 211 fontes, além de 104 notas.
- [x] 7.2. Testar perguntas neutras de recuperação conceitual, de exemplo, de contradição e de ausência de afirmação do autor. Resultado: 4 testes aprovados, frameworks, exemplo com rótulo, evolução populares e recentes, e negação de framework inexistente.
- [x] 7.3. Corrigir somente divergências concretas de contagem, cobertura ou fidelidade. Resultado: nenhuma divergência de conteúdo exigiu nova geração. Um artefato de leitura do teste foi corrigido para usar o campo de resposta correto.

Critério de conclusão: notebook íntegro, contagens conferidas e respostas de teste sustentadas pelas fontes.

### 5.8. Auditoria, limpeza e entrega

- [x] 8.1. Auditar com subagente de contexto limpo, cruzando este plano, a seleção temporária e as contagens do notebook, sem transcrições nem sínteses completas no chat. Resultado: sem divergências de contagem.
- [x] 8.2. Corrigir divergências encontradas antes da conclusão. Resultado: nenhuma divergência a corrigir.
- [x] 8.3. Apagar o diretório temporário de trabalho, incluindo ambiente virtual, metadados brutos e registros de progresso.
- [x] 8.4. Entregar no chat somente: título do notebook, contagens finais, onde ler as sínteses menores e a síntese mestra M.E.C.E., e substituições por falha se tiverem ocorrido. Resultado: nenhuma substituição por falha de ingestão.
- [x] 8.5. Ao atingir 100% das tarefas aplicáveis à Fase 1, mover este plano conforme o ciclo de vida das convenções e registrar a conclusão sem abrir conteúdo histórico protegido além do registro exigido. Resultado: plano arquivado em `99_Arquivo/99.6_PlanosExecutados/` e registrado em `99_Arquivo/99.00_mapa.md`.

Critério de conclusão: Fase 1 entregue e utilizável por conversa, com temporários removidos.

## 6. Template da síntese menor por vídeo

Instrução obrigatória ao gerador: proibido usar travessão longo ou travessão médio em qualquer frase. Reescrever com vírgula, ponto, dois-pontos, parênteses ou frases curtas.

1. Identificação: título, grupo de seleção e duração.
2. Tese central em uma frase.
3. Problema abordado.
4. Framework ou modelo mental nomeado pelo autor, se houver.
5. Mecânica prática: passos, critérios, sequências e tradeoffs.
6. Exemplos, casos e números citados.
7. Alertas, armadilhas e condições de limite.
8. Frases literais marcantes, no máximo duas.
9. Termos recorrentes do autor.
10. Temas livres para futura classificação M.E.C.E., sem aplicar ao projeto do Founder.

## 7. Fase 2 registrada e fora de escopo

Após a conclusão da revisão paralela do Founder e mediante autorização expressa:

- [ ] F2.1. Exportar ou derivar localmente o catálogo das sínteses menores.
- [ ] F2.2. Organizar o catálogo local pelas categorias M.E.C.E. validadas na síntese mestra.
- [ ] F2.3. Passar a consultar primeiro o catálogo local e acionar o NotebookLM somente para detalhes e citações.

A Fase 2 não será executada neste plano.
