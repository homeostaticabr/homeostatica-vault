---
tipo: referencia
bloco: Planejamento
status: rascunho
resumo: "Plano de execucao para aprovacao dos textos de diferenciais do Core e de conexao do inimigo comum entre Problema, Identidade, Posicionamento e Diretrizes de Comunicacao."
revisado: 14/12/2026 00:12
tags:
  - plano
  - execucao
  - core
  - posicionamento
---

# Plano: Inimigo Comum e Diferenciais

## 1. Objetivo e escopo fechado

Aplicar, nos arquivos estrategicos e tatico aprovados pelo Founder em 14/12/2026, a reorganizacao dos diferenciais metodologicos de `01.4.01_Core.md` e a conexao narrativa do inimigo comum entre Problema, Identidade, Posicionamento e Diretrizes de Comunicacao.

Escopo fechado: nenhum roteiro operacional sera editado. Os roteiros da introducao foram apenas consultados como evidencia do papel transversal do perdao.

## 2. Abordagem mais economica em tokens

Agente unico, ja com o contexto dos arquivos carregado na sessao consultiva.

Justificativa: as edicoes sao curtas, localizadas e textualmente sensiveis. Subagentes de execucao duplicariam leitura das mesmas fontes. Um script em Python economizaria tokens de modelo, mas aumentaria o risco de substituicao errada em Markdown e exigiria auditoria posterior equivalente. O subagente entra apenas na auditoria final, com contexto limpo, conforme a regra global de auditoria.

## 3. Arquivos exatos a editar

1. `01_Estrategia/01.4_Solucao/01.4.01_Core.md`
2. `01_Estrategia/01.1_Fundacao/01.1.02_Problema.md`
3. `01_Estrategia/01.3_NegocioEMarca/01.3.04_Identidade.md`
4. `01_Estrategia/01.3_NegocioEMarca/01.3.05_Posicionamento.md`
5. `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md`
6. Este plano, para marcar tarefas e concluir o ciclo de vida.

Nenhum mapa, indice ou ADR entra na edicao por padrao. Apos a auditoria, verificar a matriz de propagacao da secao 9 de `00.04_Convencoes.md` e registrar divergência apenas se houver gatilho objetivo não previsto.

## 4. Tarefas

- [x] 1.1. Em `01.4.01_Core.md`, substituir a secao 2 pela lista aprovada de 5 diferenciais, com acesso privado como item 2, expressao "estado emocional", item de bases fisiologicas com "curadoria cientifica" e impactos de emocoes nao reguladas, sem a clausula sobre validacao clinica, item de perdao com a frase aprovada sobre o estado interno de perdao emocional e item de acesso com Comunidade integrada as praticas. Conclusao: secao 2 com 5 itens nessa ordem e nota de fronteira educativa mantida.
- [x] 1.2. Em `01.4.01_Core.md`, atualizar `revisado` e registrar entrada no historico de alteracoes. Conclusao: metadados e historico coerentes com a data de execucao.
- [x] 2.1. Em `01.3.05_Posicionamento.md`, inserir na secao 2, apos o paragrafo do espaco entre aplicativos e terapia, a frase canonica do padrao da emocao nao processada. Conclusao: Posicionamento passa a ser dono unico da formulacao externa do inimigo comum.
- [x] 2.2. Em `01.3.05_Posicionamento.md`, atualizar `revisado` e registrar entrada no historico. Conclusao: metadados e historico coerentes.
- [x] 3.1. Em `01.1.02_Problema.md`, inserir na secao 5, antes da decisao, o paragrafo de convergencia das quatro frentes com ponteiro para `[[01.3.05_Posicionamento]]`. Conclusao: Problema prova o padrao sem duplicar a frase canonica.
- [x] 3.2. Em `01.1.02_Problema.md`, atualizar `revisado` e registrar entrada no historico. Conclusao: metadados e historico coerentes.
- [x] 4.1. Em `01.3.04_Identidade.md`, inserir ao final da secao 1, antes da secao 2, o paragrafo ponte que separa a critica ao padrao de qualquer ataque a profissionais que cuidam, sem reescrever o Manifesto. Conclusao: voz autoral preservada e tensao Manifesto versus Diretrizes resolvida.
- [x] 4.2. Em `01.3.04_Identidade.md`, atualizar `revisado` e registrar entrada no historico. Conclusao: metadados e historico coerentes.
- [x] 5.1. Em `02.1.01_DiretrizesDeComunicacao.md`, substituir na secao 2 os tres fronts antigos por linguagem limpa, aposentando "Analfabetismo Emocional Herdado" e "Enxugar Gelo", e manter a regra de parceria endurecida. Conclusao: nenhum dos dois termos aposentados permanece no arquivo.
- [x] 5.2. Em `02.1.01_DiretrizesDeComunicacao.md`, atualizar `revisado` e registrar entrada no historico. Conclusao: metadados e historico coerentes.
- [x] 6.1. Verificar nos trechos editados: ausencia de travessao, presenca de "Comunidade integrada as praticas" no Core, presenca da frase do perdao emocional, ausencia da clausula de validacao clinica no item de bases do Core e ausencia dos termos aposentados em `02.1.01`. Conclusao: busca textual sem achados indevidos nos trechos editados.
- [x] 6.2. Submeter a entrega a subagente auditor com contexto limpo, cruzando este plano com os 5 arquivos editados. Conclusao: auditoria sem divergencia, ou divergencia corrigida antes do encerramento.
- [x] 6.3. Com 100% das tarefas concluidas, mover este plano para `99_Arquivo/99.6_PlanosExecutados/` e registrar a entrada no mapa correspondente, conforme o ciclo de vida da governanca. Conclusao: nenhum arquivo temporario restante em `_planos/` referente a esta execucao.
