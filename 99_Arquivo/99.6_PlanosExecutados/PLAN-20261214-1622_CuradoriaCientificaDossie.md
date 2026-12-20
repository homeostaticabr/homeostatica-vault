---
tipo: registro
bloco: Núcleo
status: validado
resumo: "Plano de execução para substituir a definição canônica do Dossiê Científico e alinhar método, Bases de conhecimento e propagadores normativos ao termo curadoria científica, com delimitação regulatória expressa."
revisado: 14/12/2026 16:22
tags:
  - nucleo
  - constituicao
  - glossario
  - compliance
  - posicionamento
---

# Plano: Curadoria Científica do Dossiê e do Método

Objetivo: remover a trava lexical que faz agentes substituírem "curadoria científica" por "curadoria investigativa" na definição do Dossiê Científico, na descrição do método e em Bases de conhecimento, mantendo vedadas alegações de eficácia clínica, cura, tratamento, revisão sistemática, meta-análise e validação clínica formal.

Escopo A aprovado pelo Founder em 14/12/2026: corrigir donos normativos e propagadores de decisão. Não reescrever roteiros e dossiês finais entregues ao usuário nesta passagem.

Frase aprovada para a definição de Dossiê Científico: "Curadoria científica voltada a profissionais de saúde (B2H) que investiga os impactos fisiológicos de emoções desreguladas, com referências rastreáveis por emoção ou tema."

Arquivos exatos a ler ou editar:

1. `00_Nucleo/00.05_Constituicao.md`
2. `00_Nucleo/00.09_GlossarioETaxonomia.md`
3. `00_Nucleo/00.08_RegistroDeDecisoesADR.md`
4. `00_Nucleo/00.01_ContextoDoProjeto.md`
5. `01_Estrategia/01.6_GovernancaEDirecao/01.6.06_Regulatorio.md`
6. `01_Estrategia/01.4_Solucao/01.4.06_ArquiteturaDeProdutos.md`
7. `03_Operacional/03.2_ProdutoConteudo/03.2.06_PlanejamentoDeConteudo/03.2.06.01_PlanoConteudo.md`
8. `03_Operacional/03.2_ProdutoConteudo/03.2.06_PlanejamentoDeConteudo/03.2.06.02_CuradoriaB2H.md`
9. `03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies/03.2.08.01_PlaybookDossies.md`
10. `01_Estrategia/01.2_Mercado/01.2.01_Panorama.md` (incluído após o inventário, por ser propagador normativo vigente)
11. `01_Estrategia/01.2_Mercado/01.2.03_Concorrencia.md` (incluído após o inventário, por ser propagador normativo vigente)
12. `01_Estrategia/01.3_NegocioEMarca/01.3.01_PublicosEVPC.md` (incluído após o inventário, por ser propagador normativo vigente)
13. `01_Estrategia/01.3_NegocioEMarca/01.3.05_Posicionamento.md` (incluído após o inventário, por ser propagador normativo vigente)
14. `01_Estrategia/01.4_Solucao/01.4.01_Core.md` (incluído após o inventário, por ser propagador normativo vigente)
15. `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md` (incluído após o inventário, por ser diretriz tática de comunicação)
16. `03_Operacional/03.4_Marketing/03.4.02_CampanhasECopys.md` (incluído após o inventário, por ser bloco comparativo de página de vendas dependente das diretrizes alinhadas)

## Tarefas

- [x] 1. Gerar inventário determinístico em Python nas camadas ativas, sem acessar `99_Arquivo`, e classificar ocorrências em normativas atuais, históricos e textos finais de produto.
  - Critério: saída com arquivo, linha e termo para "Ativo editorial técnico", "curadoria investigativa", "curadoria científica" e a frase de referências rastreáveis.

- [x] 2. Editar `00_Nucleo/00.09_GlossarioETaxonomia.md`.
  - Substituir a definição de `Dossiê Científico` pela frase aprovada.
  - Atualizar o motivo da trava para preservar a delimitação sem revisão sistemática, sem meta-análise, sem validação clínica formal do método e sem comprovação de eficácia.
  - Atualizar `Bases de conhecimento` para "curadoria científica" de literatura sobre bases fisiológicas.
  - Atualizar a matriz B2H e a regra de linguagem científica permitida e vedada, incluindo permissão expressa e limites.
  - Atualizar `revisado` e histórico.
  - Critério: Glossário não instrui mais o uso de "curadoria investigativa" como descrição vigente de método, Bases ou Dossiê.

- [x] 3. Editar `00_Nucleo/00.05_Constituicao.md`.
  - Atualizar a Seção 2 para "curadoria científica" de literatura sobre bases fisiológicas.
  - Atualizar a Seção 7 com respaldo por curadoria científica e permissão expressa delimitada.
  - Manter intacta a lista de proibições da Seção 8.
  - Atualizar `revisado` e histórico em 10.1, sem reescrever registros históricos anteriores.
  - Critério: a leitura obrigatória de Nível 1 não contradiz o Glossário.

- [x] 4. Alinhar propagadores normativos e de decisão.
  - `00_Nucleo/00.01_ContextoDoProjeto.md`: descrição vigente do método.
  - `01_Estrategia/01.6_GovernancaEDirecao/01.6.06_Regulatorio.md`: Seção 3.3.
  - `01_Estrategia/01.4_Solucao/01.4.06_ArquiteturaDeProdutos.md`: Declaração de Intenção do Dossiê Científico B2H.
  - `03_Operacional/03.2_ProdutoConteudo/03.2.06_PlanejamentoDeConteudo/03.2.06.01_PlanoConteudo.md`: regra de separação citada.
  - `03_Operacional/03.2_ProdutoConteudo/03.2.06_PlanejamentoDeConteudo/03.2.06.02_CuradoriaB2H.md`: Declaração do Dossiê, léxico aprovado, engenharia reversa e preparo dos dossiês.
  - `03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies/03.2.08.01_PlaybookDossies.md`: instruções vigentes para futuros dossiês.
  - Propagadores adicionais revelados pelo inventário, somente em trechos vigentes: `01.2.01_Panorama.md`, `01.2.03_Concorrencia.md`, `01.3.01_PublicosEVPC.md`, `01.3.05_Posicionamento.md`, `01.4.01_Core.md`, `02.1.01_DiretrizesDeComunicacao.md` e `03.4.02_CampanhasECopys.md`.
  - Critério: nenhum desses arquivos mantém instrução vigente contrária. Registros históricos permanecem como histórico. Roteiros e dossiês finais de produto em `03.2.04` e nos arquivos de emoção de `03.2.08` ficam fora desta passagem, conforme o Escopo A.

- [x] 5. Registrar a decisão.
  - Adicionar `ADR-011` em `00_Nucleo/00.08_RegistroDeDecisoesADR.md`, com contexto, alternativas rejeitadas e gatilho de revisão.
  - Atualizar `revisado` e histórico do ADR.
  - Checar mapas e Índice de Perguntas. Critério: atualizar somente se escopo de arquivo tiver mudado, o que não se espera neste plano.

- [x] 6. Auditar, testar e limpar.
  - Reexecutar o inventário e comparar antes e depois.
  - Confirmar frase antiga zerada nos trechos normativos vigentes, frase nova nos donos previstos e vedações preservadas.
  - Subagente com contexto limpo cruza plano e entrega.
  - Corrigir divergências encontradas antes de concluir.
  - Apagar script e saídas temporárias de inventário.
  - Marcar todas as tarefas deste plano como concluídas e seguir o ciclo de vida previsto para `_planos/`.
