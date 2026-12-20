---
tipo: registro
bloco: Infraestrutura de Apoio
status: validado
resumo: "Plano cirúrgico aprovado para execução por agente executor: correção YAML (02.1.01), estruturação de 03.4.03_JBTD (Médicos), revisão de Panorama (01.2.01), reestruturação de Concorrência/Moat (01.2.03/01.2.05 + tabela comparativa em 03.4.02), reconstrução de ValueChain (01.2.04) e guia técnico parametrizado de Banco & Compliance Global (03.1.09)."
revisado: 13/12/2026 22:19
tags:
  - plano
  - mercado
  - jtbd
  - concorrencia
  - valuechain
  - compliance
  - banco-de-dados
---

# Plano de Execução: Refinamento de Mercado, JTBD e Infraestrutura de Compliance (`PLAN-20261213-2206`)

> **Instrução ao Agente Executor:** Leia apenas os arquivos listados na Seção 2. Execute as tarefas na ordem exata das Frentes 1 a 7, marcando `- [x]` em cada item concluído. **Não improvise preços, claims ou regras**: utilize exclusivamente os valores canônicos e decisões fechadas abaixo, e respeite integralmente os termos proibidos de [[00.05_Constituicao]] e [[00.09_GlossarioETaxonomia]].

---

## 1. Decisões Aprovadas e Escopo Fechado

Todas as definições estruturais abaixo já foram validadas pelo Founder:

1. **12ª linha da tabela comparativa (imagem anexa):** Registrar como **`Trilha personalizada`** com **`✅`** para *Algoritmo Emocional* e **`❌`** para *Apps de Meditação*, *Agentes de IA* e *Terapia Tradicional* (diferenciando da linha 3 *Jornada personalizada*, onde Terapia Tradicional recebe `✅` pelo acompanhamento 1:1, mas não possui trilha assíncrona estruturada por emoção).
2. **Versão enxuta da tabela comparativa (Página de Vendas / Site):** Alocar em **`03_Operacional/03.4_Marketing/03.4.02_CampanhasECopys.md`** (promovendo o arquivo de `slot` para `conteudo` com o módulo da tabela pronto e marcadores `[Slot: ...]` para os demais itens pendentes), preservando **`02.1.01_DiretrizesDeComunicacao.md`** exclusivamente como norma tática sem alterar seu corpo aprovado.
3. **Guia Técnico de Banco & Compliance Global (`LGPD + GDPR + HIPAA`):** Criar em **`03_Operacional/03.1_ProdutoTecnologia/03.1.09_ArquiteturaBancoECompliance.md`** (seguindo `01.5.00_mapa.md` §2 e *Pace Layering* de `00.04_Convencoes.md` §2.1). **Regra arquitetural obrigatória:** organizar explicitamente o documento separando o **Baseline Técnico Global** da **Matriz Comparativa de Rigor por Região (`jurisdiction_policy`)**, deixando claro o que é mais rígido em cada jurisdição para **evitar uma regra guarda-chuva única** que engesse a flexibilidade regional.
4. **Reconciliação de preço Saúde (`P02-N04`):** Alinhar **`00_Nucleo/00.07_LivroRazao.md`** (`P02-N04`: `R$ 790/ano` → **`R$ 890/ano`**) e **`01.2.05_Moat.md`** (`R$ 690–790` → **`R$ 690–890`**) ao dono único vigente **`01.3.03_Portfolio.md`**.

---

## 2. Lista Fechada de Arquivos (Leitura e Escrita)

### Leitura Obrigatória Inicial (Leia antes de editar)
1. `00_Nucleo/00.05_Constituicao.md`
2. `00_Nucleo/00.04_Convencoes.md`
3. `00_Nucleo/00.09_GlossarioETaxonomia.md`
4. `01_Estrategia/01.3_NegocioEMarca/01.3.03_Portfolio.md`
5. `01_Estrategia/01.6_GovernancaEDirecao/01.6.03_GoToMarket.md`
6. `01_Estrategia/01.6_GovernancaEDirecao/01.6.06_Regulatorio.md`
7. `01_Estrategia/01.5_Infraestrutura/01.5.02_Governanca.md`
8. `01_Estrategia/01.5_Infraestrutura/01.5.03_Dados.md`
9. `03_Operacional/03.1_ProdutoTecnologia/03.1.05_TechStack.md`
10. `03_Operacional/03.1_ProdutoTecnologia/03.1.07_Permissoes.md`
11. `99_Arquivo/99.5_BackupEstrategiaMercado/01.3.01_PublicosEVPCBackup.md` *(autorizado pelo Founder exclusivamente para extração de Médicos B2H nas linhas 85–193)*

### Arquivos a Criar ou Editar
- **Editar (Frente 1):** `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md`
- **Criar (Frente 2):** `03_Operacional/03.4_Marketing/03.4.03_JBTD/03.4.03.00_mapa.md`
- **Criar (Frente 2):** `03_Operacional/03.4_Marketing/03.4.03_JBTD/03.4.03.01_JBTD_Medicos.md`
- **Editar (Frente 2 — Propagação):** `01_Estrategia/01.3_NegocioEMarca/01.3.01_PublicosEVPC.md`, `03_Operacional/03.4_Marketing/03.4.00_mapa.md`
- **Editar (Frente 3):** `01_Estrategia/01.2_Mercado/01.2.01_Panorama.md`, `00_Nucleo/00.07_LivroRazao.md`
- **Editar (Frente 4):** `01_Estrategia/01.2_Mercado/01.2.03_Concorrencia.md`, `01_Estrategia/01.2_Mercado/01.2.05_Moat.md`, `03_Operacional/03.4_Marketing/03.4.02_CampanhasECopys.md`
- **Editar (Frente 5):** `01_Estrategia/01.2_Mercado/01.2.04_ValueChain.md`
- **Criar (Frente 6):** `03_Operacional/03.1_ProdutoTecnologia/03.1.09_ArquiteturaBancoECompliance.md`
- **Editar (Frente 6 — Propagação):** `03_Operacional/03.1_ProdutoTecnologia/03.1.00_mapa.md`, `03_Operacional/03.1_ProdutoTecnologia/03.1.02_Specs.md`, `03_Operacional/03.1_ProdutoTecnologia/03.1.05_TechStack.md`
- **Editar (Propagação Global):** `00_Nucleo/00.03_IndiceDePerguntas.md`, `02_Tatico/02.3_IniciativasEProjetos/02.3.04_BacklogLancamento.md`, `PROJECT_STATE.md`

