---
tipo: registro
bloco: Planejamento
status: rascunho
resumo: "Plano de execução cirúrgico da Fase 3: higienização de 01_Estrategia (regra 1-2 páginas), separação estratégico vs. tático, deduplicação da Seção 9 de 00.01_ContextoDoProjeto e correções de mapas/índices."
revisado: 13/12/2026 17:25
tags:
  - plano
  - fase-3
  - estrategia
  - higienizacao
---

# PLAN-20261213-1725 — Higienização de `01_Estrategia` (Fase 3)

## 1. Objetivo e Escopo Fechado

Aplicar o filtro Vault v2.0 (`00_Nucleo/00.04_Convencoes.md`, Seção 2.1) à camada `01_Estrategia` (blocos `01.1` a `01.6`) e à Seção 9 de `00_Nucleo/00.01_ContextoDoProjeto.md`, executando quatro frentes coordenadas:

1. **Enxugamento (Regra de 1–2 páginas):** Reduzir compêndios e referências extensas (~2.500–7.700 palavras) para sínteses decisórias enxutas (~500–1.200 palavras, ~1–2 páginas), preservando integralmente teses, decisões tomadas, números validados e ativos protegidos, e movendo os textos/pesquisas extensas originais para `99_Arquivo/99.5_BackupEstrategiaMercado/` (**sobrescrevendo** os backups existentes quando houver colisão de nome).
2. **Separação Estratégico vs. Tático/Operacional:** Extrair mecânicas táticas, clusters de campanha, regras de execução e checklists operacionais misturados em `01_Estrategia`, direcionando-os para os arquivos e `[Slot]`s exatos em `02_Tatico` (e `03_Operacional` quando aplicável), preservando a integridade estrutural dos `[Slot]`s.
3. **Deduplicação Cirúrgica de `00.01_ContextoDoProjeto.md` (Seção 9):** Condensar os itens `9.1` a `9.11` mantendo **Seções 1–8 e 10 100% intactas**, reconciliando antes os 5 estágios em `01.4.01_Core.md`, migrando/avaliando as 7 hipóteses em `01.1.03_ExperimentosEValidacao.md` e corrigindo a contradição de uso de IA (que também aparece em `01.5.02`, `01.5.03` e `01.6.02`).
4. **Correções de Mapas, Índices, `status:` e Propagação:** Corrigir wikilinks legados (incluindo `01.5.00_mapa.md` L57 e `01.4.02`–`01.4.05`), padronizar `status:` no frontmatter YAML de toda a `01_Estrategia` e `00.01`, atualizar mapas (`01.00` a `01.6.00`, `99.5.00`, `99.00`), sincronizar `00.03_IndiceDePerguntas.md`, registrar ADR (`00.08`) e atualizar `PROJECT_STATE.md`.

**Fora de escopo:** Não alterar `00_Nucleo/00.05_Constituicao.md`, textos das emoções (`03.2.03`), roteiros (`03.2.04`), dossiês (`03.2.08`), eBooks (`03.2.07`) ou questionários (`03.2.01`). Não alterar o conteúdo das Seções 1–8 e 10 de `00.01_ContextoDoProjeto.md`.

---

## 2. Lista Fechada de Arquivos para Leitura e Edição

### 2.1. Leitura Obrigatória Inicial (Governança)
- `01.0_mapa.md`
- `00_Nucleo/00.05_Constituicao.md`
- `00_Nucleo/00.04_Convencoes.md`
- `00_Nucleo/00.03_IndiceDePerguntas.md`
- `00_Nucleo/00.07_LivroRazao.md` *(consulta pontual apenas se validar IDs `Pxx-Nyy`)*

### 2.2. Arquivos de `01_Estrategia` a Ler/Editar
- **Mapas (7):** `01_Estrategia/01.00_mapa.md`, `01.1.00_mapa.md`, `01.2.00_mapa.md`, `01.3.00_mapa.md`, `01.4.00_mapa.md`, `01.5.00_mapa.md`, `01.6.00_mapa.md`
- **Bloco `01.1_Fundacao` (3):** `01.1.01_Origem.md`, `01.1.02_Problema.md`, `01.1.03_ExperimentosEValidacao.md`
- **Bloco `01.2_Mercado` (6):** `01.2.01_Panorama.md`, `01.2.02_TamanhoDeMercado.md`, `01.2.03_Concorrencia.md`, `01.2.04_ValueChain.md`, `01.2.05_Moat.md`, `01.2.06_ProfitPool.md`
- **Bloco `01.3_NegocioEMarca` (5):** `01.3.01_PublicosEVPC.md`, `01.3.02_BusinessModel.md`, `01.3.03_Portfolio.md`, `01.3.04_Identidade.md`, `01.3.05_Posicionamento.md`
- **Bloco `01.4_Solucao` (6):** `01.4.01_Core.md`, `01.4.02_Jornada.md`, `01.4.03_Retencao.md`, `01.4.04_Analytics.md`, `01.4.05_Roadmap.md`, `01.4.06_ArquiteturaDeProdutos.md`
- **Bloco `01.5_Infraestrutura` (4):** `01.5.01_MakeOrBuy.md`, `01.5.02_Governanca.md`, `01.5.03_Dados.md`, `01.5.04_PropriedadeIntelectual.md`
- **Bloco `01.6_GovernancaEDirecao` (6):** `01.6.01_Cenarios.md`, `01.6.02_Riscos.md`, `01.6.03_GoToMarket.md`, `01.6.04_Orcamento.md`, `01.6.05_Metricas.md`, `01.6.06_Regulatorio.md`

