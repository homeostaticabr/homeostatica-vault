---
tipo: plano
bloco: Governança e Posicionamento
status: validado
resumo: "Plano cirúrgico de padronização terminológica, arquitetura de entidades, mantra único e links de seção para 00.09_GlossarioETaxonomia em 00_Nucleo, 01_Estrategia, 02_Tatico e roteiros introdutórios."
criado: 14/12/2026 14:46
dependencias:
  - "[[00.05_Constituicao]]"
  - "[[00.09_GlossarioETaxonomia]]"
  - "[[01.3.05_Posicionamento]]"
  - "[[01.4.02_Jornada]]"
---

# Plano de Execução: Posicionamento Unificado e Padronização Terminológica

## 1. Objetivo e Escopo Fechado

Consolidar no vault `02_Homeostatica` as decisões estratégicas de posicionamento e arquitetura de ativos validadas pelo Founder na Fase 1, eliminando definições fragmentadas e conflitos pós-`ADR-009` / pós-`MAPRI`, mantendo **100% intacta a Camada Canônica Interna** (profundidade científica, fisiologia de homeostase/alostase, arquitetura de 14 emoções/5 grupos/8 elementos/24 tópicos e nota interna transpessoal) e aplicando simplificação e unidade exclusivamente na **Camada de Comunicação**.

### 1.1. Decisões Fechadas pelo Founder (Referência Imutável para Execução)

1. **Hierarquia Oficial de Entidades (4 níveis + jornada):**
   - **Grupo Marab:** Empresa detentora do CNPJ / holding (invisível na comunicação pública).
   - **homeostatica:** A **marca** (detentora do site, posicionamento, autoridade editorial e identidade reconhecida pelo público). **Nunca** afirmar que *"a homeostatica é a plataforma"*.
   - **Plataforma digital:** A **solução tecnológica / veículo** pela qual a entrega acontece (*landing page*, área de membros, acesso via celular e computador).
   - **Algoritmo Emocional®:** A **metodologia proprietária e o nome comercial do produto** que engloba todas as entregas do projeto, desde o Mapeamento Inicial até as interações na Comunidade (detalhamento canônico da jornada em `[[01.4.02_Jornada#3. Etapas da jornada]]`).
   - **Categoria própria mantida (refinamento do `ADR-009`):** *Plataforma de Mapeamento e Autorregulação Emocional Personalizada*, expressa com rigor semântico: a marca **homeostatica** entrega, por meio de sua **plataforma digital**, o **Algoritmo Emocional®**.
1. **Framework `MAPRI`:** Arquitetura interna da jornada (*Mapear, Aprender, Praticar, Refletir, Interagir*), usada no onboarding, em `[[01.4.02_Jornada]]` e nos roteiros introdutórios; **fora de headlines de topo de funil** para não competir com *homeostatica* e *Algoritmo Emocional®*.
2. **Novo termo obrigatório no Glossário:** Incluir **`Dossiê Científico`** em `[[00.09_GlossarioETaxonomia]]`.
3. **Regra de `autosserviço`:** Remover de headlines, promessas e copy externa (traduzindo pelo benefício: *"no seu tempo, sem agendamentos, sem custo por sessão e sem precisar se expor"*). Manter o termo **exclusivamente na camada interna/regulatória** (`[[01.6.06_Regulatorio]]`, `[[01.5.02_Governanca]]` e trava de escopo em `[[00.05_Constituicao]]`).
4. **Mantra Único Oficial:**
   > **"Domine o seu mapa emocional. Regule com práticas objetivas. Sem agendamentos e sem precisar se expor."**
5. **Fundamentos Científicos vs. Comunicação Externa:**
   - **Psicologia/Abordagem Transpessoal:** Mantida 100% interna (vedada em comunicação pública).
   - **Fisiologia (`homeostase`, `alostase`, `sobrecarga alostática`):** Ativada explicitamente na comunicação **B2H (Prioridade 1)** como código técnico entre pares (em tom associativo e curadoria investigativa); traduzida em linguagem sensorial para **B2C** e **B2B**, mantendo a profundidade nas aulas e dossiês.
1. Ao escrever os textos, proibido usar travessão.

---

## 2. Lista Fechada de Arquivos para Leitura e Edição

> O agente executor **NÃO** deve varrer o vault nem abrir `99_Arquivo/`. Deve ler e editar **estritamente** os arquivos listados abaixo (usando `_planos/_auditoria_bruta.json` apenas para conferência pontual de parágrafos antes da limpeza final).

