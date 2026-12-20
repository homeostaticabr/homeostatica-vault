---
tipo: plano
bloco: Infraestrutura
status: validado
resumo: Plano completo para alinhar AGENTS.md, .agent/rules/00-governanca-vault.md, convenções, mapas, scripts de auditoria, links ativos (sem mexer em 99_Arquivo), contradições e arquitetura de economia de tokens.
revisado: 19/12/2026
tags:
  - plano
  - governanca
  - wikilinks
  - tokens
  - alinhamento
---

# Plano de Alinhamento de Regras, Links e Economia de Tokens do Vault

## 1. Objetivo e escopo fechado

Preparar a pasta ativa de `02_Homeostatica` para uso confiável por humanos e agentes de IA após a reorganização manual dos arquivos, cumprindo cinco frentes:

1. Alinhar `.agent/rules/00-governanca-vault.md` com `AGENTS.md` e eliminar contradições entre regras, `00.03_Convencoes.md`, `00.01_Agentes.md`, `00.05_Decisoes.md` e os mapas.
2. Otimizar a arquitetura de leitura para **economia máxima de tokens** e aproveitamento de contexto (com números medidos nesta auditoria).
3. Corrigir nomes de arquivo anômalos, **63 links apontando para backup (`99_Arquivo/99.5_BackupAntigo/` ou `*Backup`)** e **259 links quebrados** no núcleo, estratégia, tático e mapas operacionais (mais os **204 quebrados / 14 backup** nos arquivos de conteúdo de `03_Operacional` via substituição determinística em lote).
4. Consolidar e corrigir contradições semânticas e erros textuais identificados em `00_Nucleo`, `01_Estrategia` e `02_Tatico`.
5. Atualizar `auditoria/` para refletir a nova nomenclatura do vault (permitindo QA determinístico com zero tokens).

**Fora de escopo (estrito):** Não ler, editar, mover ou corrigir nenhum arquivo dentro de `99_Arquivo/` (backup), exceto quando o fundador autorizar expressamente o arquivamento final deste plano. Não alterar o conteúdo substantivo dos arquivos de produto/texto em `03_Operacional` — apenas reparar wikilinks quebrados/backup por mapeamento exato após aprovação.

---

## 2. Diagnóstico medido (economia de tokens e estado atual)

### 2.1. Peso atual de contexto (medido em 19/12/2026)

| Bloco | Arquivos | Caracteres | Tokens aprox. | Problema de eficiência identificado |
| :--- | :---: | :---: | :---: | :--- |
| Raiz (`AGENTS.md` + `.agent/rules/` + `01.0_mapa.md`) | 3 | 16.025 | ~4.006 | `AGENTS.md` (4.372 ch) e `.agent/rules/00-governanca-vault.md` (6.833 ch) são carregados **ambos** automaticamente (~2.800 tokens duplicados e contraditórios). `01.0_mapa.md` foi descartado na ADR-002 mas segue ativo. |
| `00_Nucleo/` | 7 | 50.953 | ~12.738 | `00.01_Agentes.md` ainda tem `[Slot]` para Reading Packs por papel; `00.03_Convencoes.md` descreve `01.01_Identidade` como se fosse a antiga `00.05_Constituicao`. |
| `01_Estrategia/` | 12 | 206.262 | ~51.565 | `00.03_Convencoes` define 1–2 páginas (~3–6k ch), mas `01.02_Core` tem 37k ch, `01.04` 27,5k, `01.12` 27,3k, `01.06` 24,9k e `01.05` 21,8k — **sem síntese decisória no topo**. `01.01_Identidade` (14,2k ch) custa ~3.550 tokens/sessão no Nível 1 sem conter oferta, públicos, promessa segura ou Métrica Norte. |
| `02_Tatico/` (exceto `02.09_Brand/`) | 15 | 96.001 | ~24.000 | `02.04_DiretrizDeComunicacao` tem 30k ch sem síntese executiva no topo. 3 sub-mapas (`02.3`, `02.4`, `02.5`) ainda estão no formato legado de 7 seções. |
| `03_Operacional/` (somente 21 `*_mapa.md`) | 21 | 91.431 | ~22.857 | 20 mapas ainda estão no formato legado de 7 seções (~4.500 ch/mapa vs. ~2.480 ch no novo padrão de 3 seções — **economia potencial de ~40k ch / ~10k tokens** na navegação). |
| `PROJECT_STATE.md` (raiz) | 1 | 44.769 | ~11.192 | Muito pesado para continuidade rápida de sessão (última atualização em 14/12/2026). |