### 2.3. Arquivos em Outras Camadas a Editar / Criar / Sobrescrever
- **Núcleo:** `00_Nucleo/00.01_ContextoDoProjeto.md`, `00_Nucleo/00.03_IndiceDePerguntas.md`, `00_Nucleo/00.08_RegistroDeDecisoesADR.md`
- **Tático (atualizar `Insumos necessários` ou histórico em `[Slot]`s / arquivos receptores, sem quebrar regra de `[Slot]`):**
  - `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md` (`[Slot]`)
  - `02_Tatico/02.1_DiretrizesEDesign/02.1.03_Engajamento.md`
  - `02_Tatico/02.2_OrganizacaoEMetas/02.2.01_OrganogramaETopologia.md` (`[Slot]`)
  - `02_Tatico/02.2_OrganizacaoEMetas/02.2.02_OKRsEKPIsCicloAtual.md` (`[Slot]`)
  - `02_Tatico/02.3_IniciativasEProjetos/02.3.01_PortfolioDeIniciativas.md` (`[Slot]`)
  - `02_Tatico/02.3_IniciativasEProjetos/02.3.03_FornecedoresEParceiros.md` (`[Slot]`)
  - `02_Tatico/02.5_CiclosPDCA/02.5.01_PDCA_CicloInicial.md` (`[Slot]`)
- **Operacional (referenciamento de insumos nos `[Slot]`s correspondentes):**
  - `03_Operacional/03.1_ProdutoTecnologia/03.1.02_Specs.md` (`[Slot]`)
  - `03_Operacional/03.3_JuridicoCompliance/03.3.01_TermosEPrivacidade.md` (`[Slot]`)
  - `03_Operacional/03.3_JuridicoCompliance/03.3.02_AnexoConformidadeNR1.md` (`[Slot]`)
  - `03_Operacional/03.3_JuridicoCompliance/03.3.03_ChecklistsCompliance.md` (`[Slot]`)
  - `03_Operacional/03.4_Marketing/03.4.01_CalendarioEditorial.md` (`[Slot]`)
  - `03_Operacional/03.4_Marketing/03.4.02_CampanhasECopys.md` (`[Slot]`)
  - `03_Operacional/03.5_VendasEParcerias/03.5.01_PlaybookComercialB2B.md` (`[Slot]`)
  - `03_Operacional/03.5_VendasEParcerias/03.5.03_PipelineParcerias.md` (`[Slot]`)
- **Arquivo (`99_Arquivo/99.5_BackupEstrategiaMercado/` — sobrescritas e novos backups):**
  - Sobrescrever: `01.1.02_Problema_Backup.md`, `01.2.03_ValueChainBackup.md`, `01.2.05_MoatBackup.md`, `01.2.06_ConcorrenciaBackup.md`, `01.2.07_TamanhoDeMercadoBackup.md`, `01.6.01_CenariosBackup.md`, `01.6.03_GoToMarketBackup.md`, `01.6.05_MetricasBackup.md`, `01.6.06_RegulatorioBackup.md`
  - Criar novos backups pré-enxugamento: `01.3.01_PublicosEVPCBackup.md`, `01.3.03_PortfolioBackup.md`, `01.4.01_CoreBackup.md`, `01.4.06_ArquiteturaDeProdutosBackup.md`
  - Mapas de Arquivo: `99_Arquivo/99.5_BackupEstrategiaMercado/99.5.00_mapa.md`, `99_Arquivo/99.00_mapa.md`
- **Raiz e Auditoria:** `PROJECT_STATE.md`, `auditoria/audit.py` (execução de checagem)

---

## 3. Decisões Recomendadas (Resumo por Bloco)

### 3.1. Filtro Vault v2.0 & Enxugamento (`01_Estrategia`)