---

## 3. Tarefas Executáveis Passo a Passo

### Frente 1 — Correção Técnica de Frontmatter YAML (`02.1.01_DiretrizesDeComunicacao.md`)
**O que corrigir:** Na linha 5, o campo `resumo:` contém `: ` (`homeostatica: hierarquia...`) sem aspas, invalidando o parser YAML. A linha 7 (`skill_origem:`) também deve receber aspas.

- [x] **1.1** Abrir `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md` e aplicar **exclusivamente** a correção no frontmatter e histórico:
  - Linha 5: trocar para `resumo: "Diretrizes táticas de comunicação da homeostatica: hierarquia de marca, posicionamento, fronteira epistemológica, matriz de compliance verbal, voz falsificável, regras Anti-AI Tells, modulação por público, guardrails por formato e Protocolo QA."`
  - Linha 6: atualizar `revisado:` para `DD/MM/YYYY HH:MM` atual.
  - Linha 7: trocar para `skill_origem: "F3/E8 - diretrizes-de-comunicacao"`
  - Seção 8 (`## 8. Histórico de alterações`): adicionar entrada registrando a correção sintática do frontmatter YAML sem alteração do conteúdo aprovado.
- [x] **1.2** Conferir que as Seções 1 a 7 (linhas 22–205) permaneceram 100% idênticas.
- **Critério de conclusão:** Frontmatter YAML válido (aspas em strings com `:`), corpo aprovado intacto.

---

### Frente 2 — Estruturação de `03.4.03_JBTD` e Resgate Integral de Médicos (`B2H`)
- [x] **2.1** Criar `03_Operacional/03.4_Marketing/03.4.03_JBTD/03.4.03.00_mapa.md` seguindo exatamente o padrão de mapa de `00.04_Convencoes.md` (§4 e §5):
  - Frontmatter: `tipo: mapa`, `bloco: Marketing`, `responsavel: "Founder (Bruno) e [NOME_DO_AGENTE]"`, `status: validado`, `resumo`, `revisado` (`DD/MM/YYYY HH:MM`), `aliases: ["JTBD", "JBTD", "Mapa de JTBD"]`, `tags: [operacional, marketing, jtbd, vpc, publicos]`.
  - Título `# Mapa: 03.4.03_JBTD` + parágrafo introdutório curto + **7 seções fixas**:
    1. `## 1. Identificação`
    2. `## 2. Orientações de utilização` (definindo que a pasta armazena 1 arquivo por segmento/nicho usando o prefixo sequencial `03.4.03.NN_JBTD_<Publico>.md`, sem criar links para arquivos que ainda não existem)
    3. `## 3. Organização do conhecimento` (com `Mapa raiz: [[01.0_mapa]]` e listando `- [[03.4.03.01_JBTD_Medicos]]: ...`)
    4. `## 4. Documentos prioritários` (`[[03.4.00_mapa]]`, `[[01.3.01_PublicosEVPC]]`, `[[02.1.01_DiretrizesDeComunicacao]]`, `[[00.05_Constituicao]]`)
    5. `## 5. Relações com outras áreas` (`[[03.4.00_mapa]]`, `[[01.3.00_mapa]]`, `[[02.1.00_mapa]]`, `[[03.3.00_mapa]]`, `[[03.5.00_mapa]]`)
    6. `## 6. Governança`
    7. `## 7. Histórico de alterações`
- [x] **2.2** Ler as linhas **85 a 193** de `99_Arquivo/99.5_BackupEstrategiaMercado/01.3.01_PublicosEVPCBackup.md` e criar `03_Operacional/03.4_Marketing/03.4.03_JBTD/03.4.03.01_JBTD_Medicos.md`:
  - Frontmatter: `tipo: referencia`, `bloco: Marketing`, `status: validado`, `resumo: "Matriz completa de Tarefas (25 Jobs), Dores (25 Pains), Ganhos (20 Gains), ângulos de copy, ganchos, clusters e 8 objeções comerciais para Médicos (B2H)."`, `revisado`, `skill_origem: "F2/E4A - value-proposition-canvas"`, `depende_de: ["[[01.3.01_PublicosEVPC]]", "[[02.1.01_DiretrizesDeComunicacao]]"]`, `tags: [operacional, marketing, jtbd, medicos, b2h, copywriting]`.
  - Corpo com título `# JTBD e Objeções: Médicos (B2H)`, link ao mapa `[[03.4.03.00_mapa]]` e à estratégia `[[01.3.01_PublicosEVPC]]`, e seções numeradas:
    - `## 1. Contexto de Entrada e Legenda` (`H` = Hipótese, `P` = Pesquisa Pública, `ER` = Evidência Real)
    - `## 2. Tarefas (25 Jobs)` (copiar integralmente a tabela **A. Tarefas (Jobs): Médicos** — linhas 91–117 do backup)
    - `## 3. Dores (25 Pains)` (copiar integralmente a tabela **B. Dores (Pains): Médicos** — linhas 121–147 do backup)
    - `## 4. Ganhos (20 Gains)` (copiar integralmente a tabela **C. Ganhos (Gains): Médicos** — linhas 151–172 do backup)
    - `## 5. Priorização, Ângulos de Copy, Ganchos e Clusters` (copiar integralmente os blocos de Top 5 dores, Top 5 tarefas, Top 3 ganhos, 5 ângulos de copy, 6 ganchos de entrada e 6 clusters de campanha — linhas 176–181 do backup)
    - `## 6. Matriz de Objeções Comerciais (8 Objeções)` (copiar integralmente a tabela de 8 objeções — linhas 183–192 do backup; verificar que nenhuma linha viola `00.05_Constituicao` — ex.: linha 188 usar *"curadoria de evidências e referências rastreáveis"*)
    - `## 7. Histórico de alterações`
