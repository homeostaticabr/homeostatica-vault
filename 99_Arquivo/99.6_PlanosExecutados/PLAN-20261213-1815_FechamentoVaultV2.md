---
tipo: plano
bloco: Governança / Fechamento Vault v2.0
status: validado
revisado: 13/12/2026 18:45
tags:
  - plano
  - fechamento
  - auditoria
  - backlog
  - vault-v2
---

# Plano de Execução: Fechamento Técnico, Auditoria de Links e Backlog de Lançamento (`Fase 5`)

## 1. Objetivo e Escopo Fechado

Executar o fechamento técnico do **Vault v2.0 (`02_Homeostatica`)** com base no diagnóstico determinístico da Fase 5:
1. Zerar apontamentos de integridade estrutural, travessões proibidos (`auditar_conteudo.py`), caminhos em wikilinks, divergências de mapas (7 seções fixas), campos `status` e formato de `revisado`;
2. Sincronizar integralmente `00_Nucleo/00.03_IndiceDePerguntas.md` com as Fases 2–4 e o léxico de `00.05_Constituicao.md` / `00.09_GlossarioETaxonomia.md`;
3. Consolidar o backlog completo de lançamento por ondas em `02_Tatico/02.3_IniciativasEProjetos/02.3.04_BacklogLancamento.md` (30 arquivos `status: validado` + 1 `[Slot:]` em `01.1.03` + 14 roteiros da Farmácia Emocional em `03.2.05`);
4. Registrar `ADR-007`, gerar o comparativo Antes vs. Depois (`AUDITORIA_FINAL_V2.md`), revalidar os scripts em `auditoria/`, atualizar `PROJECT_STATE.md` e arquivar este plano em `99_Arquivo/99.6_PlanosExecutados/`.

**Restrição de escopo:** Não alterar textos protegidos de relatos (`03.4.02`), textos finais das emoções (`03.2.03` — exceto o índice `00_ReferenciasCientificas.md` para wikilinks curtos), questionários (`03.2.01`) nem lógica de pontuação (`03.1.04`).

---

## 2. Lista Fechada de Arquivos para Leitura e Edição

### Leitura obrigatória antes da execução
- `01.0_mapa.md`
- `00_Nucleo/00.05_Constituicao.md`
- `00_Nucleo/00.04_Convencoes.md`
- `00_Nucleo/00.03_IndiceDePerguntas.md`
- `00_Nucleo/00.09_GlossarioETaxonomia.md`
- `99_Arquivo/AUDITORIA_INICIAL.md` *(somente mediante autorização expressa do Founder nesta execução de fechamento)*

### Arquivos a editar
- `01_Estrategia/01.4_Solucao/01.4.06_ArquiteturaDeProdutos.md` *(remover 10 travessões U+2013/U+2014)*
- `00_Nucleo/00.05_Constituicao.md` *(adicionar `status: validado` no frontmatter, preservando conteúdo normativo intacto)*
- `01.0_mapa.md` *(adicionar `status: validado` no frontmatter e atualizar data de revisão)*
- `03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/00_ReferenciasCientificas.md` *(converter 30 wikilinks com caminho completo para wikilinks curtos)*
- `03_Operacional/03.2_ProdutoConteudo/03.2.01_Questionarios/03.2.01.00_mapa.md` *(adequar às 7 seções fixas de `00.04_Convencoes.md` §5.1)*
- `03_Operacional/03.2_ProdutoConteudo/03.2.02_TextosDosResultados/03.2.02.00_mapa.md` *(adequar às 7 seções fixas de `00.04_Convencoes.md` §5.1)*
- `03_Operacional/03.2_ProdutoConteudo/03.2.06_PlanejamentoDeConteudo/03.2.06.00_mapa.md` *(adequar às 7 seções fixas de `00.04_Convencoes.md` §5.1)*
- `03_Operacional/03.2_ProdutoConteudo/03.2.06_PlanejamentoDeConteudo/03.2.06.05_ChecklistDeProducao.md` *(opcional/recomendado: sincronizar coluna Dossiê B2H para os 14 arquivos já `validado` em `03.2.08`)*
- 23 arquivos com `revisado:` sem `HH:MM` (via script Python pontual apenas no frontmatter):
  - `03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.01_VideoIntroducao/03.2.04.01.02_PublicoGeral.md`
  - `03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies/` (`Humilhacao.md`, `Solidao.md`, `Tristeza.md`, `Raiva.md`, `Traicao.md`, `EstresseClinico.md`)
  - `03_Operacional/03.4_Marketing/03.4.01_Sintomas/` (15 arquivos em `03.4.01.01`–`.05`)
  - `03_Operacional/03.4_Marketing/03.4.02_Relatos/03.4.02.01_PlanoRelatosPessoais.md`