| Arquivo atual | Palavras | Recomendação | Meta pós-corte | Destino integral em `99_Arquivo/99.5_BackupEstrategiaMercado/` |
| :--- | ---: | :--- | :--- | :--- |
| `01.1.01_Origem.md` | 927 | **Manter intacto** (voz autoral protegida, ~2 págs) + `status: validado` | ~927 | Manter `01.1.01_OrigemBackup.md` existente |
| `01.1.02_Problema.md` | 1.696 | **Enxugar levemente** (reduzir tabela longa de 30 refs para top IDs + link `00.07_LivroRazao`) | ~950–1.100 | **Sobrescrever** `01.1.02_Problema_Backup.md` |
| `01.1.03_ExperimentosEValidacao.md` | 203 | **Tirar de `[Slot]` (Recomendado)** para receber as 7 hipóteses de `00.01` §9.6 + marcador `[Slot]` interno para desenhos/resultados `F2/E4B` | ~450–600 | N/A |
| `01.2.01_Panorama.md` | 699 | **Manter** (~1,5 pág) + reconciliar faixa de preço (`R$ 690–890` / workshops `R$ 67–87` com ponteiro `01.3.03`) + `status: validado` | ~680–720 | Manter `01.2.01_PanoramaBackup.md` existente |
| `01.2.02_TamanhoDeMercado.md` | 7.564 | **Enxugar drasticamente** (manter Quadro Executivo TAM/SAM/SOM, definições, premissas-chave, reconciliação sem dupla contagem e limites) | ~700–950 | **Sobrescrever** `01.2.07_TamanhoDeMercadoBackup.md` |
| `01.2.03_Concorrencia.md` | 4.595 | **Enxugar drasticamente** (manter Quadro Executivo, 7 categorias B2C/B2B, matriz sintética de lacunas e implicações práticas) | ~750–1.000 | **Sobrescrever** `01.2.06_ConcorrenciaBackup.md` |
| `01.2.04_ValueChain.md` | 2.831 | **Enxugar** (manter diagrama Mermaid, tabela comparativa dos 8 arquétipos e síntese por frente; remover prosa duplicada da Seção 2 e refs longas) | ~650–850 | **Sobrescrever** `01.2.03_ValueChainBackup.md` |
| `01.2.05_Moat.md` | 3.351 | **Enxugar** (manter Quadro Executivo 6/12/12+m, tabela de ativos difíceis vs. paridade obrigatória e principais riscos de erosão) | ~650–850 | **Sobrescrever** `01.2.05_MoatBackup.md` |
| `01.2.06_ProfitPool.md` | 221 | **Manter como `[Slot]`** (`F2/E4C`) + `status: pendente` | ~221 | Manter `01.2.02_ProfitPoolBackup.md` existente |
| `01.3.01_PublicosEVPC.md` | 3.944 | **Enxugar + Separar Tático** (manter ordem de entrada, nichos, síntese de dores/argumentos e matriz VPC estratégica enxuta; mover copy/ganchos/clusters de `5.1.1 D` para Tático/backup) | ~900–1.150 | **Criar** `01.3.01_PublicosEVPCBackup.md` |
| `01.3.02_BusinessModel.md` | 301 | **Manter como `[Slot]`** (`F2/E5`, preservando nota do founder) + `status: pendente` | ~301 | N/A |
| `01.3.03_Portfolio.md` | 2.529 | **Enxugar moderadamente** (preservar integralmente escada de ofertas, preços, fronteiras anti-interpolação e matriz AOV; condensar texto repetitivo e alinhar §9 com `01.4.05` / `02.3`) | ~1.200–1.500 | **Criar** `01.3.03_PortfolioBackup.md` |
| `01.3.04_Identidade.md` | 1.153 | **Manter intacto** (manifesto autoral protegido) + `status: validado` | ~1.153 | N/A |
| `01.3.05_Posicionamento.md` | 657 | **Manter** (~1,5 pág) + `status: validado` | ~657 | N/A |
| `01.4.01_Core.md` | 3.371 | **Proteger ativo de produto + Reconciliar 5 estágios** (enxugar apenas prosa redundante em §1–2; manter tabelas das 14 emoções e 24 itens intactas; incluir os 5 estágios na §5.4) | ~2.700–3.000 *(exceção de ativo de produto)* | **Criar** `01.4.01_CoreBackup.md` |
| `01.4.02_Jornada.md` | 752 | **Manter** (~1,5 pág) + corrigir link L13 e pipes na tabela L48–49 + `status: validado` | ~752 | N/A |
| `01.4.03_Retencao.md` | 544 | **Manter** (~1 pág) + remover pontuação exata duplicada (apontar `02.1.03_Engajamento`) + corrigir link L15 + `status: validado` | ~500 | N/A |
| `01.4.04_Analytics.md` | 523 | **Manter** (~1 pág) + corrigir link L15 + `status: validado` | ~523 | N/A |
| `01.4.05_Roadmap.md` | 587 | **Manter** (~1 pág) + corrigir link L15 + `status: validado` | ~587 | N/A |
| `01.4.06_ArquiteturaDeProdutos.md` | 2.646 | **Enxugar** (manter Declaração de Intenção §1 e Matriz dos 24 itens §2 com células telegráficas; enxugar §3 apontando execução de roteiro/dossiê para `03.2.06.01` e `03.2.08.01`) | ~1.200–1.500 | **Criar** `01.4.06_ArquiteturaDeProdutosBackup.md` |
| `01.5.01_MakeOrBuy.md` | 336 | **Manter** (<1 pág) + `status: validado` | ~336 | N/A |
| `01.5.02_Governanca.md` | 432 | **Manter** (~1 pág) + ajustar diagrama L23 removendo "e IA" da Zona 3 + `status: validado` | ~432 | N/A |
| `01.5.03_Dados.md` | 507 | **Manter** (~1 pág) + alinhar §3 (IA apenas interna, sem dados de usuário) + `status: validado` | ~490 | N/A |
| `01.5.04_PropriedadeIntelectual.md` | 305 | **Manter** (<1 pág) + `status: validado` | ~305 | N/A |
| `01.6.01_Cenarios.md` | 7.202 | **Enxugar drasticamente + Separar Tático** (manter Quadro Executivo 4 cenários, elementos predeterminados e tabela sintética G-01 a G-12; mover cockpit 18 KPIs e rituais para Tático/backup) | ~800–1.050 | **Sobrescrever** `01.6.01_CenariosBackup.md` |
| `01.6.02_Riscos.md` | 807 | **Manter** (~1,5 pág) + corrigir risco de IA na L24 + enxugar §2 apontando `01.6.05` + `status: validado` | ~700 | N/A |
| `01.6.03_GoToMarket.md` | 6.605 | **Enxugar drasticamente + Separar Tático** (manter Quadro Executivo 4 janelas, diagrama, sequência estratégica, regras de parceria com teto 25% e portões de internacionalização) | ~850–1.100 | **Sobrescrever** `01.6.03_GoToMarketBackup.md` |
| `01.6.04_Orcamento.md` | 251 | **Manter como `[Slot]`** (`F2/E5`) + `status: pendente` | ~251 | N/A |
| `01.6.05_Metricas.md` | 5.196 | **Enxugar drasticamente + Separar Tático** (manter Quadro Executivo North Star/12-24-36m, definições/fórmulas essenciais e limites de governança; mover fichas de KPIs e telemetria para Tático/Tech/backup) | ~700–950 | **Sobrescrever** `01.6.05_MetricasBackup.md` |
| `01.6.06_Regulatorio.md` | 7.724 | **Enxugar + Separar Operacional/Tático** (manter Quadro Executivo, 7 princípios, síntese LGPD/NR-1/ECA/GDPR/HIPAA, **Matriz 3/4/5 de Claims + Escala Científica intactas**, guardrails IA/crise e pendências ⚖️; mover cláusulas contratuais detalhadas, checklist de 24 itens e calendário de comitê/treinamento para `03.3`/`02.2`/`02.4`/backup) | ~1.000–1.300 | **Sobrescrever** `01.6.06_RegulatorioBackup.md` |

### 3.2. Mapeamento Exato de Separação Estratégico vs. Tático/Operacional

> **Regra para `[Slot]`s receptores:** Como `02.1.01`, `02.2.01`, `02.2.02`, `02.3.01`, `02.3.03`, `02.5.01`, `03.1.02`, `03.3.01–03.3.03`, `03.4.01–03.4.02` e `03.5.01–03.5.03` são atualmente `tipo: slot` (`00.04_Convencoes` §6.3 — apenas os 4 campos padronizados), **não violar a estrutura do slot**: registrar explicitamente no campo `Insumos necessários` de cada slot receptor o ponteiro para o respectivo arquivo `*Backup.md` em `99.5_BackupEstrategiaMercado/` (onde o texto integral extraído permanece íntegro até a etapa geradora do slot ser rodada).