- [x] **2.3** Editar `03_Operacional/03.4_Marketing/03.4.00_mapa.md`:
  - Na Seção 3 (`### Subáreas de ativo e conteúdo de marketing`), adicionar: `- [[03.4.03.00_mapa|03.4.03_JBTD]]: Mapas detalhados de Tarefas, Dores, Ganhos e Objeções (JTBD) por público e nicho (iniciando por Médicos B2H).`
  - Na Seção 4 (`- **Documentos oficiais:**`), incluir `[[03.4.03.00_mapa|JTBD por Público]]`.
  - Atualizar `revisado:` e `## 7. Histórico de alterações`.
- [x] **2.4** Editar `01_Estrategia/01.3_NegocioEMarca/01.3.01_PublicosEVPC.md`:
  - Preservar integralmente a síntese estratégica enxuta (~780 palavras).
  - Na linha 19 e na linha 60, substituir o apontamento exclusivo a `[[01.3.01_PublicosEVPCBackup]]` para apontar **`[[03.4.03.00_mapa|03.4.03_JBTD]]`** e **`[[03.4.03.01_JBTD_Medicos]]`** como repositório operacional ativo da matriz completa (25 Tarefas, 25 Dores, 20 Ganhos, ângulos, ganchos, clusters e 8 objeções).
  - Atualizar `revisado:` e `## 6. Histórico de alterações`.
- [x] **2.5** Editar `00_Nucleo/00.03_IndiceDePerguntas.md` (Seção `## 9. Camada Operacional`), adicionando após a linha de `03.4_Marketing`:
  - `- Onde ficam os mapas completos de Tarefas, Dores, Ganhos e Objeções (JTBD) por público e nicho? → [[03.4.03.00_mapa|JTBD por Público]] e [[03.4.03.01_JBTD_Medicos]]`
- **Critério de conclusão:** `03.4.03.00_mapa.md` e `03.4.03.01_JBTD_Medicos.md` criados conforme convenções; `03.4.00_mapa`, `01.3.01` e `00.03` sincronizados.

---

### Frente 3 — Revisão de `01.2.01_Panorama.md` e Reconciliação de Preços
**Valores canônicos obrigatórios (fonte: `01.3.03_Portfolio.md`):**
- Entrada gratuita: Mapeamento Inicial (25q, `R$ 0,00`).
- Editoriais: eBooks por Emoção Única (`R$ 19,90–29,90`), Caderno 21d (`R$ 14,90–19,90`), Livro Cases (`R$ 19,90–29,90` digital / `R$ 49,90` físico), Livro-Tese (`R$ 39,90` digital / `R$ 59,90–89,90` físico).
- Experimentação (Módulo Único): **Workshop Avulso de Burnout (B2C) a `R$ 67,00`**, **Workshop Avulso de Estresse Clínico (B2H) a `R$ 87,00`** e **Acesso Avulso por Emoção (Upsell pós-eBook) a `R$ 69,00`**.
- Core Anual (`Plano Completo`): **`R$ 690,00/ano`** Geral (`Full`, ou 12× R$ 69,00) e **`R$ 890,00/ano`** Saúde (`Full_health` + 15 Dossiês Científicos).

**Trava lexical obrigatória:** Usar *"curadoria investigativa de bases fisiológicas"*, *"ajuda a regular emoções, melhorar a inteligência emocional e promover autoconhecimento"*. Nunca usar *"comprovado"*, *"rigor clínico"*, *"mapa científico completo"*, *"cura"*, *"tratamento"*, *"substitui terapia"*. Manter o arquivo entre 1 e 2 páginas (~500–800 palavras).

- [x] **3.1** Reescrever `01_Estrategia/01.2_Mercado/01.2.01_Panorama.md` mantendo `tipo: brief`, `status: validado` e todas as métricas-trava das Seções 5 a 8:
  - **Seção 1 (`## 1. A aposta e a proposta de valor`):** Substituir o parágrafo telegráfico explicando a real potência do **Algoritmo Emocional**: ocupa o vazio real entre a superficialidade passiva de apps de meditação (3,3% de retenção D30) e o atrito de custo/agenda/exposição da terapia tradicional (52,5% dos médicos temem falta de confidencialidade). Entrega um sistema determinístico e completo em autosserviço que transforma percepções subjetivas em ação diária: mapeia 14 emoções em 5 grupos (com desdobramento B2H em Estresse Clínico), ordena videoaulas por perfil, desbloqueia áudios somáticos na **Farmácia Emocional** após a prática de iniciação, protege percepções no **Diário Emocional** criptografado com histórico portátil (sem paywall sobre memórias) e sustenta consistência em **Comunidade** sem métricas de ego — tudo sem reviver traumas nem expor intimidade.
  - **Seção 2 (`## 2. Onde jogamos`):** Entrada estratégica por Profissionais de Saúde (`B2H`, via uso próprio e recomendação espontânea com redução de CAC de 50%–80%), seguida por Público Geral (`B2C` + 8 micro-audiências) e B2B via venda direta Enterprise (> 500 vidas) e Associações/Corretoras para PME; mantendo operadoras, agregadores (como dependência inicial) e setor público fora do foco imediato.
  - **Seção 3 (`## 3. Como vencemos e arquitetura de preços`):** Consolidar os diferenciais integrados e explicitar a escada completa de preços vinculada a `[[01.3.03_Portfolio]]` e `[[00.07_LivroRazao]]` (citando nominalmente `Workshop Burnout R$ 67,00`, `Workshop Estresse Clínico R$ 87,00`, `Acesso Avulso R$ 69,00`, `eBooks R$ 19,90–29,90` e `Plano Completo anual R$ 690,00 Geral / R$ 890,00 Saúde`), ancorando o múltiplo em metodologia, privacidade e dados longitudinais.
  - **Seções 4 a 9:** Polir a redação das Seções 4 (`Decidido`), 5 (`Hipóteses`), 6 (`Proibido`), 7 (`Números que governam`), 8 (`O que muda a decisão`) e 9 (`Para aprofundar`), preservando 100% dos números (`10%–14%`, `>= 30%`, `R$ 800 / 38%`, `LTV/CAC >= 3x`, `teto 25%`, `k >= 10`, piso `R$ 690`) e adicionando entrada na Seção 10 (`Histórico de alterações`).