- `auditoria/audit.py` e/ou `auditoria/regras.json` *(opcional aprovado: ignorar `.agent/`, `AGENTS.md`, `PROJECT_STATE.md`, `_planos/` nas checagens de metadados/mapa)*
- `00_Nucleo/00.03_IndiceDePerguntas.md`
- `02_Tatico/02.3_IniciativasEProjetos/02.3.00_mapa.md`
- `00_Nucleo/00.06_FluxoDeTrabalhoESkills.md` *(referenciar `[[02.3.04_BacklogLancamento]]` na Trilha 1)*
- `00_Nucleo/00.08_RegistroDeDecisoesADR.md` *(registrar `ADR-007`)*
- `PROJECT_STATE.md`
- `99_Arquivo/99.00_mapa.md` *(registrar comparativo final em `99.7` e arquivamento deste plano em `99.6`)*

### Arquivos a criar
- `02_Tatico/02.3_IniciativasEProjetos/02.3.04_BacklogLancamento.md`
- `99_Arquivo/99.7_RelatoriosAuditoria/AUDITORIA_FINAL_V2.md`

---

## 3. Tarefas de Execução

### Bloco 1 — Saneamento Técnico Final (Links, Mapas, Metadados e Scripts)
- [x] **1.1** Substituir os 10 travessões (`–` / `—`, U+2013 / U+2014) nas linhas 28, 29, 37, 39, 41, 45, 49, 51, 59 e 62 de `01_Estrategia/01.4_Solucao/01.4.06_ArquiteturaDeProdutos.md` por hífen ou pontuação simples (ex.: `a`, `,` ou `:`), preservando o sentido exato; validar com `python3 auditoria/auditar_conteudo.py`.
  - *Critério de conclusão:* `auditar_conteudo.py` retorna `0` apontamentos e código de saída `0`.
- [x] **1.2** Adicionar `status: validado` no frontmatter YAML de `00_Nucleo/00.05_Constituicao.md` (após `responsavel:`) e de `01.0_mapa.md` (após `responsavel:`, atualizando `revisado:`).
  - *Critério de conclusão:* Zero arquivos de conhecimento ativos (`00`–`03` + `01.0_mapa.md`) sem `status:` válido.
- [x] **1.3** Converter os 30 wikilinks com caminho completo (`03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/...`) em `03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/00_ReferenciasCientificas.md` para wikilinks curtos (`[[03.2.03.01.01_Medo\|Medo]]` na tabela e `[[03.2.03.01.01_Medo]]` fora de tabela), mantendo o escape `\|` apenas dentro de células de tabela Markdown (assim como em `01.4.01_Core.md` e `01.4.02_Jornada.md`).
  - *Critério de conclusão:* Zero wikilinks contendo `/` ou `.md` em todo o cofre ativo.
- [x] **1.4** Reestruturar os mapas `03.2.01.00_mapa.md`, `03.2.02.00_mapa.md` e `03.2.06.00_mapa.md` para o padrão obrigatório de **7 seções fixas** (`1. Identificação`, `2. Orientações de utilização`, `3. Organização do conhecimento`, `4. Documentos prioritários`, `5. Relações com outras áreas`, `6. Governança`, `7. Histórico de alterações`) conforme `00.04_Convencoes.md` §5.1, preservando integralmente tabelas, regras e links existentes dentro das seções corretas (`3.` e `5.`).
  - *Critério de conclusão:* 100% dos mapas ativos (`01.0_mapa.md` e todos `*.00_mapa.md`) seguem as 7 seções fixas e listam na Seção `3` todos os arquivos da pasta e subpastas sem mapa.
- [x] **1.5** Padronizar via script Python o campo `revisado:` no formato `DD/MM/YYYY HH:MM` (ex.: acrescentando ` 00:00` quando só houver data) nos 23 arquivos identificados (`03.2.04.01.02`, 6 dossiês em `03.2.08`, 15 notas em `03.4.01` e `03.4.02.01`), sem alterar qualquer linha do corpo.
  - *Critério de conclusão:* 100% dos arquivos em `00`–`03` passam na regex `^\d{2}/\d{2}/\d{4} \d{2}:\d{2}$`.
- [x] **1.6** *(Opcional se aprovado pelo Founder)* Atualizar `auditoria/audit.py` (conjunto `IGNORAR` incluindo `.agent` e `_planos`) e `auditoria/regras.json` (`prefixos_sem_metadados` incluindo `AGENTS.md` e `PROJECT_STATE.md`), além de `excluir_acionabilidade_prefixos` se desejado, para que `audit.py` não gere falso positivo em arquivos de infraestrutura técnica da raiz; opcionalmente sincronizar a coluna de Dossiês B2H em `03.2.06.05_ChecklistDeProducao.md` com os 14 arquivos já `validado` em `03.2.08_Dossies/`.
  - *Critério de conclusão:* `audit.py` com `0` erros de `caminhos`, `0` de `referencias` e sem alertas de infraestrutura de raiz.