| Conteúdo extraído de `01_Estrategia` | Origem exata | Natureza | Destino exato na numeração de `02_Tatico` / `03_Operacional` |
| :--- | :--- | :--- | :--- |
| 5 ângulos de copy, 6 ganchos de entrada, 6 clusters de campanha (Médicos) | `01.3.01_PublicosEVPC.md` (§5.1.1 D, L174–182) | Tático de Comunicação / Campanhas | `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md` (`[Slot] F3/E8`) e `03_Operacional/03.4_Marketing/03.4.02_CampanhasECopys.md` (`[Slot]`) |
| Matriz de 8 objeções comerciais com resposta (Médicos) | `01.3.01_PublicosEVPC.md` (§5.1.1 D, L183–192) | Operacional de Vendas / Campanhas | `03_Operacional/03.5_VendasEParcerias/03.5.01_PlaybookComercialB2B.md` (`[Slot]`) e `03.4.02_CampanhasECopys.md` (`[Slot]`) |
| Regras de fluxo de checkout AOV (Bumps/Upsell/Downsell detalhados) e roadmap de entregas | `01.3.03_Portfolio.md` (§7 e §9, L100–134) | Tático de Iniciativas / Funil | Manter visão de escada em `01.3.03`; apontar desdobramento de iniciativas para `02_Tatico/02.3_IniciativasEProjetos/02.3.01_PortfolioDeIniciativas.md` (`[Slot] F3/E11`) |
| Pontos exatos de gamificação (`80 pts`, `1.500/3.500/6.000 pts`, `200 pts`) | `01.4.03_Retencao.md` (§2, L34–36) | Tático de Engajamento | Já tem dono único em `02_Tatico/02.1_DiretrizesEDesign/02.1.03_Engajamento.md` (remover duplicação numérica de `01.4.03`) |
| Regras operacionais de produção de videoaulas e Dossiês B2H | `01.4.06_ArquiteturaDeProdutos.md` (§3, L77–82) | Operacional de Conteúdo | Já detalhado em `03.2.06.01_PlanoConteudo.md` e `03.2.08.01_PlaybookDossies.md` (substituir em `01.4.06` por ponteiro) |
| Cockpit de 18 indicadores e cadências semanais/mensais/trimestrais de reunião | `01.6.01_Cenarios.md` (§9 e §10, L182–206) | Tático de Metas e Auditoria PDCA | `02_Tatico/02.2_OrganizacaoEMetas/02.2.02_OKRsEKPIsCicloAtual.md` (`[Slot] F3/E10`) e `02_Tatico/02.5_CiclosPDCA/02.5.01_PDCA_CicloInicial.md` (`[Slot] F4/E14`) |
| Orçamentos-sinal semanais por canal (Meta/TikTok/Google), regras de pixel/CAPI, tabelas de cachê de influenciadores e custos de eventos (CONARH/Hospitalar/CBDOR) | `01.6.03_GoToMarket.md` (§2 e §3, L47–68) | Tático / Operacional de Marketing | `02_Tatico/02.3_IniciativasEProjetos/02.3.01_PortfolioDeIniciativas.md` (`[Slot] F3/E11`), `03_Operacional/03.4_Marketing/03.4.01_CalendarioEditorial.md` (`[Slot]`) e `03.4.02_CampanhasECopys.md` (`[Slot]`) |
| Lista nominal de corretoras/associações/agregadores e horas de build API/SSO/white-label | `01.6.03_GoToMarket.md` (§4, L69–86) | Tático de Fornecedores / Operacional B2B | `02_Tatico/02.3_IniciativasEProjetos/02.3.03_FornecedoresEParceiros.md` (`[Slot] F2/E5 e F3/E12`) e `03_Operacional/03.5_VendasEParcerias/03.5.03_PipelineParcerias.md` (`[Slot]`) |
| Regras técnicas antifraude MGM (`device fingerprint`, `IP velocity`, `delay 7–14d`, limite 5/mês) | `01.6.03_GoToMarket.md` (§5, L87–92) | Tático de Engajamento / Specs Técnicas | `02_Tatico/02.1_DiretrizesEDesign/02.1.03_Engajamento.md` e `03_Operacional/03.1_ProdutoTecnologia/03.1.02_Specs.md` (`[Slot]`) |
| Fichas granulares de KPIs operacionais (`§2.1–2.8`, `§3.1–3.3`) e instrumentação de telemetria (`§8`) | `01.6.05_Metricas.md` (L43–187, L232–250) | Tático de Metas / Specs Técnicas | `02_Tatico/02.2_OrganizacaoEMetas/02.2.02_OKRsEKPIsCicloAtual.md` (`[Slot] F3/E10`) e `03_Operacional/03.1_ProdutoTecnologia/03.1.02_Specs.md` (`[Slot]`) |
| Cláusulas contratuais B2B/B2H/Parceiros, checklists de 24 obrigações e calendário de treinamento/auditoria | `01.6.06_Regulatorio.md` (§2, §7 e §8, L48–81, L320–389) | Tático Organizacional / Operacional Compliance | `02_Tatico/02.2_OrganizacaoEMetas/02.2.01_OrganogramaETopologia.md` (`[Slot] F3/E9`), `03_Operacional/03.3_JuridicoCompliance/03.3.01_TermosEPrivacidade.md`, `03.3.02_AnexoConformidadeNR1.md` e `03.3.03_ChecklistsCompliance.md` (`[Slot]`s) |

---

## 4. Tarefas Numeradas com Checkboxes (Execução Sequencial)

### Fase A — Pré-requisitos e Correções Estruturais de Conteúdo

- [x] **1.1. Reconciliar os 5 estágios no caminho para a homeostase em `01.4.01_Core.md`**
  - Ler `01_Estrategia/01.4_Solucao/01.4.01_Core.md` (§5.4, L107–113) e `00_Nucleo/00.01_ContextoDoProjeto.md` (§9.1, L118).
  - *Gap verificado:* `01.4.01_Core.md` §5.4 descreve apenas 2 estágios (*Quadro subclínico* e *Quadro patológico*), enquanto `00.01` L118 e `01.3.04_Identidade.md` L38–46 trazem a régua educativa de **5 estágios** (*Homeostase Ativa*, *Desorganização Sistêmica Inicial*, *Adoecimento Agudo*, *Doença Crônica*, *Sobrevivência/Esgotamento*).
  - Salvar cópia íntegra atual em `99_Arquivo/99.5_BackupEstrategiaMercado/01.4.01_CoreBackup.md`.
  - Incorporar a síntese educativa dos 5 estágios em `01.4.01_Core.md` §5.4 (mantendo tom não determinístico e proteção integral das tabelas §3, §4 e §6), enxugar prosa redundante em §1–2, adicionar `status: validado` e registrar no histórico.
  - **Critério:** `01.4.01_Core.md` contém os 5 estágios em §5.4 alinhados a `00.05_Constituicao.md` e todas as 14 emoções + 24 itens preservados.