- [x] **3.2** Editar `00_Nucleo/00.07_LivroRazao.md`:
  - Na linha 27 (`P02-N04` — `Assinatura anual Homeostatica — saúde`), atualizar `R$ 790/ano (12x R$ 948) *(faixa: 65,83/mês à vista)*` para **`R$ 890/ano *(faixa: R$ 74,17/mês à vista; alinhado a 01.3.03)*`** (e atualizar `revisado:` + `## 3. Histórico de alterações`).
- **Critério de conclusão:** `01.2.01_Panorama.md` reflete a proposta de valor integral sem tom estéril e com preços 100% reconciliados com `01.3.03_Portfolio` e `00.07_LivroRazao`.

---

### Frente 4 — Reestruturação de `01.2.03_Concorrencia.md`, `01.2.05_Moat.md` e Copy Comparativa em `03.4.02`
- [x] **4.1** Reescrever `01_Estrategia/01.2_Mercado/01.2.03_Concorrencia.md`:
  - **Correção imediata:** Remover o resíduo `uma vi` existente na linha 15 logo abaixo do `---` do frontmatter.
  - **Seção 1 (`## 1. Quadro Executivo`):** Manter e refinar conforme o panorama competitivo atual.
  - **Seção 2 (`## 2. Universo Competitivo Funcional`):** Converter os parágrafos de lista corrida em **duas tabelas claras**:
    - `### 2.1. Arena B2C e B2H (7 categorias)` — colunas: `Categoria`, `Players de Referência`, `Modelo de Entrega`, `Limitação Estrutural vs. Homeostatica`.
    - `### 2.2. Arena B2B e B2B2C (7 categorias)` — colunas: `Categoria`, `Players de Referência`, `Modelo de Entrega`, `Limitação Estrutural vs. Homeostatica`.
  - **Seção 3 (`## 3. Onde o Algoritmo Emocional Transforma a Experiência do Usuário`):** Reescrever focando na **transformação real** entregue pelas features integradas vs. superficialidade competitiva:
    1. *Diagnóstico educativo de prioridades em vez de biblioteca solta:* Mapeamento 25q → 140q com lógica determinística de priorização ordena o que mais impacta o corpo hoje (vs. apps passivos de meditação ou chats genéricos de IA que validam tudo acriticamente).
    2. *Protocolo somático desbloqueado com contexto (Trava de Iniciação + Farmácia Emocional):* Videoaula por perfil (`Full` / `Full_health`) ensina o mecanismo fisiológico antes de liberar o áudio tático na Farmácia Emocional (10 min de execução prática, sem precisar reviver traumas nem expor intimidade).
    3. *Continuidade soberana (Diário Criptografado + Histórico Portátil sem Paywall):* Ao contrário de apps que bloqueiam o próprio histórico ao cancelar, o usuário retém seus registros criptografados e relatórios longitudinais exportáveis.
    4. *Comunidade moderada sem ego + Gamificação por consistência:* Apoio mútuo horizontal sem seguidores, likes ou ranking social, com proteção determinística contra crise (CVV 188 / SAMU 192).
    5. *B2B além do checklist NR-1:* Regulação diária em autosserviço com painel irreversivelmente anonimizado (`k >= 10` / `k >= 15`) e custo previsível por vida (vs. EAPs com < 5% de adesão ou sessões clínicas 1:1).
  - **Seção 4 (`## 4. Matriz Comparativa Multidimensional — Versão Completa Vault`):** Reproduzir integralmente a tabela da imagem anexa com coluna adicional de **Diferencial Prático / Evidência**:

    | Bloco | Critério | Algoritmo Emocional | Apps de Meditação | Agentes de IA | Terapia Tradicional | Diferencial Prático / Fundamento |
    | :--- | :--- | :---: | :---: | :---: | :---: | :--- |
    | **Metodologia** | Mapeamento emocional | ✅ | ❌ | ❌ | ⚠️ | 25q (5 grupos) e 140q (14 emoções) com ranqueamento determinístico de impacto |
    | **Metodologia** | Protocolos por emoção | ✅ | ❌ | ❌ | ⚠️ | Videoaula + prática somática + áudio específico para cada uma das 14 emoções |
    | **Metodologia** | Jornada personalizada | ✅ | ❌ | ⚠️ | ✅ | Lógica de priorização ordena a trilha pelo estado emocional predominante |
    | **Metodologia** | Base científica | ✅ | ⚠️ | ⚠️ | ✅ | Curadoria investigativa de bases fisiológicas (SNA, HPA/SAM) com referências rastreáveis |
    | **Experiência e Privacidade** | Sem reviver traumas | ✅ | ✅ | ⚠️ | ❌ | Foco em regulação autonômica presente, sem exposição narrativa forçada |
    | **Experiência e Privacidade** | Sem expor intimidade | ✅ | ✅ | ⚠️ | ❌ | Autosserviço 100% privado; usuário não precisa relatar vida pessoal a terceiros |
    | **Experiência e Privacidade** | Diário privado | ✅ | ⚠️ | ❌ | ❌ | Diário Emocional criptografado (AES-256-GCM) com histórico portátil sem paywall |
    | **Experiência e Privacidade** | Desafios gamificados | ✅ | ⚠️ | ❌ | ❌ | Gamificação por consistência e níveis sem métricas de ego |
    | **Modelo e Ecossistema** | Sem agendamento | ✅ | ✅ | ✅ | ❌ | Disponível 24/7 em celular e computador no intervalo do plantão ou rotina |
    | **Modelo e Ecossistema** | Sem custo por sessão | ✅ | ✅ | ✅ | ❌ | Acesso ilimitado anual sem barreira de R$ 250+/sessão |
    | **Modelo e Ecossistema** | Comunidade de apoio | ✅ | ❌ | ❌ | ❌ | Comunidade moderada sem likes/seguidores, unindo B2C e B2H |
    | **Modelo e Ecossistema** | Trilha personalizada | ✅ | ❌ | ❌ | ❌ | Sequência ordenada por emoção (aula + trava de iniciação + Farmácia Emocional) |

  - **Seção 5 (`## 5. Faixa de Preço de Referência e Claims`):** Atualizar com os valores exatos de `01.3.03_Portfolio.md` (`R$ 67` Workshop Burnout, `R$ 87` Workshop Estresse Clínico, `R$ 69` Avulso pós-eBook, `R$ 690/ano` Geral, `R$ 890/ano` Saúde) vs. apps B2C (`R$ 79,90–229,90/ano`, mediana `R$ 189,90`) e terapia presencial (`~R$ 250–590/sessão`), mantendo a auditoria de claims.
  - **Seção 6 (`## 6. Implicações Estratégicas`) e Seção 7 (`## 7. Histórico de alterações`).**