| Ordem | Arquivo | Camada | Tipo de Intervenção | Linhas-Alvo Mapeadas |
| :---: | :--- | :--- | :--- | :--- |
| 1 | `00_Nucleo/00.09_GlossarioETaxonomia.md` | Núcleo | Reestruturar como Fonte Única da Verdade com seções linkáveis | Todo o arquivo (77 linhas) |
| 2 | `00_Nucleo/00.05_Constituicao.md` | Núcleo | Alinhar Seção 1 (entidades) e Seção 6 (trava interna de autosserviço) | L17, L21, L28, L57, L73 |
| 3 | `00_Nucleo/00.01_ContextoDoProjeto.md` | Núcleo | Alinhar Manchete, Abertura, Visão Geral e Assinatura; remover `autosserviço` da copy; linkar Glossário | L19, L21, L25, L27, L33, L79, L103, L133 |
| 4 | `00_Nucleo/00.08_RegistroDeDecisoesADR.md` | Núcleo | Registrar `ADR-010` (refinamento do `ADR-009` + 4 níveis + Mantra + MAPRI + regra de autosserviço) | Seção 2 e 3 |
| 5 | `01_Estrategia/01.3_NegocioEMarca/01.3.05_Posicionamento.md` | Estratégia | Corrigir "homeostatica é a plataforma"; inserir Mantra Único, hierarquia de 4 níveis + MAPRI, fisiologia por público e links | L17–L56 |
| 6 | `01_Estrategia/01.3_NegocioEMarca/01.3.04_Identidade.md` | Estratégia | Alinhar Assinatura de Marca (Seção 7) e menção de posicionamento; **não alterar voz do Manifesto** | L51, L78, Seção 7 |
| 7 | `01_Estrategia/01.3_NegocioEMarca/01.3.01_PublicosEVPC.md` | Estratégia | Retirar `autosserviço` da argumentação comercial (L30) e linkar matriz do Glossário na Seção 5 | L30, L66–L74 |
| 8 | `01_Estrategia/01.2_Mercado/01.2.03_Concorrencia.md` | Estratégia | Inserir tabela de 5 Substitutos Mentais (Ries & Trout) e ajustar rótulo `autosserviço` em posicionamento | L30, L34, L46, L60, L68 |
| 9 | `01_Estrategia/01.2_Mercado/01.2.01_Panorama.md` | Estratégia | Alinhar abertura (L19) à arquitetura de entidades + link para Glossário | L17–L25 |
| 10 | `01_Estrategia/01.4_Solucao/01.4.01_Core.md` | Estratégia | Alinhar definição de abertura (L23) e diferencial 2 (L44) à Opção B + link para Glossário | L23, L44 |
| 11 | `01_Estrategia/01.4_Solucao/01.4.02_Jornada.md` | Estratégia | Linkar MAPRI ao Glossário e explicitar `## 3. Etapas da jornada` como referência das entregas do Algoritmo Emocional® | L17–L25 |
| 12 | `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md` | Tático | Atualizar tabela de hierarquia (4 níveis + MAPRI + Dossiê Científico), inserir Mantra Único, ativar diretriz de fisiologia (B2H vs. B2C/B2B), ajustar `autosserviço` | L24, L32–L45, L66, L81, L96 |
| 13 | `03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.01_VideoIntroducao/03.2.04.01.01_ProfissionaisSaude.md` | Operacional | Padronizar definições declarativas de homeostatica, plataforma, Algoritmo Emocional® e MAPRI + Mantra onde natural | Pontual (conferir via `_auditoria_bruta.json`) |
| 14 | `03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.01_VideoIntroducao/03.2.04.01.02_PublicoGeral.md` | Operacional | Idem acima para Público Geral (linguagem sensorial, sem jargão clínico) | Pontual (conferir via `_auditoria_bruta.json`) |
| 15 | `00_Nucleo/00.03_IndiceDePerguntas.md` e `PROJECT_STATE.md` | Núcleo / Raiz | Sincronizar ponteiros (se necessário) e atualizar estado do projeto ao concluir | Seções finais |

---

## 3. Etapas de Execução (Checkboxes)

### Etapa 1 — Estruturar a Fonte Única da Verdade (`00.09_GlossarioETaxonomia.md`)