### 2.2. Contagem exata de problemas estruturais e de links

- **Nomes de arquivo anômalos (3):** `03_Operacional/03.00_mapa*.md`, `03_Operacional/03.01_HotStateSnapshots*.md`, `03_Operacional/03.8_PlanosDeExecucao/03.8.02_PROJ-01_TabelaMestraLinks.md.md`.
- **Links apontando para backup (`99_Arquivo/99.5_BackupAntigo/` ou `*Backup`):** **63** em `00_Nucleo`/`01_Estrategia`/`02_Tatico`/raiz/mapas de `03_Operacional` + **14** em 9 arquivos de conteúdo de `03_Operacional`.
- **Wikilinks quebrados no núcleo + estratégia + tático + mapas operacionais:** **259** ocorrências (inclui `02.04_DiretrizComunicacao` → `02.04_DiretrizDeComunicacao`, `03.00_mapa`/`03.01_HotStateSnapshots` por causa do `*` no nome, `01.11_BusinessModel` inexistente, e nomes antigos `00.05_Constituicao`, `00.04_Convencoes`, `00.02_Agentes`, `01.4.01_Core`, `01.6.06_Regulatorio`, `02.1.01_DiretrizesDeComunicacao`, etc.).
- **Wikilinks quebrados em arquivos não-mapa de `03_Operacional` (varredura só de targets, sem ler conteúdo):** **204** ocorrências em **55** arquivos (top: `00.05_Constituicao` 34×, `01.6.06_Regulatorio` 25×, `01.4.01_Core` 20×, `00.04_Convencoes` 17×, `00.06_FluxoDeTrabalhoESkills` 16×, `01.4.06_ArquiteturaDeProdutos` 16×, mais escapes `\` em links `03.2.03.*`).
- **Wikilinks com caminho completo (fora do padrão curto):** **24** ocorrências em `02_Tatico/02.06_Projetos/`, `02.07_Playbooks/` e `02.08_PDCA/`.
- **Links legítimos para arquivo frio (`99.x`):** 13 ocorrências (`99.00_mapa`, `99.1.2.04_LivroRazaoCompleto_2026-12-03`, `99.2.00_mapa`, `99.4.00_ReferenciasCientificas`, `99.6.01_ArtigoPerdao`) — **preservar**.

---

## 3. Decisões prévias do fundador (aprovar antes de executar)

Antes de rodar as edições, confirmar estas **7 decisões curtas**:

- **D1 — Duplicação `AGENTS.md` × `.agent/rules/00-governanca-vault.md`:**
  - *Opção A (recomendada, menor custo de tokens):* manter o texto integral somente em `AGENTS.md` e transformar `.agent/rules/00-governanca-vault.md` em ponteiro `trigger: always_on` de ~5 linhas determinando leitura/obediência a `AGENTS.md` (evita injeção duplicada de ~1.100 tokens/turno).
  - *Opção B:* espelhar exatamente o conteúdo de `AGENTS.md` em `.agent/rules/00-governanca-vault.md` (caso alguma ferramenta leia só `.agent/rules/`).
- **D2 — Estratégia de Nível 1 (economia de tokens):**
  - *Opção A (recomendada):* criar um cartão ultracompacto `00_Nucleo/00.07_ResumoOperacional.md` (~2.500–3.500 ch / ~800 tokens) com apenas: entidade/categoria, oferta e preços-chave, públicos prioritários, promessa segura + 5 vedações absolutas, Métrica Norte e links para os arquivos donos. `AGENTS.md` carrega esse cartão no Nível 1 no lugar de `01.01_Identidade.md` (14,2k ch), economizando **~2.700 tokens em toda sessão** e entregando os guardrails que hoje faltam no Nível 1.
  - *Opção B:* manter `01.01_Identidade.md` no Nível 1 e adicionar uma seção `## Síntese decisória` no topo dela (~25 linhas), instruindo agentes operacionais a ler apenas as primeiras 40 linhas.
- **D3 — Destino de `01.0_mapa.md` na raiz:** A `ADR-002` descarta `01.0_mapa`. Confirmar se deve ser movido para `99_Arquivo/99.5_BackupAntigo/` (após trocar todos os links para `[[00.00_mapa]]`).
- **D4 — Prefixo numérico de `02.06_Projetos`, `02.07_Playbooks` e `02.08_PDCA`:** Renomear os arquivos internos de `02.3.*`/`02.4.*`/`02.5.*` para `02.6.*`/`02.7.*`/`02.8.*` (alinhando com as pastas) ou manter os prefixos atuais e registrar exceção em `00.03_Convencoes.md`.
- **D5 — `01.11_BusinessModel.md` (slot ausente):** Criar um arquivo mínimo `status: validado` (só para fechar os 7 links quebrados) ou remover os wikilinks substituindo por texto `[Slot: 01.11_BusinessModel]` conforme `ADR-002` ("alternativa descartada: arquivos físicos vazios para slots").
- **D6 — Pastas `logos/` vs `ativos/logos/` em `02_Tatico/02.09_Brand/`:** Confirmar qual subpasta é a definitiva para preencher o `[Slot: caminho definitivo da pasta de ativos de design]` em `02.03_DesignSystem.md` e `00.05_Decisoes.md` (ADR-001).
- **D7 — Contradições de negócio/compliance (ver Fase 5):** Confirmar o valor correto em cada item (Comunidade 1 vs 2, Zonas 3 vs 4, Assinatura oficial, `ADPF 1.316` no Marco Civil, workshops R$ 69/89 vs R$ 67/87, 150 pts para sessão 1-a-1 independente, 14 vs 15 videoaulas B2H, matemática da tabela B2B `10–49` vidas).

---

## 4. Arquivos exatos que serão lidos/editados

**Governança e raiz:**
- `AGENTS.md`
- `.agent/rules/00-governanca-vault.md`
- `01.0_mapa.md` (mover para backup conforme D3)
- `PROJECT_STATE.md` (compactar em estado atual enxuto)

**`00_Nucleo/`:**
- `00.00_mapa.md`, `00.01_Agentes.md`, `00.02_IndiceDePerguntas.md`, `00.03_Convencoes.md`, `00.04_Glossario.md`, `00.05_Decisoes.md`, `00.06_LivroRazao.md` (+ opcional `00.07_ResumoOperacional.md` se D2 = A)

**`01_Estrategia/`:**
- `01.00_mapa.md`, `01.01_Identidade.md`, `01.02_Core.md`, `01.03_TamanhoDeMercado.md`, `01.04_Concorrencia.md`, `01.05_Publicos.md`, `01.06_Portfolio.md`, `01.07_Posicionamento.md`, `01.08_Jornada.md`, `01.09_Engajamento.md`, `01.10_CadeiaDeValor.md`, `01.12_Regulatorio.md`

**`02_Tatico/`:**
- `02.00_mapa.md`, `02.01_Analytics.md`, `02.02_Governanca.md`, `02.03_DesignSystem.md`, `02.04_DiretrizDeComunicacao.md`, `02.05_Organograma.md`
- `02.06_Projetos/`: `02.3.00_mapa.md`, `02.3.01_PortfolioDeIniciativas.md`, `02.3.02_AlocacaoDeProjetosEDACI.md`, `02.3.03_FornecedoresEParceiros.md`, `02.3.04_BacklogLancamento.md`
- `02.07_Playbooks/`: `02.4.00_mapa.md`, `02.4.01_SOP_Template.md`
- `02.08_PDCA/`: `02.5.00_mapa.md`, `02.5.01_PDCA_CicloInicial.md`

**`03_Operacional/` (nomes + mapas + substituição determinística de links):**
- Renomear `03.00_mapa*.md` → `03.00_mapa.md`
- Renomear `03.01_HotStateSnapshots*.md` → `03.01_HotStateSnapshots.md`
- Renomear `03.8_PlanosDeExecucao/03.8.02_PROJ-01_TabelaMestraLinks.md.md` → `03.8.02_PROJ-01_TabelaMestraLinks.md`
- Os 21 arquivos `*_mapa.md` listados em `03_Operacional/`
- Script determinístico (Python) apenas para trocar wikilinks legados/backup pelos equivalentes ativos nos 55 arquivos não-mapa afetados de `03_Operacional/`

**`auditoria/`:**
- `auditoria/checagens/caminhos.py`
- `auditoria/regras.json`
- `auditoria/README.md`

---

## 5. Tarefas executáveis (em ondas)

### Fase 1 — Higiene de nomes e desbloqueio estrutural (pré-requisito dos links)

- [x] 1.1 Renomear `03_Operacional/03.00_mapa*.md` → `03_Operacional/03.00_mapa.md`.
- [x] 1.2 Renomear `03_Operacional/03.01_HotStateSnapshots*.md` → `03_Operacional/03.01_HotStateSnapshots.md`.
- [x] 1.3 Renomear `03_Operacional/03.8_PlanosDeExecucao/03.8.02_PROJ-01_TabelaMestraLinks.md.md` → `03_Operacional/03.8_PlanosDeExecucao/03.8.02_PROJ-01_TabelaMestraLinks.md`.
- [x] 1.4 Conforme **D4**, decidir e (se aprovado) renomear `02.3.*`/`02.4.*`/`02.5.*` em `02.06_Projetos/`, `02.07_Playbooks/` e `02.08_PDCA/` para `02.6.*`/`02.7.*`/`02.8.*`.
- [x] 1.5 Conforme **D3**, arquivar `01.0_mapa.md` (só após concluir Fase 3).

### Fase 2 — Alinhamento de regras, governança e economia de tokens

- [x] 2.1 Sincronizar `.agent/rules/00-governanca-vault.md` com `AGENTS.md` conforme **D1** (recomendado: ponteiro `always_on` de ~5 linhas para evitar cobrança duplicada de tokens).
- [x] 2.2 Unificar a **regra de precedência** entre `AGENTS.md`, `00.01_Agentes.md` e `00.03_Convencoes.md` (§"Protocolo de alimentação de agentes", item 5): dono único prevalece; `01.12_Regulatorio` rege limites legais; `00.03_Convencoes` rege normas do cofre.
- [x] 2.3 Corrigir em `00.03_Convencoes.md`:
  - Descrição real do Nível 1 conforme **D2** (não atribuir oferta/públicos/guardrails/métricas a `01.01_Identidade`).
  - Formato único de `revisado` (`DD/MM/YYYY` ou `DD/MM/YYYY HH:MM` — adotar um só padrão em todo o vault).
  - Lista oficial de `tipo` (incluir `referencia` e `slot` ou migrar os arquivos existentes para `conteudo`/`registro`).
  - Destino exato de registro de planos executados (alinhar `AGENTS.md` com `00.03_Convencoes`: `99_Arquivo/99.6_PlanosExecutados/99.6.00_mapa.md` ou `99.00_mapa.md`).
  - Registrar `02_Tatico/02.09_Brand/` como ativo de apoio isento de numeração `NN.NN` nos subdiretórios (e excluir `node_modules/` de varreduras/mapas).
  - Remover instrução de que "`AGENTS.md` espelha `.agent/rules/...`" se **D1 = Opção A**.
- [x] 2.4 Atualizar `00.01_Agentes.md`:
  - Resolver contradição do **escritor único** vs. escrita restrita de agentes operacionais em `03_Operacional/` e propagar a mesma redação para a seção de governança dos mapas.
  - Definir `[NOME_DO_AGENTE]` (ou formalizar o nome do papel, ex.: `Agente Escritor`).
  - Substituir o `[Slot]` da tabela de Reading Packs por pacotes enxutos por função (**Marketing/Copy**, **Produto/Tech**, **Conteúdo/Dossiês**, **Jurídico**, **Vendas B2B**, **Escritor do Cofre**), listando arquivos específicos e, para arquivos >15k ch, **seções-alvo**.
- [x] 2.5 Implementar **D2** (criar `00_Nucleo/00.07_ResumoOperacional.md` de ~3k ch e atualizar `AGENTS.md`, `00.00_mapa.md`, `00.01_Agentes.md` e `00.02_IndiceDePerguntas.md`, **ou** adicionar síntese curta no topo de `01.01_Identidade.md`).
- [x] 2.6 Adicionar bloco curto `## Síntese decisória` (5–10 linhas, conforme princípio 3 de `00.03_Convencoes.md`) no topo dos 6 arquivos mais pesados para leitura seletiva: `01.02_Core.md`, `01.04_Concorrencia.md`, `01.05_Publicos.md`, `01.06_Portfolio.md`, `01.12_Regulatorio.md` e `02.04_DiretrizDeComunicacao.md`.
- [x] 2.7 Compactar `PROJECT_STATE.md` (atualmente 44,8 KB) para um resumo ativo de continuidade (<6 KB), movendo histórico antigo apenas mediante autorização (ou mantendo link/resumo).

### Fase 3 — Padronização dos 23 mapas legados e reparo de todos os wikilinks ativos

**Tabela de conversão determinística (nomes antigos → ativos):**

| Alvo legado / backup | Alvo ativo correto |
| :--- | :--- |
| `99_Arquivo/99.5_BackupAntigo/00_NucleoBackup/00.00_mapa` | `00.00_mapa` |
| `99_Arquivo/99.5_BackupAntigo/01_EstrategiaBackup/01.00_mapa` | `01.00_mapa` |
| `99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.00_mapa` | `02.00_mapa` |
| `99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.3_IniciativasEProjetos/02.3.00_mapa` | `02.3.00_mapa` *(ou `02.6.00_mapa` se D4)* |
| `99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.3_IniciativasEProjetos/02.3.02_AlocacaoDeProjetosEDACI` | `02.3.02_AlocacaoDeProjetosEDACI` |
| `99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.3_IniciativasEProjetos/02.3.03_FornecedoresEParceiros` | `02.3.03_FornecedoresEParceiros` |
| `99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.4_PlaybooksESOPs/02.4.00_mapa` | `02.4.00_mapa` *(ou `02.7.00_mapa` se D4)* |
| `99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.4_PlaybooksESOPs/02.4.01_SOP_Template` | `02.4.01_SOP_Template` |
| `99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.5_CiclosPDCA/02.5.00_mapa` | `02.5.00_mapa` *(ou `02.8.00_mapa` se D4)* |
| `99_Arquivo/99.5_BackupAntigo/02_TaticoBackup/02.5_CiclosPDCA/02.5.01_PDCA_CicloInicial` | `02.5.01_PDCA_CicloInicial` |
| `01.0_mapa` | `00.00_mapa` |
| `00.01_ContextoDoProjeto` | `01.01_Identidade` |
| `00.02_Agentes` | `00.01_Agentes` |
| `00.03_IndiceDePerguntas` | `00.02_IndiceDePerguntas` |
| `00.04_Convencoes` | `00.03_Convencoes` |
| `00.05_Constituicao` | `01.12_Regulatorio` *(limites/claims)* ou `01.01_Identidade` *(propósito)* — ou `00.07_ResumoOperacional` se D2 = A |
| `00.06_FluxoDeTrabalhoESkills` | Texto sem link *(descartado na ADR-002)* ou `00.03_Convencoes` |
| `00.07_LivroRazao` | `00.06_LivroRazao` |
| `00.08_RegistroDeDecisoesADR` | `00.05_Decisoes` |
| `00.09_GlossarioETaxonomia` | `00.04_Glossario` |
| `01.1.02_Problema` | `01.01_Identidade` |
| `01.2.00_mapa`, `01.3.00_mapa`, `01.4.00_mapa`, `01.5.00_mapa`, `01.6.00_mapa` | `01.00_mapa` |
| `01.3.01_PublicosEVPC` / `01.3.01_PublicosEVPCBackup` | `01.05_Publicos` |
| `01.3.02_BusinessModel` / `01.11_BusinessModel` | Conforme **D5** |
| `01.3.03_Portfolio` / `01.3.03_PortfolioBackup` | `01.06_Portfolio` |
| `01.3.05_Posicionamento` | `01.07_Posicionamento` |
| `01.4.01_Core` | `01.02_Core` |
| `01.4.02_Jornada` | `01.08_Jornada` |
| `01.4.06_ArquiteturaDeProdutos` | `01.06_Portfolio` |
| `01.5.02_Governanca` | `02.02_Governanca` |
| `01.5.03_Dados` | `02.02_Governanca` |
| `01.5.04_PropriedadeIntelectual` | `01.02_Core` |
| `01.6.01_CenariosBackup` | `01.03_TamanhoDeMercado` |
| `01.6.03_GoToMarket` / `01.6.03_GoToMarketBackup` | `01.10_CadeiaDeValor` |
| `01.6.04_Orcamento` | Conforme **D5** *(ou `01.06_Portfolio` / `[Slot]`)* |
| `01.6.05_Metricas` / `01.6.05_MetricasBackup` | `02.01_Analytics` |
| `01.6.06_Regulatorio` / `01.6.06_RegulatorioBackup` | `01.12_Regulatorio` |
| `02.1.00_mapa`, `02.2.00_mapa` | `02.00_mapa` |
| `02.1.01_DiretrizesDeComunicacao` / `02.04_DiretrizComunicacao` | `02.04_DiretrizDeComunicacao` |
| `02.1.04_Comunidade` | `01.02_Core` |
| `02.2.01_OrganogramaETopologia` | `02.05_Organograma` |
| `02.2.02_OKRsEKPIsCicloAtual` | `02.01_Analytics` |
| `01.1.03_ExperimentosEValidacao`, `01.2.06_ProfitPool`, `01.5.01_MakeOrBuy` | Remover link e marcar `[Slot]` *(arquivos fora do vault ativo)* |

- [x] 3.1 Substituir os **63 links de backup** e corrigir os **links quebrados** em `00_Nucleo/` (7 arq.), `01_Estrategia/` (12 arq.) e `02_Tatico/` (raiz + `02.06`–`02.08`).
- [x] 3.2 Converter os **24 wikilinks de caminho completo** em `02.06_Projetos/`, `02.07_Playbooks/` e `02.08_PDCA/` para wikilinks curtos (`[[NomeDoArquivo]]`).
- [x] 3.3 Atualizar `03.00_mapa.md` corrigindo os 3 links de backup e os rótulos de pasta reais (`03.2_ProdutoConteudo/`, `03.3_JuridicoCompliance/`, `03.5_VendasEParcerias/`, `03.7_AtendimentoEComunidade/`).
- [x] 3.4 Migrar os **23 mapas legados** (3 em `02_Tatico/02.06–02.08` e 20 em `03_Operacional/03.1–03.8`) para o padrão enxuto de **3 seções fixas** (`Resumo e escopo`, `Organização do conhecimento`, `Histórico de alterações`) definido em `00.03_Convencoes.md`, trocando todos os links legados/backup pelos ativos. *(Economia estimada: ~40k ch / ~10k tokens em mapas.)*
- [x] 3.5 Atualizar `02.05_Organograma.md` e os slots `02.3.01–03`, `02.4.01`, `02.5.01` para o padrão vigente (sem referências a `F1–F4`/`E1–E14` nem arquivos legados/backup).
- [x] 3.6 Rodar script Python determinístico de substituição em lote nos **55 arquivos não-mapa de `03_Operacional/`** (204 links quebrados + 14 links de backup + escapes `\`), revisando o diff em amostra antes de confirmar — **sem** alterar texto de conteúdo ou relatos protegidos.
- [x] 3.7 Atualizar `00.00_mapa.md` e `02.00_mapa.md` para referenciar `02.09_Brand/` (ativos visuais e motor editorial) e preencher `[Slot: caminho definitivo da pasta de ativos de design]` em `02.03_DesignSystem.md` e `00.05_Decisoes.md` (conforme **D6**).
- [x] 3.8 Conforme **D5**, tratar as 7 referências a `[[01.11_BusinessModel]]`.

### Fase 4 — Correção de metadados (frontmatter YAML) e pequenos defeitos textuais

- [x] 4.1 `00_Nucleo/00.02_IndiceDePerguntas.md`: ajustar `tipo` (`norma` conforme `00.03_Convencoes.md`) e atualizar linha de `02.02_Governanca` (3 zonas vs. 4 zonas após D7) e `02.04_DiretrizDeComunicacao`.
- [x] 4.2 `00_Nucleo/00.04_Glossario.md`: remover a palavra solta `revisado` na linha 8 (dentro de `resumo: |-`).
- [x] 4.3 `01_Estrategia/01.01_Identidade.md`: corrigir typo `carreirae o medo` (linha 62), consolidar parágrafo duplicado de `Missão` (linhas 100–102) e inserir linha em branco antes de `## Assinatura de marca` (linha 123).
- [x] 4.4 `01_Estrategia/01.02_Core.md`: corrigir `** Videoaulas**` (linha 34), `1sob o conceito..._` (linha 81) e remover `(veio do 02.1.04 comunidadade)` do heading (linha 139).
- [x] 4.5 `01_Estrategia/01.05_Publicos.md`: corrigir `# # Públicos` (linha 18).
- [x] 4.6 `01_Estrategia/01.07_Posicionamento.md`: corrigir referência duplicada a `[[01.01_Identidade]]` e aspa solta `"` (linha 33).
- [x] 4.7 `01_Estrategia/01.08_Jornada.md`: corrigir `revisado: 1712/2026` → `17/12/2026` (linha 6).
- [x] 4.8 `01_Estrategia/01.09_Engajamento.md`: remover tag `tatico` (arquivo está em `01_Estrategia`).
- [x] 4.9 `01_Estrategia/01.10_CadeiaDeValor.md`: remover `[[]]` solto (linha 15) e corrigir tag `cadeiadevaloor` → `cadeiadevalor` (linha 11).
- [x] 4.10 `01_Estrategia/01.12_Regulatorio.md`: corrigir `Vetas científicas` → `Vedações científicas` (linha 144).
- [x] 4.11 Padronizar `revisado` em todos os arquivos editados conforme o formato definido no item 2.3.

### Fase 5 — Resolução de contradições de negócio, métricas e compliance (após **D7**)

- [x] 5.1 **Comunidade (1 vs. 2 ambientes):** Atualizar `01.04_Concorrencia.md` (linhas 55 e 80) para refletir **dois ambientes separados (`Comunidade B2C` e `Comunidade B2H`)**, alinhado a `00.04_Glossario`, `01.02_Core`, `01.06_Portfolio`, `01.08_Jornada`, `01.12_Regulatorio` e `02.04_DiretrizDeComunicacao`.
- [x] 5.2 **Zonas de dados (3 vs. 4):** Alinhar `01.12_Regulatorio.md` (linha 48) com `02.02_Governanca.md` (3 zonas isoladas) — ou vice-versa, validando com `03.1.09_ArquiteturaBancoECompliance.md`.
- [x] 5.3 **Assinatura oficial da marca:** Unificar `01.01_Identidade.md` (linha 125: *"equilíbrio do corpo e da mente"*) e `02.04_DiretrizDeComunicacao.md` (linha 24: *"seu equilíbrio interno"*).
- [x] 5.4 **Conflito de citação `ADPF 1.316`:** Verificar e corrigir `01.12_Regulatorio.md` (linha 180 cita `ADPF 1.316` para art. 19 do Marco Civil, enquanto `00.06_LivroRazao.md` `P13-N03` cita `ADPF 1.316` para suspensão de multas da NR-1 até 24/12/2026).
- [x] 5.5 **Prazo de notificação LGPD:** Harmonizar `01.12_Regulatorio.md` (linha 188: *"3 dias úteis vs. 20 dias ou 3 meses"*) com `00.06_LivroRazao.md` (linha 84: *"6 dias úteis APP / 3 dias úteis geral"*).
- [x] 5.6 **Workshops, conversão e ARR (`02.01_Analytics` × `01.06_Portfolio` × `01.03_TamanhoDeMercado`):** Corrigir `R$ 67 a R$ 87` → `R$ 69 a R$ 89` em `02.01_Analytics.md` (linha 80); alinhar referência de conversão (`10,7%` vs `>= 12%`) e conferir diferença entre SOM Base (`R$ 4,6M / 10,8M / 18,9M`) e ARR Base (`R$ 3,0M / 10M / 20M`).
- [x] 5.7 **Nomeação da indicação B2H:** Alinhar `Convite de Cortesia` (`01.12_Regulatorio.md` linha 86) com `Indicação sem contrapartida` (`00.04_Glossario.md`, `01.09_Engajamento.md`, `02.04_DiretrizDeComunicacao.md`).
- [x] 5.8 **Pontos por sessão 1-a-1 independente:** Revisar linha 30 de `01.09_Engajamento.md` (150 pts por *"sessão individual com especialista"*) frente à independência e compartilhamento zero de dados exigidos em `01.12_Regulatorio.md` (linha 27).
- [x] 5.9 **Contagem de videoaulas B2H (14 vs. 15):** Unificar `01.02_Core.md` / `01.06_Portfolio.md` (`14 videoaulas`) e `01.09_Engajamento.md` (`14 emoções somadas à videoaula de Estresse Clínico`).
- [x] 5.10 **Estatística B2H (`52%` vs `52,5%`):** Alinhar `02.04_DiretrizDeComunicacao.md` (linha 136) com `01.05_Publicos.md` e `00.06_LivroRazao.md` (`52,5%`).
- [x] 5.11 **Conferência matemática da tabela B2B (`01.06_Portfolio.md` linha 92):** Validar faixa `10 a 49` vidas (`R$ 358,80/ano` × 10–49 = `R$ 3.588 – R$ 17.581`, tabela exibe `R$ 4,1k – R$ 20,3k`).

### Fase 6 — Atualização da auditoria determinística e verificação final (custo zero de tokens)

- [x] 6.1 Atualizar `auditoria/checagens/caminhos.py`: trocar `00_Nucleo/00.02_Agentes.md` → `00_Nucleo/00.01_Agentes.md` e `00.05_Constituicao` → `00.07_ResumoOperacional` (ou `01.01_Identidade`, conforme **D2**).
- [x] 6.2 Atualizar `auditoria/regras.json`: adicionar `02_Tatico/02.09_Brand/` em `prefixos_sem_mapa` e `excluir_acionabilidade_prefixos`, ignorar `node_modules/`, revisar `placeholders` (`F3/E9`, `slot`) e atualizar `auditoria/README.md`.
- [x] 6.3 Executar auditoria Python de wikilinks na pasta ativa (sem tocar `99_Arquivo/`) e confirmar:
  - **0** nomes anômalos (`*`, `.md.md`)
  - **0** links apontando para `99_Arquivo/99.5_BackupAntigo/` ou `*Backup`
  - **0** wikilinks quebrados em `00_Nucleo/`, `01_Estrategia/`, `02_Tatico/`, raiz e todos os mapas de `03_Operacional/`
  - **0** wikilinks quebrados nos arquivos não-mapa de `03_Operacional/` (mantendo apenas os 13 links legítimos `99.x`)
- [x] 6.4 Executar `python3 auditoria/audit.py --stdout` e verificar zero achados `ALTO` de estrutura/pacotes.
- [x] 6.5 Mover este plano concluído de `_planos/` para `99_Arquivo/99.6_PlanosExecutados/` e registrar no índice correspondente (mediante autorização final do fundador).

---

## 6. Critério de conclusão

O vault está pronto para uso operacional quando: (1) `AGENTS.md`, `.agent/rules/00-governanca-vault.md`, `00.01_Agentes.md` e `00.03_Convencoes.md` não tiverem nenhuma instrução contraditória nem duplicação cara de tokens; (2) a verificação automática confirmar zero links de backup e zero links quebrados na pasta ativa; (3) os 23 mapas legados estiverem no padrão enxuto de 3 seções; (4) as 11 contradições da Fase 5 estiverem sanadas; e (5) `python3 auditoria/audit.py --stdout` rodar limpo contra a nova estrutura.