- [x] **4.2** Editar `03_Operacional/03.4_Marketing/03.4.02_CampanhasECopys.md`:
  - Promover frontmatter de `tipo: slot` / `status: pendente` para `tipo: conteudo` / `status: rascunho` (aguardando validação final do Founder junto às demais peças), atualizando `revisado`.
  - Criar `## 1. Bloco Comparativo — Página de Vendas / Site (Versão Enxuta)` contendo:
    - Headline e subheadline persuasivas (sem clichês de IA, sem travessões excessivos, com foco na dor real e no mecanismo do Algoritmo Emocional).
    - **Tabela comparativa enxuta** para interface pública (12 critérios nos 3 blocos: *Metodologia*, *Experiência e Privacidade*, *Modelo e Ecossistema*, com micro-textos curtos e escaneáveis explicando o ganho direto para o usuário).
    - **Aviso Legal Obrigatório (STJ REsp 1.802.787/SP):** *"Programa educativo de regulação emocional e bem-estar. Ajuda a regular emoções, melhorar a inteligência emocional e promover autoconhecimento. Não substitui diagnóstico, psicoterapia ou cuidado médico. Em caso de crise, busque CVV 188 ou SAMU 192."*
  - Criar `## 2. Demais Entregas de Campanhas e Copys (Pendentes)` mantendo explícitos os marcadores `[Slot: Textos de anúncios pagos, sequências de e-mail pós-Mapeamento 25q e variações A/B aguardando produção na Onda 1 pré-lançamento]`.

- [x] **4.3** Editar `01_Estrategia/01.2_Mercado/01.2.05_Moat.md`:
  - Linha 34: corrigir `R$ 690–790` para **`R$ 690–890`**.
  - Alinhar a tabela da Seção 1 e Seção 2 às 5 frentes combinadas de `01.2.03_Concorrencia.md` (Arquitetura Metodológica 140q + Protocolos por emoção; Farmácia Emocional com trava de iniciação; Diário criptografado sem paywall + histórico portátil; Comunidade moderada sem ego; Governança `k >= 10/15` + Margem Web/Pix ~89%).
  - Atualizar `revisado` e `## 4. Histórico de alterações`.

- [x] **4.4** Sincronizar `03_Operacional/03.4_Marketing/03.4.00_mapa.md` (mover `03.4.02_CampanhasECopys` para a lista ou marcar que já possui o bloco comparativo de vendas em `status: rascunho`) e atualizar a nota correspondente em `02_Tatico/02.3_IniciativasEProjetos/02.3.04_BacklogLancamento.md` (§2.5).
- **Critério de conclusão:** `01.2.03` sem resíduo textual e com tabelas + matriz completa, `03.4.02` com tabela pronta para site dentro das travas de `02.1.01`, e `01.2.05` sincronizado nos ativos e no preço `R$ 690–890`.

---