- [x] **1.2. Corrigir contradição de uso de IA em `01.5_Infraestrutura` e `01.6.02_Riscos.md`**
  - Em `01_Estrategia/01.5_Infraestrutura/01.5.02_Governanca.md` L23: remover `"e IA"` da caixa `Z3: Camada Analítica` no diagrama Mermaid (IA não recebe dados de usuários). Adicionar `status: validado`.
  - Em `01_Estrategia/01.5_Infraestrutura/01.5.03_Dados.md` §3 (L36–40): reescrever para alinhar integralmente com `00.05_Constituicao.md` L79 e `01.6.06_Regulatorio.md` L302–304 (IA utilizada exclusivamente internamente para criação de código e conteúdo; proibido envio de dados pessoais ou emocionais de usuários a modelos externos; trilha definida por lógica determinística). Adicionar `status: validado`.
  - Em `01_Estrategia/01.6_GovernancaEDirecao/01.6.02_Riscos.md` L24: atualizar a linha `"IA generativa, retenção de dados e crise"` para refletir risco de claims em conteúdo assistido por IA interna (mitigado por revisão humana obrigatória) + crise determinística, removendo menção a envio de dados de usuário para APIs de IA; enxugar §2 para apontar `[[01.6.05_Metricas]]` e adicionar `status: validado`.
  - **Critério:** Nenhuma menção em `01.5` ou `01.6.02` contraria a regra constitucional de IA apenas interna.

- [x] **1.3. Corrigir links legados e formatação em `01.4_Solucao` (`01.4.02` a `01.4.06`)**
  - Em `01.4.02_Jornada.md`: L13 trocar `[[Grupo Marab/02_Homeostatica/01_Estrategia/01.4_Solucao/01.4.00_mapa]]` por `[[01.4.00_mapa]]`; L48–49 escapar pipes em wikilinks dentro da tabela (`\|`) ou remover alias para não quebrar colunas; adicionar `status: validado`.
  - Em `01.4.03_Retencao.md`: L15 trocar `[[Grupo Marab/.../01.4.00_mapa]]` por `[[01.4.00_mapa]]`; L34–36 substituir pontuações exatas de gamificação por descrição qualitativa + ponteiro `[[02.1.03_Engajamento]]`; adicionar `status: validado`.
  - Em `01.4.04_Analytics.md` L15 e `01.4.05_Roadmap.md` L15: trocar `[[Grupo Marab/.../01.4.00_mapa]]` por `[[01.4.00_mapa]]`; adicionar `status: validado`.
  - Em `01.4.06_ArquiteturaDeProdutos.md`: salvar backup em `99_Arquivo/99.5_BackupEstrategiaMercado/01.4.06_ArquiteturaDeProdutosBackup.md`; enxugar células verbosas da matriz §2 mantendo intactos todos os 24 itens e classificações (`Sim`, `Parcial`, `Peso A/B/C`, `Não`) e condensar §3 apontando detalhamento operacional para `[[03.2.06.01_PlanoConteudo]]` e `[[03.2.08.01_PlaybookDossies]]` (meta: ~1.200–1.500 palavras); adicionar `status: validado`.
  - **Critério:** Zero links com caminho absoluto/legado em `01.4_Solucao`; tabela de `01.4.02` válida; `01.4.06` dentro da régua.

### Fase B — Enxugamento de `01.1` a `01.3` e Separação Tática

- [x] **2.1. Higienizar `01.1_Fundacao` (`01.1.01`, `01.1.02`, `01.1.03`)**
  - `01.1.01_Origem.md`: manter texto 100% intacto; adicionar `status: validado`.
  - `01.1.02_Problema.md`: sobrescrever `99_Arquivo/99.5_BackupEstrategiaMercado/01.1.02_Problema_Backup.md` com o conteúdo atual integral; enxugar `01.1.02_Problema.md` para ~950–1.100 palavras condensando repetições entre §1–4 e §5 e substituindo a tabela extensa de 30 linhas em §6 por lista compacta dos IDs principais de `[[00.07_LivroRazao]]`; adicionar `status: validado`.
  - `01.1.03_ExperimentosEValidacao.md`: **tirar de `[Slot]`** (`tipo: conteudo`, `status: rascunho`, `skill_origem: "F2/E4B - validadora-de-hipoteses-e-experimentos"`), migrando as **7 hipóteses críticas e gatilhos** de `00.01_ContextoDoProjeto.md` §9.6 (ajustando a 7ª hipótese sobre IA para resiliência operacional/cache sem dependência de IA em runtime) e adicionando seção `[Slot: Desenho de experimentos de campo e resultados de validação a preencher via F2/E4B]`.
  - **Critério:** `01.1` completo com `status:` definido e `01.1.03` consolidado como dono único das hipóteses.