- [x] **1.1.** Reorganizar `00_Nucleo/00.09_GlossarioETaxonomia.md` com numeração sequencial limpa (`00.04_Convencoes` §3.4) e seções dedicadas para linkagem direta por âncora:
  - `## 1. Arquitetura de Entidades e Posicionamento` (tabela fechada: `Grupo Marab`, `homeostatica`, `Plataforma digital`, `Algoritmo Emocional®` com ponteiro para `[[01.4.02_Jornada#3. Etapas da jornada]]`, `Framework MAPRI`, `Categoria Própria`).
  - `## 2. Mantra Único e Matriz de Discurso por Público` (Mantra Único oficial + Promessa Pública Regulatória + tabela de adaptação para **B2H — Prioridade 1**, **B2C** e **B2B**, incluindo a regra de uso da fisiologia: *homeostase/alostase* explícitos em B2H vs. tradução sensorial em B2C/B2B).
  - `## 3. Termos Canônicos e Restrições Semânticas` (tabela alfabética atualizada: adicionar `Dossiê Científico`, `Framework MAPRI`, `Grupo Marab`, `homeostatica`; atualizar `Algoritmo Emocional`, `Plataforma digital` e `Programa digital de regulação emocional` para refletir Opção B e remover contradição com a categoria; registrar `Autosserviço` como termo de uso estritamente interno/regulatório).
  - `## 4. Regras de Uso` (incorporar regra de `autosserviço`, regra de visibilidade do `MAPRI` fora do topo de funil, e regra de separação marca vs. plataforma vs. produto/metodologia).
  - `## 5. Histórico de Alterações` (atualizar `revisado` no frontmatter).
- **Critério de conclusão:** Todas as seções âncora (`#1.`, `#2.`, `#3.`, `#4.`) existem com títulos exatos e sem duplicação de regras.

### Etapa 2 — Sincronizar o Núcleo (`00_Nucleo`)

- [x] **2.1.** Atualizar `00_Nucleo/00.05_Constituicao.md`:
  - Na **Seção 1 (O que vendemos)**, ajustar a definição para refletir explicitamente: **homeostatica** = marca; **plataforma digital** = veículo tecnológico; **Algoritmo Emocional®** = metodologia proprietária e nome comercial do programa digital que integra todas as entregas (`[[01.4.02_Jornada#3. Etapas da jornada]]`), com link `[[00.09_GlossarioETaxonomia#1. Arquitetura de Entidades e Posicionamento]]`. Retirar `em autosserviço` da frase definidora de abertura e manter o enquadramento de autosserviço apenas na **Seção 6 (item 1)** e **Seção 7** como trava operacional/regulatória.
  - Atualizar `revisado` e registrar no histórico (`10.1`).
- [x] **2.2.** Atualizar `00_Nucleo/00.01_ContextoDoProjeto.md`:
  - Substituir `autosserviço` na Manchete (L19), Abertura (L21) e Visão Geral (L25/L27/L33/L79/L133) pelo benefício (*sem agendamentos, sem custo por sessão e sem precisar se expor*) + Mantra Único na Assinatura (L103), acompanhados de links `[[00.09_GlossarioETaxonomia#1. Arquitetura de Entidades e Posicionamento]]` e `[[00.09_GlossarioETaxonomia#2. Mantra Único e Matriz de Discurso por Público]]`.
  - Corrigir L25 ("empresa de serviços voltados para...") para alinhar à categoria própria sem perder o rigor.
  - **Proteção obrigatória:** NÃO alterar uma palavra do relato pessoal do Founder (L91).
- [x] **2.3.** Registrar `ADR-010` em `00_Nucleo/00.08_RegistroDeDecisoesADR.md` formalizando o refinamento do `ADR-009` (hierarquia em 4 níveis: Grupo Marab / homeostatica / Plataforma / Algoritmo Emocional®, inclusão de MAPRI e Dossiê Científico no Glossário, Mantra Único oficial e restrição de `autosserviço` à camada interna/regulatória).
- **Critério de conclusão:** `00.05`, `00.01`, `00.08` e `00.09` estão 100% convergentes, sem contradições entre si.

### Etapa 3 — Sincronizar a Camada Estratégica (`01_Estrategia`)

- [x] **3.1.** Atualizar `01_Estrategia/01.3_NegocioEMarca/01.3.05_Posicionamento.md`:
  - Corrigir L21, L39 e L46 para eliminar *"Homeostatica é a plataforma"* → usar formulação precisa (*"A homeostatica entrega, por meio de sua plataforma digital, o Algoritmo Emocional®, mapeamento e autorregulação emocional personalizada..."*).
  - Inserir o **Mantra Único** oficial e linkar para `[[00.09_GlossarioETaxonomia#2. Mantra Único e Matriz de Discurso por Público]]`.
  - Expandir a tabela da Seção 2 (Arquitetura de Entidades) para incluir `Grupo Marab`, `homeostatica`, `Plataforma digital`, `Algoritmo Emocional®` e `Framework MAPRI` (com link para `[[00.09_GlossarioETaxonomia#1. Arquitetura de Entidades e Posicionamento]]`).
  - Explicitar na Seção 4 o uso estratégico de **homeostase, alostase e sobrecarga alostática** em B2H vs. tradução sensorial em B2C/B2B.