### Frente 5 — Reconstrução de `01.2.04_ValueChain.md` por Segmento e Nicho
- [x] **5.1** Reescrever `01_Estrategia/01.2_Mercado/01.2.04_ValueChain.md` (mantendo a concisão de `01_Estrategia`, ~1,5–2 páginas, `status: validado`) com a estrutura abaixo:
  - **Seção 1 (`## 1. Mapa Visual da Cadeia de Valor por Frente`):** Diagrama `mermaid` (`flowchart LR`) mostrando os 3 fluxos paralelos partindo de `Homeostatica`: `Frente B2C Direto (+ 8 Nichos)`, `Frente B2H (+ Loop Espontâneo)` e `Frente B2B (Direto Enterprise + Indireto PME)`.
  - **Seção 2 (`## 2. Cadeia de Valor por Segmento e Nicho`):** Subseções detalhadas para cada frente mapeando **Elos da Cadeia**, **Parceiros Potenciais** e **Pontos de Captura de Valor**:
    - `### 2.1. B2C Direto (Público Geral + 8 Micro-Audiências)`:
      - *Elos:* Conteúdo educativo/SEO YMYL (`03.4.01_Sintomas`, `03.4.02_Relatos`, YouTube/Redes, topo/meio Meta/TikTok, Search) → Isca & Frontend (`Mapeamento 25q`, `eBooks R$ 19,90–29,90`, `Livro-Tese`, `Livro Cases`, `Caderno 21d`, `Workshop Burnout R$ 67`, `Avulso R$ 69`) → Checkout Web/Pix (Guru/Pagar.me) → Core `Full` (`R$ 690/ano`) → Retenção & MGM (`15%` desc. + `200 pts` após 7d).
      - *Parceiros potenciais & Nichos:* Micro-influenciadores com disclosure CONAR nas **8 micro-audiências** (professores, gestantes/pais, atletas, servidores públicos, vestibulandos/concurseiros, DCNT/autoimunes, profissionais de segurança, emagrecimento).
      - *Captura de valor:* Margem Web/Pix `~80%–89%` (vs. `64%` lojas), conversão opt-out (`10%–14%`), upsells/order bumps de AOV e renovação anual por pontos.
    - `### 2.2. B2H e Indicações (Profissionais de Saúde — Prioridade 1)`:
      - *Elos:* Aquisição técnica (Search Saúde, SEO YMYL com RT, LinkedIn, Congressos, Sociedades e Ligas) → Entrada (`Mapeamento 25q Saúde`, `Workshop Estresse Clínico R$ 87`) → Core `Full_health` (`R$ 890/ano` + 15 Dossiês Vancouver) → High Ticket (`Mentoria em Grupo R$ 6.000/ano` + futuro 1-a-1 `R$ 500/sessão` em CRM isolado) → **Loop B2H → B2C** (uso próprio gera recomendação espontânea a pacientes/pares).
      - *Parceiros potenciais:* Sociedades científicas e ligas acadêmicas (`SBC`, `ABP`, `ABLAC`), associações de classe, criadores técnicos com registro ativo (autarquias CFM/CFP/Cofen/CFO não comercializam acesso).
      - *Captura de valor & Trava ética:* Ticket anual superior (`R$ 890`), High Ticket (`R$ 6.000/ano`) e **redução de CAC B2C em 50%–80%**. **Proibida** qualquer remuneração/comissão por indicação a médicos e dentistas (Res. CFM 2.460/2026 e CFO Art. 20, III).
    - `### 2.3. B2B / Corporativo e Canais Indiretos (RH, SESMT e Executivos)`:
      - *Elos:* Venda Direta Enterprise (`> 500 vidas` e Executivos via LinkedIn ABM, Webinars, Inside Sales e `Imersões B2B base R$ 5.000+`) vs. PME/SMB via **Associações** e **Corretoras** → Validação técnica (`RH + SESMT / Medicina do Trabalho`, posicionado estritamente como **camada complementar à NR-1** sem gerar PGR/PCMSO/CAT) → Entrega Corporativa (`Full_b2b` / `Full_health_b2b` + Painel Agregado `k >= 10/15`).
      - *Parceiros potenciais e blindagem:* Associações (72,4% líquida), Corretoras (60,2%), HR Techs/EAPs (embed/SSO, 25%), Agregadores (`Wellhub/TotalPass/Flash` — somente pós-validação direta, Web/PWA, proteção 60–90d, clawback 30–90d, **teto de 25% da receita**); Setor Público após RT/ISO 27001; Operadoras adiadas e Telco/SVA evitados.
      - *Captura de valor:* Receita recorrente anual por vida sem custo clínico 1:1, renovação B2B de referência (`84%`) e venda adicional de imersões.
  - **Seção 3 (`## 3. Comparativo Econômico dos 8 Arquétipos de Canal`):** Preservar integralmente a tabela calibrada com `P = R$ 240/vida` e decisões estratégicas.
  - **Seção 4 (`## 4. Implicações e Regras de Canal`) e Seção 5 (`## 5. Histórico de alterações`).**
- **Critério de conclusão:** Cadeia de valor desdobrada claramente para B2C (+ 8 nichos), B2H (+ loop ético sem comissão) e B2B (+ parceiros e captura de valor), alinhada a `01.6.03_GoToMarket` e `01.3.03_Portfolio`.

---

### Frente 6 — Guia Técnico de Banco de Dados & Compliance Global (`03.1.09_ArquiteturaBancoECompliance.md`)
**Princípio estrutural exigido pelo Founder:** O guia deve separar claramente o **Núcleo Técnico Comum (Baseline Global)** dos **Parâmetros Configuráveis por Jurisdição (`jurisdiction_policy`)**, explicitando onde cada lei (**LGPD/Brasil**, **GDPR/UK**, **HIPAA/FTC/EUA**) é mais rígida ou mais flexível — para evitar adotar uma regra guarda-chuva excessivamente restritiva onde não é legalmente exigida.