- [x] **2.2. Higienizar `01.2_Mercado` (`01.2.01` a `01.2.06`)**
  - `01.2.01_Panorama.md`: manter estrutura de 1–2 páginas; alinhar menções de faixa de preço em §3/§4/§6 (`R$ 690–890` anual e workshops `R$ 67–87`, apontando `[[01.3.03_Portfolio]]` como dono único); adicionar `status: validado`.
  - `01.2.02_TamanhoDeMercado.md`: sobrescrever `99_Arquivo/99.5_BackupEstrategiaMercado/01.2.07_TamanhoDeMercadoBackup.md` com os 7.564 palavras atuais; reescrever `01.2.02` com ~700–950 palavras mantendo Quadro Executivo TAM/SAM/SOM (§1), Definições (§2), tabela sintética de premissas-chave, regra anti-dupla contagem, cenários 12/24/36m e limites de validação, com link para `[[00.07_LivroRazao]]` e backup; adicionar `status: validado`.
  - `01.2.03_Concorrencia.md`: sobrescrever `99_Arquivo/99.5_BackupEstrategiaMercado/01.2.06_ConcorrenciaBackup.md` com o arquivo atual; enxugar `01.2.03` para ~750–1.000 palavras mantendo Quadro Executivo, síntese das 7 categorias B2C/B2H e B2B/B2B2C, lacunas exploráveis, faixa de preço de referência e implicações estratégicas; adicionar `status: validado`.
  - `01.2.04_ValueChain.md`: sobrescrever `99_Arquivo/99.5_BackupEstrategiaMercado/01.2.03_ValueChainBackup.md` com o arquivo atual; enxugar `01.2.04` para ~650–850 palavras mantendo diagrama Mermaid, papel resumido de cada elo (sem repetir os mesmos números já presentes na tabela), tabela dos 8 arquétipos e implicações por frente; adicionar `status: validado`.
  - `01.2.05_Moat.md`: sobrescrever `99_Arquivo/99.5_BackupEstrategiaMercado/01.2.05_MoatBackup.md` com o arquivo atual; enxugar `01.2.05` para ~650–850 palavras mantendo Quadro Executivo (6 / 12 / 12+ meses), tabela consolidada de mecanismos/ativos difíceis vs. paridade obrigatória e principais riscos de erosão; adicionar `status: validado`.
  - `01.2.06_ProfitPool.md`: manter como `[Slot]` (`F2/E4C`); adicionar `status: pendente`.
  - **Critério:** Todos os arquivos vigentes de `01.2` com ≤ 1.000 palavras (~1–2 páginas) e backups sobrescritos em `99.5`.

- [x] **2.3. Higienizar `01.3_NegocioEMarca` (`01.3.01` a `01.3.05`) e apontar extração tática**
  - `01.3.01_PublicosEVPC.md`: criar backup integral em `99_Arquivo/99.5_BackupEstrategiaMercado/01.3.01_PublicosEVPCBackup.md`; enxugar `01.3.01` para ~900–1.150 palavras mantendo ordem comercial (4 públicos), nichos/micro-audiências, síntese de dores/argumentos (sem inflar estatísticas já em `01.2`), Top 5 Tarefas/Dores/Ganhos estratégicos de Médicos e Proposta de Valor por segmento; remover daqui os **5 ângulos de copy, 6 ganchos, 6 clusters de campanha e matriz de 8 objeções** (§5.1.1 D) mantendo-os no backup e referenciando nos `[Slot]`s `02.1.01_DiretrizesDeComunicacao.md`, `03.4.02_CampanhasECopys.md` e `03.5.01_PlaybookComercialB2B.md` (campo `Insumos necessários`); adicionar `status: validado`.
  - `01.3.02_BusinessModel.md`: manter `[Slot]` (`F2/E5`) e nota do founder; adicionar `status: pendente`.
  - `01.3.03_Portfolio.md`: criar backup integral em `99_Arquivo/99.5_BackupEstrategiaMercado/01.3.03_PortfolioBackup.md`; enxugar descrições longas dentro das células mantendo 100% dos produtos, preços, fronteiras anti-interpolação (§6) e tabela AOV (§7) para ~1.200–1.500 palavras, condensando §9 com ponteiro para `[[01.4.05_Roadmap]]` e `[[02.3.01_PortfolioDeIniciativas]]`; adicionar `status: validado`.
  - `01.3.04_Identidade.md`: manter texto 100% intacto; adicionar `status: validado`.
  - `01.3.05_Posicionamento.md`: manter enxuto (~657 pal.); adicionar `status: validado`.
  - **Critério:** `01.3` dentro da régua, sem mistura de copy tática em `01.3.01`, e insumos táticos linkados nos slots receptores.

### Fase C — Enxugamento de `01.6_GovernancaEDirecao` e Separação Tático/Operacional

- [x] **3.1. Enxugar `01.6.01_Cenarios.md` e apontar rituais/cockpit para `02_Tatico`**
  - Sobrescrever `99_Arquivo/99.5_BackupEstrategiaMercado/01.6.01_CenariosBackup.md` com os 7.202 palavras atuais.
  - Reescrever `01.6.01_Cenarios.md` em ~800–1.050 palavras mantendo: Quadro Executivo dos 4 cenários, horizonte e probabilidades, 7 elementos predeterminados em tabela compacta, e tabela enxuta dos **12 gatilhos formais (`G-01` a `G-12`)**.
  - Apontar o cockpit de 18 indicadores e as cadências táticas de revisão (seções 9 e 10 preservadas no backup) no campo `Insumos necessários` dos `[Slot]`s `02.2.02_OKRsEKPIsCicloAtual.md` e `02.5.01_PDCA_CicloInicial.md`.
  - Adicionar `status: validado`.
  - **Critério:** `01.6.01` com ≤ 1.050 palavras e todos os 12 gatilhos preservados.

- [x] **3.2. Enxugar `01.6.03_GoToMarket.md` e separar canais/parceiros/antifraude táticos**
  - Sobrescrever `99_Arquivo/99.5_BackupEstrategiaMercado/01.6.03_GoToMarketBackup.md` com os 6.605 palavras atuais.
  - Reescrever `01.6.03_GoToMarket.md` em ~850–1.100 palavras mantendo: Quadro Executivo das 4 janelas, diagrama Mermaid, tese estratégica de sequenciamento (`B2H -> B2C -> B2B -> Internacional`), tabela decisória de arquétipos de parceria (com teto de 25% por intermediário), regra estratégica de indicação (sem remuneração B2H CFM/CFO) e portões de internacionalização (mercados-âncora PT/ES/UK/CA, pré-condições Brasil, critérios de parada/continuidade e gatilhos internacionais).
  - Remover detalhamento tático/operacional (orçamentos-sinal de anúncios, CAPI/Insight Tag, cachês de influenciadores, custos de feiras, horas de build API/SSO, controles antifraude server-side) garantindo registro nos campos `Insumos necessários` de `02.3.01_PortfolioDeIniciativas.md` (`[Slot]`), `02.3.03_FornecedoresEParceiros.md` (`[Slot]`), `03.1.02_Specs.md` (`[Slot]`), `03.4.01_CalendarioEditorial.md` (`[Slot]`), `03.4.02_CampanhasECopys.md` (`[Slot]`) e `03.5.03_PipelineParcerias.md` (`[Slot]`), além de ponteiro em `02.1.03_Engajamento.md` se necessário.
  - Adicionar `status: validado`.
  - **Critério:** `01.6.03` com ≤ 1.100 palavras, zero perda de gatilhos ou limites estratégicos.