### Bloco 2 — Revisão e Sincronização de `00_Nucleo/00.03_IndiceDePerguntas.md`
- [x] **2.1** Na Seção `1. Núcleo` (linha 25), substituir `"acervo histórico completo P01–P20"` por `"acervo histórico integral P01–P20"` (removendo o termo vedado `"histórico completo"` listado em `00.09_GlossarioETaxonomia.md`).
- [x] **2.2** Na Seção `8. Camada Tática`, incluir a pergunta de direção para o novo arquivo:
  `- Onde fica consolidado o backlog de lançamento por ondas (Onda 1 MVP, Onda 2 Pós-Lançamento e Onda 3 B2B/Expansão)? → [[02.3.04_BacklogLancamento]]`
- [x] **2.3** Na Seção `9. Camada Operacional`, incluir a pergunta ausente para os textos-base das emoções:
  `- Onde ficam os textos-base científicos das 14 emoções (e Estresse Clínico) e o índice de referências? → [[03.2.03.00_mapa|Textos das Emoções]]`
- [x] **2.4** Na Seção `9. Camada Operacional` (linha 110), ajustar `"Dossiês Científicos B2H"` para `"Dossiês Científicos para profissionais de saúde (B2H)"`, atendendo à regra de `00.09_GlossarioETaxonomia.md` de não usar `B2H` sem definição.
- [x] **2.5** Validar pergunta por pergunta que todos os destinos existem, respeitam o dono único e usam wikilinks curtos; atualizar `revisado:` e Seção `10. Histórico de alterações`.
  - *Critério de conclusão:* Todas as perguntas de `00.03` válidas, zero termos vedados, 100% dos blocos e mapas de produto cobertos.

### Bloco 3 — Consolidação do Backlog de Lançamento (`02.3.04_BacklogLancamento.md`)
- [x] **3.1** Criar `02_Tatico/02.3_IniciativasEProjetos/02.3.04_BacklogLancamento.md` seguindo `00.04_Convencoes.md` (`tipo: registro`, `bloco: Iniciativas e Projetos`, `status: validado`, seções numeradas `1.` a `6.`, wikilinks curtos, zero duplicação de conteúdo dos slots), estruturando:
  - **Seção 1:** Síntese executiva e critérios de corte entre as 3 ondas (respeitando [[00.05_Constituicao]] e [[00.06_FluxoDeTrabalhoESkills]]).
  - **Seção 2 — Onda 1: Crítico Pré-Lançamento (MVP B2H + B2C / Ferramenta Online):**
    - *Produto & Conteúdo Crítico:* 14 roteiros de áudio em [[03.2.05.00_mapa|Farmácia Emocional]] (`0/14` produzidos) e [[03.1.08_MensagensPlataforma]] (365 mensagens ou lote inicial mínimo pré-go-live).
    - *Negócio & Fornecedores Essenciais:* [[01.3.02_BusinessModel]], [[01.6.04_Orcamento]] e [[99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.3_IniciativasEProjetos/02.3.03_FornecedoresEParceiros]] *(recorte parcial Stack, Vídeo/Áudio e Pagamentos)*.
    - *Plataforma Web (Engenharia):* [[03.1.01_PRD]], [[03.1.02_Specs]] e [[03.1.03_Logs]] *(aberto no deploy/staging)*.
    - *Jurídico, Compliance & Segurança Crítica:* [[03.3.01_TermosEPrivacidade]], [[03.3.03_ChecklistsCompliance]] e [[03.7.02_ProtocoloDeCrise]] *(bloqueio determinístico sem IA: CVV 188 / SAMU 192 / UBS)*.
    - *Aquisição Inicial:* [[03.4.02_CampanhasECopys]] *(recorte parcial página de captura/venda + sequência pós-Mapeamento Inicial)*.
    - *Item de Decisão Não Bloqueante (`F2/E4B`):* [[01.1.03_ExperimentosEValidacao]] (`status: rascunho` com `[Slot:]` — rodar smoke test/WTP pré-build ou formalizar avanço via ADR).
  - **Seção 3 — Onda 2: Pós-Lançamento Imediato (Operação Contínua):**
    - *Suporte, Comunidade & Rotina:* [[03.7.01_ScriptsDeSuporte]], [[03.7.03_GuiaDeModeracao]], [[03.4.01_CalendarioEditorial]], [[03.6.01_FluxoDeCaixaOperacional]] e [[03.6.02_FinOpsIA]].
    - *Padronização & Melhoria Contínua (`Trilha 3`):* [[99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.4_PlaybooksESOPs/02.4.01_SOP_Template]], [[99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.5_CiclosPDCA/02.5.01_PDCA_CicloInicial]] e [[03.8.01_PROJ-01_Modelo]].
    - *Expansão Editorial Orgânica:* [[Outline_LivroTese]], [[ResumoContinuo_LivroTese]] e redação dos capítulos de [[Outline_LivroCases]] *(outline já `validado`)*.
  - **Seção 4 — Onda 3: Onda B2B, Expansão e Consultoria (12–24m):**
    - *Estratégia & Escala Corporativa:* [[01.2.06_ProfitPool]] (`F2/E4C`), [[02.2.01_OrganogramaETopologia]] (`F3/E9`), [[02.2.02_OKRsEKPIsCicloAtual]] (`F3/E10`), [[99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.3_IniciativasEProjetos/02.3.01_PortfolioDeIniciativas]] (`F3/E11`), [[99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.3_IniciativasEProjetos/02.3.02_AlocacaoDeProjetosEDACI]] (`F3/E12`) e complemento B2B em [[99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.3_IniciativasEProjetos/02.3.03_FornecedoresEParceiros]].
    - *Pacote Comercial & Regulatório B2B / NR-1:* [[03.3.02_AnexoConformidadeNR1]], [[03.5.01_PlaybookComercialB2B]], [[03.5.02_CalculadoraROI]] e [[03.5.03_PipelineParcerias]] *(condicionando expansão internacional à trava de retenção >= 30% em [[00.05_Constituicao]])*.
  - **Seção 5:** Resumo quantitativo de rastreabilidade (11 arquivos `pendente` + 1 `rascunho` + 14 roteiros na Onda 1; 10 arquivos `pendente` na Onda 2; 9 arquivos `pendente` na Onda 3 = **30/30** `status: validado` mapeados).
  - **Seção 6:** Histórico de alterações.