- [x] **6.1** Criar `03_Operacional/03.1_ProdutoTecnologia/03.1.09_ArquiteturaBancoECompliance.md`:
  - Frontmatter: `tipo: referencia`, `bloco: Produto e Tecnologia`, `status: validado`, `resumo: "Arquitetura técnica de banco de dados em 4 zonas, criptografia, auditoria, retenção, anonimização e matriz parametrizada de compliance por região (LGPD, GDPR/UK e HIPAA/EUA)."`, `revisado`, `depende_de: ["[[01.5.02_Governanca]]", "[[01.5.03_Dados]]", "[[01.6.06_Regulatorio]]", "[[03.1.05_TechStack]]"]`, `tags: [operacional, tecnologia, banco-de-dados, lgpd, gdpr, hipaa, privacidade, seguranca]`.
  - Estruturar obrigatoriamente nas **8 seções numeradas** abaixo:
    - **Seção 1 (`## 1. Princípio de Arquitetura Parametrizada (Anti-Guarda-Chuva)`):**
      - Explicar a tabela de configuração **`jurisdiction_policies`** (`region_code`: `BR`, `EU_UK`, `US_B2C`, `US_HIPAA`) que parametriza limites operacionais por região/tenant (ex.: corte `k` mínimo, prazo de retenção de logs de acesso, SLA de DSAR, gate etário, necessidade de BAA), permitindo operar com rigor máximo onde exigido sem engessar mercados ou segmentos onde a lei admite flexibilidade.
    - **Seção 2 (`## 2. Matriz Comparativa de Rigor por Região (LGPD × GDPR/UK × HIPAA/EUA)`):**
      - Tabela comparativa explícita mostrando o que é mais rígido em cada região e o parâmetro adotado no banco:

      | Dimensão Técnica / Legal | Brasil (`LGPD` + `ECA Digital` + `NR-1`) | UE / Reino Unido (`GDPR` / `UK GDPR` + `EU AI Act`) | EUA (`FTC HBNR / MHMDA` B2C vs. `HIPAA` se Covered/BA) | Parâmetro no Banco / Regra de Flexibilidade |
      | :--- | :--- | :--- | :--- | :--- |
      | **Anonimização / Corte `k` B2B** | Lei (Art. 12) não fixa número único (`k`); critério é impossibilidade razoável de reversão. **Padrão Homeostatica vigente (`00.05`):** `k >= 10` (geral) e `k >= 15` (assimétrico) + supressão secundária. (`k >= 5` depende de análise de risco e `⚖️`). | Recital 26 exige risco insignificante de reidentificação (*singling out*, *linkability*, *inference*); não fixa número único (`k >= 5` a `10+` conforme contexto/guia local). | HIPAA **Safe Harbor** exige remoção dos **18 identificadores** (ou parecer *Expert Determination* §164.514(b)). B2C puro segue FTC/MHMDA. | Colunas `min_k_general` e `min_k_asymmetric` em `jurisdiction_policies` (default BR/Constituição: `10`/`15`; flexível por país/contrato após `⚖️`). + flag `hipaa_safe_harbor_strip`. |
      | **Retenção de Logs de Acesso** | **Mínimo 6 meses** (Marco Civil / `P12-N07`). | **Sem prazo mínimo fixo;** princípio de **minimização** (reter apenas pelo estritamente necessário — excesso gera risco). | **HIPAA:** **6 anos** para registros/políticas/auditoria PHI (45 CFR §164.530(j)). B2C sem HIPAA: conforme política de segurança. | `access_log_ttl_days` por região (`180` BR; `90–180` minimizado UE; `2190` apenas se `US_HIPAA`). |
      | **Incidentes & Notificação** | Guarda **5 anos** (`P12-N05`). Notificação ANPD: `3 dias úteis` vs. `6d/20d/3m` (`P12-N04` `em conflito ⚖️` — adotar piso conservador de **3 dias úteis** até parecer). | Notificação à autoridade em **72 horas** (Art. 33 GDPR — **mais rígido em prazo de notificação**). | **HIPAA:** até **60 dias** (HHS/afetados; FTC HBNR 60 dias ou sem demora injustificada). | `incident_notify_hours` (`72h` UE/UK e piso conservador BR `72h úteis`; `60d` EUA). |
      | **SLA Titular (Exclusão / Portabilidade)** | **15 dias** (LGPD Art. 18/19 — **mais curto que GDPR/EUA**). | **1 mês (30 dias)** (prorrogável +2m em casos complexos — Art. 12(3)). | **30 dias** (HIPAA acesso PHI) / **45 dias** (CCPA/MHMDA). | `dsar_sla_days` (`15` BR; `30` UE/UK; `30/45` EUA). |
      | **Base Legal / Consentimento Sensível** | **Consentimento específico e destacado** (Art. 11, I LGPD); vedado legítimo interesse/tutela da saúde no autosserviço. | **Consentimento explícito** (Art. 9(2)(a) GDPR) + DPIA/RIPD + Representante Art. 27. | **B2C:** FTC HBNR + MHMDA (consentimento separado para coleta e compartilhamento). **HIPAA:** requer **BAA** + Authorization fora de TPO. | `consent_schema_version` + flags granulares independentes; `requires_baa = true` apenas no perfil `US_HIPAA`. |
      | **Gate Etário (Menores)** | **18+** no MVP (ou vinculação parental obrigatória até 16 anos — ECA Digital, Lei 15.211/2025). | **16 anos** padrão GDPR Art. 8 (flexível até **13 anos** por Estado-Membro, ex.: UK 13, ES 14). | **13 anos** (COPPA federal; observar leis estaduais mais rígidas). | `min_age_unsupervised` por `region_code` (default MVP `18` enquanto sem fluxo parental). |
      | **Regras de IA em Produção** | IA apenas interna (código/conteúdo); zero dados de usuário; detecção de crise 100% determinística (`00.05`). | **EU AI Act Art. 5(1)(f) proíbe** inferência de emoções por IA no trabalho/educação (**mais rígido na UE**). | Sem proibição federal equivalente no autosserviço, mas BAA obrigatório se PHI tocar provedor. | Baseline global `ai_user_data_egress = false` já atende inclusive ao veto mais rígido da UE. |
      | **Residência & Subprocessadores** | Primário em São Paulo (`sa-east-1`); transferências auxiliares via SCCs/ANPD. | Dados residentes em `EEA/UK` (`eu-west-1` / `eu-central-1`) ou adequação/SCCs + TIA. | **BAA obrigatório** com 100% dos provedores que tocam PHI (ex.: tiers Enterprise); provedores sem BAA bloqueados. | Coluna imutável `data_region` no cadastro + roteamento regional + whitelist de provedores com `DPA`/`BAA`. |

    - **Seção 3 (`## 3. Modelagem Lógica e Isolamento de PII (4 Zonas no PostgreSQL)`):**
      - `zone1_identity` (`users`, `subscriptions`, `user_consents`, `org_memberships`): PII cadastral + IDs de pagamento (`Guru`/`Pagar.me`/`Stripe`); RLS `auth.uid() = id`.
      - `zone2_emotional_vault` (`mapping_responses`, `mapping_scores`, `journal_entries`, `dream_logs`): separada da PII direta por pseudônimo/chave opaca (`vault_subject_id` via ponte protegida ou schema segregado), RLS estrito do titular, e **zero leitura** para `B2B_manager`, `Health_manager`, `Moderator` e `Admin` (texto de Diário).
      - `zone3_analytics_agg` (`b2b_org_aggregates`, `cohort_emotion_stats`): exclusivamente agregados gerados por `Trigger.dev` / funções `SECURITY DEFINER`, **sem `user_id` e sem texto livre**.
      - `zone4_clinical_crm` (futura infraestrutura segregada): banco e CNPJ isolados para módulo 1-a-1 (`R$ 500/sessão`), guarda 20 anos (Lei 13.787/2018 vs. 5 anos CFP `⚖️`), sem cruzamento com Zonas 1–3.
    - **Seção 4 (`## 4. Criptografia em Trânsito, em Repouso e Gestão de Chaves`):**
      - TLS 1.3 (`HSTS`); AES-256 em repouso (Supabase, Cloudflare R2/Stream, Upstash Redis sem PII sensível); **Envelope Encryption (AES-256-GCM)** via KMS nas colunas textuais de `journal_entries` e `dream_logs`; hash SHA-256 com salt em logs de crise; scrubbing automático de PII antes de enviar telemetria/erros para `PostHog` e `GlitchTip`.
    - **Seção 5 (`## 5. Trilhas de Auditoria Imutáveis e Protocolo de Crise`):**
      - Tabela `audit_logs` *append-only* (triggers/permissões bloqueando `UPDATE` e `DELETE` pela aplicação) rastreando RBAC, alterações de consentimento, DSAR, moderação (`03.1.07`) e acionamento determinístico de crise (log em hash retido por 5 anos).
    - **Seção 6 (`## 6. Consentimento Granular, Gate Etário e Direitos do Titular (DSAR)`):**
      - Tabela `user_consents` versionada (*append-only*) com consentimentos separados e não pré-marcados (Núcleo Emocional sensível, Comunidade, Push/Notificações, Vinculação B2B); bloqueio 18+ no cadastro; workflow assíncrono em `Trigger.dev` para **portabilidade JSON/PDF sem paywall** e **exclusão / crypto-shredding** dentro do `dsar_sla_days` da região (15d BR / 30d UE).
    - **Seção 7 (`## 7. Motor de Anonimização B2B e Supressão Secundária`):**
      - Lógica SQL/RPC para Painel B2B (`B2B_manager` / `Health_manager`): lê `min_k_general` e `min_k_asymmetric` da `jurisdiction_policies` (default `10` e `15` no BR conforme `[[00.05_Constituicao]]`), bloqueia recortes abaixo do limite e aplica **supressão secundária** (suprime também o 2º menor grupo se apenas 1 grupo ficar abaixo de `k`, impedindo reidentificação por subtração).
    - **Seção 8 (`## 8. Checklist de Prontidão Internacional e Pendências Jurídicas ⚖️`):**
      - ROPA, DPAs/SCCs, ISO 27001/SOC 2 dos subprocessadores (`03.1.05`), egress block garantindo zero dados de usuário em LLMs externos, pré-requisitos para ativar `EU_UK` (Art. 27 + DPIA) e `US_HIPAA` (BAAs + MFA + logs 6 anos + Safe Harbor), e listagem das pendências `⚖️` herdadas de `[[01.6.06_Regulatorio]]` (prazos ANPD, validação de `k` por região, guarda de prontuário).