- [x] **3.2.** Atualizar `01_Estrategia/01.3_NegocioEMarca/01.3.04_Identidade.md`:
  - Alinhar a Assinatura de Marca (Seção 7) ao Mantra Único e à arquitetura oficial com link para `[[00.09_GlossarioETaxonomia#1. Arquitetura de Entidades e Posicionamento]]`.
  - **Proteção obrigatória:** preservar integralmente o Manifesto e os valores na voz do Founder.
- [x] **3.3.** Atualizar `01_Estrategia/01.3_NegocioEMarca/01.3.01_PublicosEVPC.md`:
  - Substituir `autosserviço` na argumentação comercial (L30) pelo benefício prático e linkar a Seção 5 para `[[00.09_GlossarioETaxonomia#2. Mantra Único e Matriz de Discurso por Público]]`.
- [x] **3.4.** Atualizar `01_Estrategia/01.2_Mercado/01.2.03_Concorrencia.md`:
  - Adicionar seção/tabela enxuta de **Substitutos Mentais (Ries & Trout)**: Psicoterapia, Apps de Meditação, Cursos de IE, Livros de Autoconhecimento e Terapias Integrativas vs. Posição Relativa da homeostatica.
  - Ajustar menções a `autosserviço` (L30/34/46/60/68) quando usadas como descrição de categoria/posicionamento externo.
- [x] **3.5.** Atualizar `01_Estrategia/01.2_Mercado/01.2.01_Panorama.md` (L19) e `01_Estrategia/01.4_Solucao/01.4.01_Core.md` (L23 e L44):
  - Alinhar as frases de abertura à Opção B + link `[[00.09_GlossarioETaxonomia#1. Arquitetura de Entidades e Posicionamento]]`, removendo `autosserviço` como rótulo de valor e **preservando intacta** toda a Seção 5 (Homeostase/Alostase) e Seção 6 (24 itens) de `01.4.01_Core.md`.
- [x] **3.6.** Atualizar `01_Estrategia/01.4_Solucao/01.4.02_Jornada.md`:
  - Referenciar `[[00.09_GlossarioETaxonomia#3. Termos Canônicos e Restrições Semânticas]]` na apresentação do `MAPRI` e registrar explicitamente que a Seção 3 (`## 3. Etapas da jornada`) detalha o escopo completo de entregas do `Algoritmo Emocional®`.
- **Critério de conclusão:** Toda a camada `01_Estrategia` respeita a régua de 1–2 páginas, mantém a profundidade teórica intacta e aponta para as seções do Glossário sem duplicar tabelas.

### Etapa 4 — Sincronizar a Camada Tática (`02_Tatico`)

- [x] **4.1.** Atualizar `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md`:
  - Atualizar a tabela da **Seção 1 (Hierarquia da Marca)** para distinguir `Grupo Marab` (Holding), `homeostatica` (Marca), `Plataforma digital` (Veículo tecnológico), `Algoritmo Emocional®` (Metodologia proprietária e produto flagship), `Framework MAPRI` (Arquitetura interna de jornada, fora de headlines de topo de funil) e `Dossiê Científico` (Ativo editorial B2H), com link para `[[00.09_GlossarioETaxonomia#1. Arquitetura de Entidades e Posicionamento]]`.
  - Inserir o **Mantra Único** na Síntese Executiva / Seção 2 e linkar `[[00.09_GlossarioETaxonomia#2. Mantra Único e Matriz de Discurso por Público]]`.
  - Incluir subdiretriz objetiva de **Calibração Fisiológica por Público**: uso explícito de *homeostase, alostase e sobrecarga alostática* em **B2H** (com curadoria investigativa e tom associativo) vs. tradução sensorial em **B2C/B2B**.
  - Remover `autosserviço` das formulações externas sugeridas (L32, L66, L96), mantendo-o apenas na explicação de segregação jurídica da PJ (L39).
- **Critério de conclusão:** `02.1.01_DiretrizesDeComunicacao.md` torna-se o manual tático 100% alinhado para qualquer copywriter ou agente executor.

### Etapa 5 — Padronização Cirúrgica dos Roteiros Introdutórios (`03_Operacional`)

- [x] **5.1.** Auditar pontualmente via `_planos/_auditoria_bruta.json` e ajustar `03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.01_VideoIntroducao/03.2.04.01.01_ProfissionaisSaude.md`:
  - Garantir consistência estrita entre `homeostatica` (marca), `plataforma` (ambiente de entrega), `Algoritmo Emocional` (metodologia/programa) e `MAPRI` (estrutura da jornada).
  - Inserir ou alinhar o Mantra Único onde couber naturalmente na abertura/fechamento, **sem** simplificar a fisiologia de homeostase/alostase nem alterar a estrutura didática.