- [x] **3.3. Enxugar `01.6.05_Metricas.md` e apontar fichas operacionais para `02.2.02` e `03.1.02`**
  - Sobrescrever `99_Arquivo/99.5_BackupEstrategiaMercado/01.6.05_MetricasBackup.md` com os 5.196 palavras atuais.
  - Reescrever `01.6.05_Metricas.md` em ~700–950 palavras mantendo: Quadro Executivo de metas (North Star + compromissos 12/24/36m), definição e lógica da Métrica Norte, definições essenciais de aquisição/conversão/retenção/B2B/payback/expansão, e regras de governança das metas.
  - Remover fichas individuais exaustivas (`§2.1–2.8`, `§3.1–3.3`) e instrumentação técnica (`§8`), apontando-as nos campos `Insumos necessários` dos `[Slot]`s `02.2.02_OKRsEKPIsCicloAtual.md` (`F3/E10`) e `03.1.02_Specs.md`.
  - Adicionar `status: validado` (e `status: pendente` em `01.6.04_Orcamento.md`).
  - **Critério:** `01.6.05` com ≤ 950 palavras e fórmulas/limites constitucionais intactos.

- [x] **3.4. Enxugar `01.6.06_Regulatorio.md` sem perder regras jurídicas nem Matriz de Claims**
  - Sobrescrever `99_Arquivo/99.5_BackupEstrategiaMercado/01.6.06_RegulatorioBackup.md` com os 7.724 palavras atuais.
  - Reescrever `01.6.06_Regulatorio.md` em ~1.000–1.300 palavras preservando obrigatoriamente: Quadro Executivo de guardrails, 7 princípios (§1), síntese normativa LGPD/NR-1/ECA Digital/GDPR/HIPAA (§3, §4, §13 condensados), **Matriz 3/4/5 de Claims (12 formulações) + Escala de Afirmações Científicas + Respaldo Associativo + Diretriz de Termos Clínicos em Inferência**, Guardrails de produto/IA interna/crise (§6), e lista das questões pendentes de validação jurídica ⚖️ (§9–10 resumidas).
  - Mover os detalhamentos tático-operacionais (tabela de 24 obrigações, cláusulas contratuais B2B/B2H/Parceiros e calendário de comitê/treinamento/auditoria) para o backup sobrescrito e referenciá-los nos `[Slot]`s `03.3.01_TermosEPrivacidade.md`, `03.3.02_AnexoConformidadeNR1.md`, `03.3.03_ChecklistsCompliance.md` e `02.2.01_OrganogramaETopologia.md`.
  - Adicionar `status: validado`.
  - **Critério:** `01.6.06` enxuto (≤ 1.300 palavras), 100% aderente às atualizações de 06/12 e 12/12/2026 da Constituição.

### Fase D — Deduplicação Cirúrgica de `00_Nucleo/00.01_ContextoDoProjeto.md` (Seção 9)

- [x] **4.1. Editar exclusivamente a Seção 9 (`9.1` a `9.11`, L104–220) e frontmatter de `00.01_ContextoDoProjeto.md`**
  - *Regra absoluta:* Manter **Seções 1–8 (L16–103) e Seção 10 (L222–225) 100% intactas**.
  - Adicionar `status: validado` no frontmatter.
  - Executar item a item na Seção 9:
    - **9.1 (Problema):** Condensar L108–120 para **1 parágrafo** objetivo + links `[[01.1.02_Problema]]` e `[[01.4.01_Core]]` *(os 5 estágios já estarão garantidos em `01.4.01` pela tarefa 1.1)*.
    - **9.2 (Por que agora?):** Remover números voláteis (`472.328`, `67%`, `R$ 600 bilhões`), reduzir para **bullets atemporais** (autocuidado/privacidade, reconhecimento OMS/SUS/HHS/CE, dor mensurável sem número solto, lacuna da oferta atual, pressão regulatória NR-1/ESG, tendência mente-corpo) + links `[[01.2.01_Panorama]]`, `[[01.1.02_Problema]]` e `[[00.07_LivroRazao]]`.
    - **9.3 (Cliente primário):** Enxugar L135–139 para **1 parágrafo** com ordem de entrada (`profissionais de saúde → público geral → organizações e RH → executivos e lideranças`) preservando os 4 públicos, 5 grupos e 14 emoções + link `[[01.3.01_PublicosEVPC]]`.
    - **9.4 (Alternativas):** Manter lista telegráfica (**1 linha por item**, 6 itens) + 1 frase de fechamento + link `[[01.2.03_Concorrencia]]`.
    - **9.5 (O que não vamos fazer):** Substituir os 6 bullets duplicados por **síntese de 2 linhas** apontando para `[[00.05_Constituicao]]` (Seções 6 e 8).
    - **9.6 (Hipóteses):** Substituir os 7 bullets por **resumo de 2–3 linhas** das hipóteses centrais de validação + ponteiro para `[[01.1.03_ExperimentosEValidacao]]` (já migradas na tarefa 2.1).
    - **9.7 (Como saberemos que deu certo):** Reduzir para a **Métrica Norte** (1–2 linhas) + links para `[[00.05_Constituicao]]` (Seção 9), `[[01.6.05_Metricas]]` e `[[01.6.03_GoToMarket]]`.
    - **9.8 (Quanto custa):** Simplificar para **2 linhas** (assinatura anual, entrada de baixo atrito, B2B e serviços) + links `[[01.3.03_Portfolio]]`, `[[01.3.02_BusinessModel]]` e `[[01.6.04_Orcamento]]`.
    - **9.9 (Escopo MVP/Expansão):** Manter apenas **1 parágrafo** com o recorte exato do MVP (14 emoções em 5 grupos, 8 elementos e relatórios) + links `[[01.4.05_Roadmap]]` e `[[01.6.03_GoToMarket]]`.
    - **9.10 (Riscos):** Corrigir L204 alinhando à Constituição (IA apenas interna para código e conteúdo, sem receber dados de usuários; trilha 100% determinística) e condensar os 9 bullets em **síntese executiva de 3–4 linhas** + ponteiro direto para `[[01.6.02_Riscos]]` e `[[01.6.06_Regulatorio]]`.
    - **9.11 (Perguntas em aberto):** Manter intacta como lista viva de pendências até o fechamento das Fases 3–4.
  - Atualizar `§11. Histórico de alterações` de `00.01_ContextoDoProjeto.md` e `revisado:`.
  - **Critério:** Seções 1–8 e 10 intactas byte a byte; Seção 9 reduzida de ~1.800 palavras para ~400–550 palavras sem perda de ponteiros nem contradição de IA.