- [x] **3.2** Indexar `[[02.3.04_BacklogLancamento]]` na Seção `3` (como item vigente primeiro, acima de *Slots previstos*) e Seção `4` de `02_Tatico/02.3_IniciativasEProjetos/02.3.00_mapa.md`.
- [x] **3.3** Referenciar `[[02.3.04_BacklogLancamento]]` na Trilha 1 de `00_Nucleo/00.06_FluxoDeTrabalhoESkills.md`.
  - *Critério de conclusão:* Backlog publicado, 100% dos slots e pendências classificados sem omissões, `02.3.00_mapa.md` e `00.06` sincronizados.

### Bloco 4 — Fechamento Vault v2.0, Comparativo Final e Arquivamento
- [x] **4.1** Registrar `ADR-007` em `00_Nucleo/00.08_RegistroDeDecisoesADR.md` documentando o fechamento técnico do Vault v2.0 (saneamento final de links/mapas/status, revisão de `00.03`, consolidação do backlog em 3 ondas em `02.3.04_BacklogLancamento` e critérios de gatilho de cada onda).
- [x] **4.2** Ler `99_Arquivo/AUDITORIA_INICIAL.md` (mediante autorização do Founder na execução final) e gerar `99_Arquivo/99.7_RelatoriosAuditoria/AUDITORIA_FINAL_V2.md` com o comparativo objetivo **Antes vs. Depois** (contagem de arquivos ativos/arquivo, órfãos, mapas, wikilinks quebrados, `caminhos`, `referencias`, `auditar_conteudo.py`, palavras no Núcleo e em `01_Estrategia`), indexando-o em `99_Arquivo/99.00_mapa.md`.
- [x] **4.3** Rodar `python3 auditoria/audit.py`, `python3 auditoria/auditar_conteudo.py` e varredura complementar Python de verificação final (links, mapas 7 seções, `status:`, `revisado:` HH:MM).
  - *Critério de conclusão:* `auditar_conteudo.py` com 0 apontamentos; `audit.py` com 0 `caminhos`, 0 `referencias` e 0 erros ativos não justificados; varredura complementar 100% limpa.
- [x] **4.4** Atualizar `PROJECT_STATE.md` (limpando menções a caminhos legados removidos `_relatorios/`/`brand/` ou marcando-os como histórico arquivado, registrando a entrega integral do Vault v2.0 Fase 5 e fixando o próximo passo exato na execução da **Onda 1** de `02.3.04_BacklogLancamento.md`).
- [x] **4.5** Marcar todas as checkboxes (`- [x]`), mover este arquivo de `_planos/PLAN-20261213-1815_FechamentoVaultV2.md` para `99_Arquivo/99.6_PlanosExecutados/PLAN-20261213-1815_FechamentoVaultV2.md` e registrar a entrada em `99_Arquivo/99.00_mapa.md`.
  - *Critério de conclusão:* Pasta `_planos/` vazia, plano arquivado e indexado em `99.00_mapa.md`.