- [x] **5.2.** Repetir o mesmo ajuste cirúrgico em `03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.01_VideoIntroducao/03.2.04.01.02_PublicoGeral.md` (mantendo linguagem acessível e sensorial).
- **Critério de conclusão:** Os dois roteiros introdutórios falam a mesma língua da Constituição, do Posicionamento e do Glossário, preservando 100% do conteúdo técnico/educativo.

### Etapa 6 — QA, Propagação, Limpeza de Temporários e Arquivamento

- [x] **6.1.** Executar a suíte de auditoria determinística do vault (`python3 auditoria/...` ou checagem de wikilinks e termos proibidos) para garantir zero links quebrados (incluindo links de seção `[[00.09_GlossarioETaxonomia#...]]`) e zero termos vedados.
- [x] **6.2.** Verificar e sincronizar `00_Nucleo/00.03_IndiceDePerguntas.md` (se necessário, atualizar pergunta de vocabulário/posicionamento) e atualizar `PROJECT_STATE.md` com o resumo da entrega e próximo passo exato.
- [x] **6.3.** **Limpeza obrigatória dos arquivos temporários da Fase 1:** excluir:
  - `_planos/_auditoria_terminologica.py`
  - `_planos/_auditoria_bruta.json`
  - `_planos/_auditoria_sintese.md`
- [x] **6.4.** Marcar todos os checkboxes como `[x]`, mover este plano de `_planos/PLAN-20261214-1446_PosicionamentoETaxonomia.md` para `99_Arquivo/99.6_PlanosExecutados/` e registrar a conclusão na tabela de `99_Arquivo/99.00_mapa.md`.

---

## 4. Análise de Riscos e Mitigações (Por Etapa)

| Etapa | Risco Identificado | Severidade | Mitigação Obrigatória |
| :--- | :--- | :---: | :--- |
| **Etapa 1** (`00.09`) | Renomear ou renumerar cabeçalhos no Glossário quebrando links de seção futuros ou gerando âncoras com acentos/pontuação inconsistentes no Obsidian. | Média | Fixar os títulos exatos das seções `## 1.` a `## 5.` na Etapa 1 **antes** de inserir qualquer `[[00.09_GlossarioETaxonomia#...]]` nas Etapas 2–5 e validar todas as âncoras na Etapa 6. |
| **Etapa 2** (`00.05` / `00.01`) | Remover `autosserviço` da camada regulatória por excesso de zelo e enfraquecer a blindagem jurídica (PJ de tecnologia/educação vs. serviço clínico). | **Alta** | Manter `autosserviço` intacto em `01.6.06_Regulatorio`, `01.5.02_Governanca` e na Seção 6/7 de `00.05_Constituicao`; retirar **apenas** de headlines, promessas e copy voltada ao cliente. |
| **Etapa 2 e 3** (`00.01` / `01.3.04`) | Pasteurizar ou alterar relatos pessoais e o Manifesto do Founder durante a padronização. | Alta | Regra de ouro (`00.04_Convencoes` §8.1): **não editar** relatos pessoais (`00.01` L91) nem o corpo do Manifesto (`01.3.04`); atuar apenas nas definições institucionais e assinatura. |
| **Etapa 3 e 4** (`01.4.01` / `02.1.01`) | Ao ativar *homeostase/alostase* na comunicação B2H, escorregar para causalidade determinística (*"emoções causam/curam doenças"*) ou reivindicar validação clínica do método. | **Alta** | Manter estritamente a diretriz constitucional de **Separação entre Ciência dos Mecanismos e Prática Aplicada** (tom associativo + *"curadoria investigativa de bases fisiológicas"*). |
| **Etapa 5** (`03.2.04.01`) | Quebrar ritmo falado, duração estimada ou conexões com slides dos roteiros introdutórios já finalizados. | Média | Fazer substituições estritamente cirúrgicas nos trechos declarativos de marca/plataforma/produto, sem cortar explicações fisiológicas nem alterar a estrutura dos blocos/slides. |
| **Etapa 6** (Limpeza) | Deixar artefatos temporários (`_auditoria_*`) no workspace poluindo futuras buscas ou quebrando auditorias do cofre. | Baixa | Executar remoção explícita dos 3 arquivos `_planos/_auditoria_*` e confirmar via listagem de `_planos/` antes do arquivamento do plano. |