### Fase E — Mapas, Índices, Propagação e Fechamento

- [x] **5.1. Corrigir e atualizar mapas de `01_Estrategia` e `99_Arquivo`**
  - Corrigir `01_Estrategia/01.5_Infraestrutura/01.5.00_mapa.md` L57: `[[Pessoal/01.4_Solucao/01.4.00_mapa]]` → `[[01.4.00_mapa]]`.
  - Atualizar `revisado:`, adicionar `status: validado` (opcional/recomendado conforme `00.04` §4), ajustar resumos na Seção 3 quando o estado mudar (ex.: `01.1.03_ExperimentosEValidacao` saindo de *Slots previstos* para *Arquivos vigentes* em `01.1.00_mapa.md`) e registrar a higienização na Seção 7 (`Histórico de alterações`) de: `01.00_mapa.md`, `01.1.00_mapa.md`, `01.2.00_mapa.md`, `01.3.00_mapa.md`, `01.4.00_mapa.md`, `01.5.00_mapa.md` e `01.6.00_mapa.md` (preenchendo a Seção 7 hoje vazia em `01.6.00_mapa.md`).
  - Catalogar os 4 novos arquivos de backup (`01.3.01_PublicosEVPCBackup.md`, `01.3.03_PortfolioBackup.md`, `01.4.01_CoreBackup.md`, `01.4.06_ArquiteturaDeProdutosBackup.md`) e atualizar as datas/observações dos 9 arquivos sobrescritos em `99_Arquivo/99.5_BackupEstrategiaMercado/99.5.00_mapa.md` e `99_Arquivo/99.00_mapa.md`.
  - **Critério:** Zero links legados `Pessoal/` ou `Grupo Marab/` em `01_Estrategia`; todos os backups listados em `99.5.00_mapa.md` e `99.00_mapa.md`.

- [x] **5.2. Sincronizar `00_Nucleo/00.03_IndiceDePerguntas.md` e `00.08_RegistroDeDecisoesADR.md`**
  - Em `00_Nucleo/00.03_IndiceDePerguntas.md`:
    - L34: atualizar pergunta sobre `[[01.1.03_ExperimentosEValidacao]]` caso tenha saído de `[Slot]` para `"Onde estão as hipóteses críticas de validação e o registro futuro de experimentos (`F2/E4B`)? → [[01.1.03_ExperimentosEValidacao]]"`.
    - L39: confirmar/ajustar `"Como está o cenário de saúde mental e física no Brasil? → [[01.1.02_Problema]] e [[01.2.01_Panorama]]"`.
    - L40: corrigir `"Quais são as limitações das abordagens terapêuticas convencionais? → [[01.1.02_Problema]] e [[01.2.03_Concorrencia]]"` (removendo ponteiro para `00.01_ContextoDoProjeto`).
    - L63: ajustar lexicalmente `"Qual é a evidência clínica da metodologia? → [[01.4.01_Core]]"` para `"Qual é o respaldo científico das bases fisiológicas do método? → [[01.4.01_Core]]"` em conformidade com `00.05_Constituicao.md` §7–8.
  - Em `00_Nucleo/00.08_RegistroDeDecisoesADR.md`: registrar `ADR-005` documentando a higienização de `01_Estrategia`, a migração das hipóteses para `01.1.03`, a unificação dos 5 estágios em `01.4.01_Core` e a correção transversal do uso interno de IA.
  - **Critério:** Todos os ponteiros do índice apontam para os donos únicos atualizados e sem violação lexical da Constituição.

- [x] **5.3. Verificação determinística, `PROJECT_STATE.md` e arquivamento deste plano**
  - Executar `python3 auditoria/audit.py` e varredura rápida em Python confirmando:
    1. Todos os 37 arquivos de `01_Estrategia` + `00.01_ContextoDoProjeto.md` possuem `status:` válido (`validado`, `rascunho` ou `pendente`).
    2. Zero wikilinks quebrados ou com caminho legado (`Pessoal/`, `Grupo Marab/`) em `00_Nucleo` e `01_Estrategia`.
    3. Contagem de palavras de `01_Estrategia` reduzida de ~72.193 palavras para ~21.000–25.000 palavras totais (todos os arquivos temáticos não-Core entre ~300 e ~1.500 palavras).
  - Atualizar `PROJECT_STATE.md` com o resumo da Fase 3 concluída e definir como próximo passo a **Fase 4 (Higienização e Organização da `02_Tatico`)**.
  - Marcar 100% dos checkboxes deste plano (`- [x]`), mover `_planos/PLAN-20261213-1725_HigienizacaoEstrategia.md` para `99_Arquivo/99.6_PlanosExecutados/PLAN-20261213-1725_HigienizacaoEstrategia.md` e registrar a entrada na tabela de `99_Arquivo/99.00_mapa.md`.
  - **Critério:** Auditoria sem novos erros de estrutura/links, `PROJECT_STATE.md` atualizado e `_planos/` limpo.