- [x] **6.2** Editar `03_Operacional/03.1_ProdutoTecnologia/03.1.00_mapa.md`:
  - Adicionar `- [[03.1.09_ArquiteturaBancoECompliance]]: Arquitetura de banco de dados em 4 zonas, criptografia, auditoria, anonimização e matriz parametrizada de compliance por região (LGPD, GDPR e HIPAA).` na Seção 3 (*Arquivos vigentes*) e na Seção 4 (*Documentos oficiais*).
  - Atualizar `revisado` e Seção 7 (*Histórico de alterações*).
- [x] **6.3** Editar `03_Operacional/03.1_ProdutoTecnologia/03.1.02_Specs.md` (incluir `[[03.1.09_ArquiteturaBancoECompliance]]` em `depende_de` e `Insumos necessários`) e `03_Operacional/03.1_ProdutoTecnologia/03.1.05_TechStack.md` (Seção 2, linha `Prontidão de privacidade`, apontando `[[03.1.09_ArquiteturaBancoECompliance]]`).
- [x] **6.4** Editar `00_Nucleo/00.03_IndiceDePerguntas.md` (Seção `## 9. Camada Operacional`), adicionando:
  - `- Como o banco de dados implementa as 4 zonas, criptografia, auditoria e regras diferenciadas por região (LGPD, GDPR e HIPAA)? → [[03.1.09_ArquiteturaBancoECompliance]]`
- **Critério de conclusão:** `03.1.09` criado com clara separação entre baseline técnico global e matriz parametrizada por região, evitando regra guarda-chuva rígida, e 100% integrado em `03.1.00_mapa`, `03.1.02`, `03.1.05` e `00.03`.

---

### Frente 7 — Validação Final, Continuidade e Arquivamento do Plano
- [x] **7.1** Executar os scripts determinísticos de verificação na raiz do workspace:
  - `python3 auditoria/audit.py`
  - `python3 auditoria/auditar_conteudo.py`
  - Confirmar **0 erros** de integridade, caminhos, links quebrados ou termos proibidos nos arquivos criados/alterados.
- [x] **7.2** Validar sintaxe YAML do frontmatter de todos os arquivos editados/criados (especialmente `02.1.01_DiretrizesDeComunicacao.md`).
- [x] **7.3** Atualizar `PROJECT_STATE.md` na raiz do projeto com o resumo completo das entregas realizadas e o próximo passo exato.
- [x] **7.4** Somente após 100% dos checkboxes anteriores estarem marcados (`[x]`), mover este arquivo de `_planos/` para `99_Arquivo/99.6_PlanosExecutados/PLAN-20261213-2206_RefinamentoMercadoInfra.md` e registrar a entrada na tabela de `99_Arquivo/99.00_mapa.md` conforme `.agent/rules/00-governanca-vault.md` §4.3.
