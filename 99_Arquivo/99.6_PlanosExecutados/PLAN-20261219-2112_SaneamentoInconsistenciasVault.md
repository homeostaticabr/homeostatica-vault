---
tipo: plano
bloco: Infraestrutura
status: validado
resumo: Plano específico para sanar todas as inconsistências técnicas, bibliográficas, editoriais, de marca e de auditoria identificadas na leitura integral do vault ativo (exceto 99_Arquivo), com 12 decisões prévias para aprovação do fundador.
revisado: 19/12/2026
tags:
  - plano
  - saneamento
  - auditoria
  - governanca
  - conteudo
  - brand
---

# Plano de Saneamento Integral de Inconsistências do Vault

## 1. Objetivo e escopo fechado

Sanar integralmente todas as inconsistências residuais identificadas na leitura completa dos **216 arquivos Markdown** e dos ativos técnicos/de auditoria do cofre ativo `02_Homeostatica` (excluindo `99_Arquivo/`), sem inferir nenhuma decisão estratégica, editorial ou de governança.

**O que entra no escopo (7 frentes):**
1. **Produto, Tecnologia e Prompts Internos** (`03.1` e `03.2.06` / `03.2.08` Playbook).
2. **Integridade Científica e Bibliográfica** (`03.2.03_TextosDasEmocoes` e `03.2.08_Dossies`).
3. **Roteiros de Vídeo** (`03.2.04_RoteirosDeVideo`).
4. **Livros e eBooks** (`03.2.07_LivrosEEbooks`).
5. **Marketing: Sintomas, Relatos e JTBD** (`03.4_Marketing`).
6. **Identidade Visual, Tokens e Motor Editorial** (`02_Tatico/02.09_Brand`).
7. **Suíte Determinística de Auditoria** (`auditoria/`) e **Higiene de `_planos/`**.

**Fora de escopo (estrito):**
- Não criar conteúdo novo de Onda 1 do Backlog de Lançamento (ex.: 14 roteiros da Farmácia Emocional, `01.11_BusinessModel`, PRD/Specs, Termos LGPD, Protocolo de Crise, capítulos do Livro-Tese ou Livro de Cases).
- Não ler, editar ou mover nada dentro de `99_Arquivo/`, exceto se o fundador aprovar explicitamente **D12** (arquivamento do plano anterior já concluído).
- Não alterar a substância das narrativas autorais protegidas (`03.4.02_Relatos`, `01.01_Identidade`).

---

## 2. Decisões pendentes de aprovação do fundador (não inferir)

Nenhuma tarefa vinculada às decisões abaixo será executada antes da sua resposta explícita. Responda no formato curto (ex.: `D1=A, D2=A, ...`) ou indique ajustes pontuais:

### D1 — Quantidade oficial de Dossiês Científicos B2H (`14` vs. `15`)
- **Conflito encontrado:** `03.2.08.00_mapa.md`, `01.02_Core.md` e `01.06_Portfolio.md` definem **14 Dossiês B2H** (unificando Burnout dentro de `05_Estresse/EstresseClinico.md`). Porém `03.2.08.01_PlaybookDossies.md` ainda lista **15 Dossiês** e prevê um arquivo `05_Estresse/Burnout.md` que não existe.
- **Opção A (Recomendada):** Confirmar **14 Dossiês B2H** e atualizar `03.2.08.01_PlaybookDossies.md` (15 → 14, removendo a linha de `Burnout.md`).
- **Opção B:** Produzir `05_Estresse/Burnout.md` em separado e atualizar `03.2.08.00_mapa.md` (e demais referências) para 15.

### D2 — Contagem de emoções na camada de Livros e eBooks (`14` vs. `15`)
- **Conflito encontrado:** A taxonomia canônica (`00.04_Glossario`, `01.02_Core`) fixa **14 emoções** (com `Estresse Clínico` como desdobramento B2H do Grupo 5). Porém `03.2.07.01_EbooksEmocaoUnica/` possui **15 eBooks** (inclui `EstresseClinico_Ebook_PublicoGeral.md`, embora `01.06_Portfolio.md` defina eBooks como exclusivos B2C) e `Outline_LivroCases.md` declara **15 emoções** (45 casos = 3×15), enquanto `Outline_LivroTese.md` declara **14 emoções**.
- **Opção A (Recomendada):** Manter todos os 15 arquivos existentes e padronizar a redação em `03.2.07.00_mapa.md`, `Outline_LivroCases.md` e `Outline_LivroTese.md` como **"14 emoções canônicas + desdobramento Estresse Clínico"**.
- **Opção B:** Arquivar `EstresseClinico_Ebook_PublicoGeral.md` (restrito a B2C = 14 eBooks) e manter 14 emoções em toda a coleção.
- **Opção C:** Não alterar a redação atual de `Outline_LivroCases.md` nem de `EstresseClinico_Ebook_PublicoGeral.md`.

### D3 — Dessincronia de referências de `Medo` (`24` vs. `26` fontes)
- **Conflito encontrado:** `03.2.03.01.01_Medo.md` excluiu 2 fontes apenas-resumo (`#3 Silva 2024` e `#20 Pinheiro 2018`) e renumerou suas citações para `(1)–(24)`. Porém `00_ReferenciasCientificas.md#1. Medo` manteve **26 referências**, deslocando todas as citações `(3)` a `(24)` de `Medo.md` em relação ao catálogo central.
- **Opção A (Recomendada):** Remover `#3` e `#20` de `00_ReferenciasCientificas.md#1. Medo`, renumerar para `1–24` e recalcular o painel consolidado (`318` → `316` referências), alinhando catálogo e artigo.
- **Opção B:** Restaurar as 26 referências e renumerar as citações no corpo de `03.2.03.01.01_Medo.md`.

### D4 — Correção de metadados bibliográficos conflitantes e incompletos (`00_ReferenciasCientificas.md`, `03.2.03` e `03.2.08`)
- **Conflito encontrado:**
  - Autoria conflitante do mesmo artigo (`PMC12647085` / `10.3389/fpsyg.2025.1678930`): `Singh D, Bhushan B` em `Culpa #26` vs. `Tangney JP, et al.` em `Vergonha #19`.
  - Autores conflitantes em `Piretti et al., Brain Sci 2023;13(4):559` entre `Culpa #22` e `Vergonha #17`.
  - `Li et al. 2024` incompleto em `Vergonha #9` (completo em `Humilhacao #15`), `Esperidião-Antonio` incompleto em `Tristeza #18` (completo em `Vergonha #11`), `Abandono #8` sem página final (completo em `Traicao #8`).
  - **34 marcações em inglês** (`[Issue/pages not reported in source]`, etc.) em 7 dossiês + referências sem iniciais/autores (`Culpa #10/#24`, `Traicao #6/#9`, `EstresseClinico #12/#17`).
- **Opção A (Recomendada):** Verificar os DOIs/PubMed reais na web para corrigir com precisão 100% dos conflitos de autoria e preencher todos os metadados faltantes em `00_ReferenciasCientificas.md`, `03.2.03` e `03.2.08`.
- **Opção B:** Corrigir apenas os conflitos resolvidos internamente pelo próprio vault (sem consulta externa), mantendo as marcações faltantes sinalizadas para revisão manual futura.

### D5 — Padronização de layout editorial dos 15 eBooks (`03.2.07.01_EbooksEmocaoUnica/`)
- **Conflito encontrado:** Apenas `Abandono_Ebook_PublicoGeral.md` possui metadados do motor editorial (`colecao`, `rodape`), blocos `::: abertura` e diagrama `::: mermaid`; os outros 14 estão em Markdown simples. Além disso, há variações estruturais (4 eBooks sem `CVV 188 / SAMU 192` no aviso educativo; CTA antigo em `Medo`; erro de sentido em `Rejeicao` L146).
- **Opção A (Recomendada):** Corrigir imediatamente os defeitos de conteúdo/compliance nos 15 eBooks (erro em `Rejeicao` L146, CTA de `Medo`, `CVV 188 / SAMU 192` em `Injustica`/`Vergonha`/`Raiva`/`Traicao`, typos e frontmatter) **E** migrar os outros 14 eBooks para o formato editorial de `Abandono` (`colecao`, `rodape`, `::: abertura`, `::: mermaid`).
- **Opção B:** Corrigir apenas os defeitos de conteúdo/compliance e frontmatter agora, deixando a migração de blocos editoriais (`::: abertura` / `mermaid`) para a fase de diagramação em PDF.

### D6 — Placeholders `[SEU NOME]` e condução prática nos 30 roteiros de vídeo (`03.2.04_RoteirosDeVideo/`)
- **Conflito encontrado:** Todos os 30 roteiros contêm `[SEU NOME]` na fala de abertura (e no Slide 01 de `Ansiedade_B2H`), e as 28 aulas contêm `[PRÁTICA GUIADA DE 10 MINUTOS: ...]`.
- **Opção A (Recomendada):** Substituir `[SEU NOME]` por **`Bruno Blanco`** nos 30 roteiros (ou confirme se prefere apenas **`Bruno`**) e manter `[PRÁTICA GUIADA DE 10 MINUTOS: ...]` inalterado até a criação dos 14 roteiros da Farmácia Emocional.
- **Opção B:** Substituir `[SEU NOME]` apenas por **`Bruno`**.
- **Opção C:** Manter `[SEU NOME]` como placeholder por enquanto.

### D7 — Citações numéricas `[N]` no Teleprompter (`Parte 1`) dos roteiros de vídeo
- **Conflito encontrado:** 11 dos 28 roteiros de aula trazem marcações `[N]` dentro da `Parte 1: Roteiro para Teleprompter` (chegando a 50 em `Solidao_B2H`, 44 em `Injustica_B2H`, 31 em `Culpa_B2H`), enquanto os outros 17 mantêm `[N]` somente na `Parte 2: Slides`.
- **Opção A (Recomendada):** Remover todas as citações `[N]` e crases de código (`` `vmPFC` ``, `` `r = 0,20 a 0,29` ``) da `Parte 1` (Teleprompter), preservando os `[N]` apenas nos slides (`Parte 2`) para leitura limpa na gravação.
- **Opção B:** Manter `[N]` no teleprompter e remover apenas as crases de código.

### D8 — Alinhamento técnico de `03.1.06_MapaDoSite.md` e `03.1.09_ArquiteturaBancoECompliance.md`
- **Conflito encontrado:**
  - `03.1.09` ainda documenta **4 zonas** (incluindo `zone4_clinical_crm`), enquanto `01.12_Regulatorio.md` e `02.02_Governanca.md` consolidaram **3 zonas ativas** (`Cadastro`, `Cofre Emocional`, `Camada Analítica`).
  - `03.1.06` ainda descreve a Comunidade como **"Ambiente único"** (conflitando com `Comunidade B2C` + `Comunidade B2H`) e lista **"Acompanhamento Individual" / "CRM de acompanhamento"** como módulos do site (conflitando com `01.12_Regulatorio.md` L34, que define o 1-a-1 como serviço externo independente sem compartilhamento de dados).
- **Opção A (Recomendada):** Atualizar `03.1.09` para **3 zonas ativas** (mantendo eventual PJ clínica futura apenas como nota de segregação externa) e atualizar `03.1.06` para **2 ambientes de Comunidade (`B2C`/`B2H`)** e **transferência externa de contato sem CRM/agendamento interno**.
- **Opção B:** Manter `zone4_clinical_crm` e o CRM 1-a-1 documentados como visão futura explícita, corrigindo apenas a Comunidade para 2 ambientes e os links duplicados.

### D9 — Sincronização de `02_Tatico/02.09_Brand/` com `02.03_DesignSystem.md`
- **Conflito encontrado:**
  1. `design-tokens.css` e `brand-book.md` ainda usam a paleta antiga (`--color-brand-green`, `--color-brand-violet`, `--color-warning` e tokens de estado soltos) em vez da nova escala de alertas tom sobre tom (`--color-alert-success/warning/danger/info-*`) e da assinatura oficial (`"Recupere o equilíbrio do corpo e da mente através da inteligência emocional."`) vigentes em `02.03_DesignSystem.md`.
  2. `qa.mjs` bloqueia `#FFFFFF` (impedindo PDFs de impressão autorizados em `02.03_DesignSystem.md`) e bloqueia a palavra `"dossiê"` globalmente (regra válida apenas para slides, não para PDFs de Dossiês).
  3. `styles/deck.css`, `build.mjs` e `lib/deck-pptx.mjs` ainda usam `@theme marab`, `out/marab-theme.css` e `pptx.company = "Grupo Marab"`, conflitando com a independência visual da marca `homeostatica`.
  4. `brand-book.md` documenta apenas 6 das 12 logos presentes em `ativos/logos/` (faltam as 6 variantes `*-solida-*`).
- **Opção A (Recomendada):** Sincronizar integralmente `02.09_Brand/` com `02.03_DesignSystem.md` (tokens de alerta, assinatura oficial, documentar 12 logos, liberar `#FFFFFF` para impressão e `"dossiê"` em PDFs no `qa.mjs`, renomear `marab` → `homeostatica` no motor editorial, e corrigir bugs CSS/caminhos).
- **Opção B:** Corrigir apenas os bugs quebrados de CSS/caminhos (`capa-cheia`, `toc-sub-item`, `templates/exemplo.md`, margens A4, `Montserrat` em `.numero-valor`) sem mexer em tokens, `qa.mjs` nem no tema `marab` agora.

### D10 — Escopo de correção da suíte `auditoria/`
- **Conflito encontrado:** `audit.py` hoje **não ignora `99_Arquivo/`** (contradizendo `auditoria/README.md` e mascarando links quebrados que apontam para arquivos arquivados); `checagens/caminhos.py` tem bug de barra inicial (`"/99_Arquivo/"` nunca casa em caminhos relativos); `checagens/acionabilidade.py` gera links relativos quebrados (`../` em vez de `../../`); `checagens/referencias.py` busca `[N]` enquanto os textos usam `(N)` e tem regex frágil na seção 15; `auditar_conteudo.py` lista caminhos obsoletos (`01.4.06_ArquiteturaDeProdutos.md`); `auditar_traducao.py` retorna exit code `0` mesmo com erros.
- **Opção A (Recomendada):** Corrigir 100% dos bugs acima, excluir `99_Arquivo/` da varredura padrão de `audit.py` (alinhando a `AGENTS.md` e `README.md`) e atualizar `auditoria/README.md` documentando os 3 scripts e 5 checagens.
- **Opção B:** Corrigir apenas os bugs lógicos (`caminhos.py`, `acionabilidade.py`, `auditar_conteudo.py`) mantendo `99_Arquivo/` incluído no `audit.py`.

### D11 — Higiene formal em `03.2.03_TextosDasEmocoes/`, `03.4_Marketing/` e renomeação `JBTD` → `JTBD`
- **Conflito encontrado:**
  - `03.2.03`: 15 arquivos têm `depende_de` obsoleto (`00.05_Constituicao`, `01.4.01_Core`); `Luto.md` aponta para `[[99.4.00_ReferenciasCientificas#9. Luto]]`; `Raiva.md`, `Humilhacao.md`, `Tristeza.md` e `Culpa.md` têm trechos residuais em inglês; `Tristeza.md`, `Solidao.md` e `Raiva.md` têm espaços antes de vírgula/ponto-e-vírgula (` , ` / ` ; `); mistura de ponto vs. vírgula decimal; 4 arquivos com data `revisado` dessincronizada do histórico.
  - `03.4_Marketing`: pasta e arquivo usam sigla invertida `03.4.03_JBTD` / `03.4.03.01_JBTD_Medicos.md` (enquanto o conteúdo usa `JTBD`); `03.4.02.01_PlanoRelatosPessoais.md` usa `bloco: Produto e Conteúdo` (deveria ser `Marketing`); 31 arquivos sem `## Histórico de alterações`; typo `"decisao"` em `03.4.02.01.01_Medo.md`.
- **Opção A (Recomendada):** Executar toda a higiene mecânica (links, `depende_de`, tradução de resíduos em inglês, pontuação ` , `/` ; `, padronização de vírgula decimal PT-BR, `bloco` e typo `"decisao"`) **E** renomear `03.4.03_JBTD` → `03.4.03_JTBD` propagando todos os wikilinks e mapas.
- **Opção B:** Executar a higiene interna de links/frontmatter/resíduos em inglês, mas **manter** o nome atual da pasta `03.4.03_JBTD` para evitar churn de caminhos.

### D12 — Autorização para tocar `99_Arquivo/` (encerramento do plano anterior)
- **Pendência:** O plano anterior `_planos/PLAN-20261219-1836_AlinhamentoRegrasELinksVault.md` já concluiu 100% das tarefas técnicas (Fases 1–6), restando apenas o item `6.5` (mover para `99_Arquivo/99.6_PlanosExecutados/` e registrar no índice). Conforme `AGENTS.md`, tocar `99_Arquivo/` exige autorização expressa do fundador.
- **Opção A (Recomendada):** Autorizo mover `PLAN-20261219-1836_AlinhamentoRegrasELinksVault.md` para `99_Arquivo/99.6_PlanosExecutados/` e registrar em `99_Arquivo/99.6_PlanosExecutados/99.6.00_mapa.md` (ou `99.00_mapa.md`).
- **Opção B:** Manter `PLAN-20261219-1836_AlinhamentoRegrasELinksVault.md` em `_planos/` por enquanto (zero toque em `99_Arquivo/`).

---

## 3. Lista exata de arquivos a ler/editar

### Governança, Planos e Continuidade
- `PROJECT_STATE.md` (atualizar ao final)
- `_planos/PLAN-20261219-1836_AlinhamentoRegrasELinksVault.md` (mover se **D12 = A**)
- `03_Operacional/03.8_PlanosDeExecucao/03.8.02_PROJ-01_TabelaMestraLinks.md` (revisar checklist concluído ou mover quando encerrado)

### Produto, Tecnologia e Prompts Operacionais
- `03_Operacional/03.1_ProdutoTecnologia/03.1.06_MapaDoSite.md`
- `03_Operacional/03.1_ProdutoTecnologia/03.1.09_ArquiteturaBancoECompliance.md`
- `03_Operacional/03.2_ProdutoConteudo/03.2.06_PlanejamentoDeConteudo/03.2.06.04_PromptAgente.md`
- `03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies/03.2.08.01_PlaybookDossies.md`

### Textos-Base Científicos e Dossiês B2H
- `03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/00_ReferenciasCientificas.md`
- Os 15 arquivos de `03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/03.2.03.0{1..5}_*/03.2.03.*.md`
- Os 14 dossiês de `03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies/0{1..5}_*/*.md`

### Roteiros de Vídeo
- `03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.01_VideoIntroducao/03.2.04.01.01_ProfissionaisSaude.md`
- `03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.01_VideoIntroducao/03.2.04.01.02_PublicoGeral.md`
- Os 28 arquivos de `03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.02_ProfissionaisSaude/` e `03.2.04.03_PublicoGeral/`

### Livros e eBooks
- `03_Operacional/03.2_ProdutoConteudo/03.2.07_LivrosEEbooks/03.2.07.00_mapa.md`
- Os 15 arquivos de `03_Operacional/03.2_ProdutoConteudo/03.2.07_LivrosEEbooks/03.2.07.01_EbooksEmocaoUnica/`
- `03_Operacional/03.2_ProdutoConteudo/03.2.07_LivrosEEbooks/03.2.07.02_LivroTese/Outline_LivroTese.md`
- `03_Operacional/03.2_ProdutoConteudo/03.2.07_LivrosEEbooks/03.2.07.03_LivroCases/Outline_LivroCases.md`

### Marketing (Sintomas, Relatos e JTBD)
- `03_Operacional/03.4_Marketing/03.4.00_mapa.md`
- `03_Operacional/03.4_Marketing/03.4.02_CampanhasECopys.md` (link duplicado `[[01.12_Regulatorio]]` na L22)
- `03_Operacional/03.4_Marketing/03.4.01_Sintomas/` (padronização menor de pontuação/tags em 4 arquivos)
- `03_Operacional/03.4_Marketing/03.4.02_Relatos/03.4.02.01_PlanoRelatosPessoais.md` e `03.4.02.01_Ameaca/03.4.02.01.01_Medo.md`
- `03_Operacional/03.4_Marketing/03.4.03_JBTD/03.4.03.00_mapa.md` e `03.4.03.01_JBTD_Medicos.md` (e wikilinks dependentes em `00.02`, `01.05`, `03.00`, `03.4.00`, `03.4.02_CampanhasECopys` se **D11 = A**)

### Brand e Motor Editorial (`02_Tatico/02.09_Brand/`)
- `02_Tatico/02.09_Brand/brand-book.md`
- `02_Tatico/02.09_Brand/ativos/design-tokens.css`
- `02_Tatico/02.09_Brand/ativos/editorial/build.mjs`
- `02_Tatico/02.09_Brand/ativos/editorial/qa.mjs`
- `02_Tatico/02.09_Brand/ativos/editorial/styles/pdf.css`
- `02_Tatico/02.09_Brand/ativos/editorial/styles/deck.css`
- `02_Tatico/02.09_Brand/ativos/editorial/lib/deck-pptx.mjs`
- `02_Tatico/02.09_Brand/ativos/editorial/templates/exemplo.md`
- `02_Tatico/02.09_Brand/ativos/editorial/package.json`
- `02_Tatico/02.09_Brand/ativos/editorial/tools/referencia-pptx.py`

### Suíte de Auditoria (`auditoria/`)
- `auditoria/audit.py`
- `auditoria/notas.py`
- `auditoria/regras.json`
- `auditoria/README.md`
- `auditoria/checagens/caminhos.py`
- `auditoria/checagens/acionabilidade.py`
- `auditoria/checagens/referencias.py`
- `auditoria/auditar_conteudo.py`
- `auditoria/auditar_traducao.py`

---

## 4. Tarefas executáveis (em 7 ondas)

### Onda 1 — Suíte de Auditoria Determinística (base de QA confiável, zero tokens)

- [x] 1.1 Em `auditoria/audit.py` e `auditoria/notas.py`: conforme **D10**, excluir `99_Arquivo` da varredura padrão de notas ativas (alinhando a `AGENTS.md` e `auditoria/README.md`).
- [x] 1.2 Em `auditoria/checagens/caminhos.py`: corrigir o bug de barra inicial nas linhas 39 e 43 (`"99_Arquivo/" in rel` / `rel.startswith("99_Arquivo/")` e `"01_Estrategia/" in rel` / `rel.startswith("01_Estrategia/")`) para que `PACK_ISOLAMENTO` e `PACK_ESTRATEGIA` funcionem de fato.
- [x] 1.3 Em `auditoria/checagens/acionabilidade.py`: corrigir links relativos na L111 (`../../{rel}` em vez de `../{rel}`) e contar linhas acionáveis apenas sobre o corpo (excluindo frontmatter YAML).
- [x] 1.4 Em `auditoria/checagens/referencias.py`: alinhar regex de citações para padrão Vancouver `(N)` (com filtro de anos `>= 1900`), corrigir o delimitador da seção 15 (`_secoes` L88), adicionar checagem `.exists()` em `catalogo_pt`/`catalogo_en` e ajustar a busca de prosa em português na L228.
- [x] 1.5 Em `auditoria/auditar_conteudo.py`: substituir caminho inexistente `01_Estrategia/01.4_Solucao/01.4.06_ArquiteturaDeProdutos.md` por `01_Estrategia/01.06_Portfolio.md`, atualizar `IGNORAR_ARQUIVOS` para os nomes ativos (`01.12_Regulatorio.md`, `00.05_Decisoes.md`, `01.02_Core.md`) e aplicar o filtro anti-anos/enumerações nas citações `(N)` da L167.
- [x] 1.6 Em `auditoria/auditar_traducao.py`: retornar exit code `1` quando `total_erros > 0` e remover variável não usada `diff_preview` (L415).
- [x] 1.7 Em `auditoria/regras.json` e `auditoria/README.md`: adicionar `"diária"` em `marcadores_de_prazo`, revisar grafia de `tipos_sem_metadados_obrigatoria` e documentar no `README.md` os 3 scripts e as 5 checagens.

### Onda 2 — Alinhamento Técnico de Produto, Prompts e Links Duplicados (`03.1`, `03.2.06`, `03.3`, `03.4`, `03.7`)

- [x] 2.1 Em `03_Operacional/03.1_ProdutoTecnologia/03.1.06_MapaDoSite.md` e `03.1.09_ArquiteturaBancoECompliance.md`: aplicar **D8** (3 zonas ativas, 2 comunidades `B2C`/`B2H`, independência do 1-a-1 externo, remoção de `[[02.02_Governanca]]` duplicado em `03.1.09` L8–9 e L25).
- [x] 2.2 Em `03_Operacional/03.2_ProdutoConteudo/03.2.06_PlanejamentoDeConteudo/03.2.06.04_PromptAgente.md`: atualizar todos os caminhos legados em texto corrido (`00.04_Convencoes.md` → `00.03_Convencoes.md`, `01.6.06_Regulatorio.md` → `01.12_Regulatorio.md`, `01.4.06_ArquiteturaDeProdutos.md` → `01.06_Portfolio.md`, `01.4.01_Core.md` → `01.02_Core.md`, `00.05_Constituicao.md` → `01.12_Regulatorio.md` / `01.01_Identidade.md`).
- [x] 2.3 Em `03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies/03.2.08.01_PlaybookDossies.md`: aplicar **D1** (14 vs. 15 dossiês) e substituir todos os caminhos legados `01_Estrategia/01.6_GovernancaEDirecao/01.6.06_Regulatorio.md` por `01_Estrategia/01.12_Regulatorio.md`.
- [x] 2.4 Remover wikilinks duplicados na mesma linha em: `03.3.01_TermosEPrivacidade.md` (L29), `03.3.02_AnexoConformidadeNR1.md` (L29), `03.3.03_ChecklistsCompliance.md` (L29), `03.4.02_CampanhasECopys.md` (L22) e `03.7.02_ProtocoloDeCrise.md` (L29); limpar heading legado `(veio do 02.1.04 comunidadade)` em `03.7.03_GuiaDeModeracao.md` (L30).

### Onda 3 — Brand Book, Design Tokens e Motor Editorial (`02_Tatico/02.09_Brand/`)

- [x] 3.1 Corrigir bugs técnicos de layout e caminhos:
  - `styles/pdf.css` L166–186: alinhar seletores `.capa.capa-cheia` / `.capa.capa-split` com as classes geradas por `build.mjs` L450.
  - `styles/pdf.css` L346–352: alinhar seletor `.toc-sub-item` com o HTML gerado por `build.mjs` L365.
  - `styles/pdf.css` L681: trocar `var(--serif)` por `var(--font-geom)` (`Montserrat`, `tabular-nums`) em `.numero-valor` e substituir hexes fora de token (`#F7EDEA`, `#B4453A`, `#8A6A1F`, `#ddd`).
  - `build.mjs` L426–429: aplicar margens A4 (`18mm 16mm`) quando `formato: A4` e definir fallback padrão de `rodape` (removendo variável não usada `dominio` na L376).
  - `templates/exemplo.md` L40–66: corrigir caminhos relativos de imagens (`../assets/capa-abstrata.svg`, `../assets/figura-ondas.svg`).
  - `package.json` e `tools/referencia-pptx.py`: expor scripts `deck`, `pptx`, `catalogo`, `qa` e corrigir typo `reference.docx` → `reference.pptx` na docstring L2.
- [x] 3.2 Conforme **D9**: sincronizar `ativos/design-tokens.css` e `brand-book.md` com `02.03_DesignSystem.md` (nova escala de alertas `--color-alert-*`, remoção dos tokens legados, assinatura oficial, documentação das 12 logos em `ativos/logos/`, importação dos tokens e fontes itálicas em `styles/deck.css`).
- [x] 3.3 Conforme **D9**: atualizar `qa.mjs` (permitir `#FFFFFF` em modo impressão e restringir bloqueio de `"dossiê"` apenas a decks/slides) e substituir `marab` / `Grupo Marab` por `homeostatica` em `styles/deck.css`, `build.mjs` e `lib/deck-pptx.mjs`.

### Onda 4 — Integridade Científica e Bibliográfica (`03.2.03_TextosDasEmocoes/` e `03.2.08_Dossies/`)

- [x] 4.1 Conforme **D3**: sincronizar `00_ReferenciasCientificas.md#1. Medo` com `03.2.03.01.01_Medo.md` (24 fontes, eliminando o deslocamento das citações `#3–#24` e atualizando o painel consolidado + contagem real de palavras PT-BR).
- [x] 4.2 Conforme **D4**: sanar os conflitos de autoria (`Culpa #26` vs. `Vergonha #19`; `Culpa #22` vs. `Vergonha #17`; `Vergonha #9` vs. `Humilhacao #15`; `Tristeza #18` vs. `Vergonha #11`; `Abandono #8` vs. `Traicao #8`), preencher ou padronizar as 34 notas `[... not reported in source]` e referências incompletas em `00_ReferenciasCientificas.md`, `03.2.03` e `03.2.08`, e adicionar nota explicativa das 4 omissões de numeração em `03.2.08_Dossies/02_Autoimagem/Culpa.md`.
- [x] 4.3 Em `03.2.03_TextosDasEmocoes/`:
  - Corrigir `03.2.03.03.01_Luto.md` L24 e L300 (`[[99.4.00_ReferenciasCientificas#9. Luto]]` → `[[00_ReferenciasCientificas#9. Luto]]`) e título da seção 10 (`Registro de Alterações` → `Histórico de Alterações`).
  - Atualizar `depende_de` nos 15 arquivos (`00.05_Constituicao` → `01.12_Regulatorio`, `01.4.01_Core` → `01.02_Core`) e sincronizar `revisado` nos 4 arquivos defasados (`Culpa`, `Luto`, `Raiva`, `Burnout`).
  - Conforme **D11**: traduzir resíduos em inglês (`Raiva.md` L58/162/170/191/228 e título da Seção 8; `Humilhacao.md` L291; `Tristeza.md` L282; `Culpa.md` L82), limpar crases quebradas (`` `(`12`)` `` em `Raiva.md` L163), corrigir espaços ` , ` / ` ; ` em `Tristeza.md`/`Solidao.md`/`Raiva.md` e padronizar vírgula decimal PT-BR.
- [x] 4.4 Em `03.2.08_Dossies/`: padronizar frontmatter (`grupo` sem prefixo numérico em `Rejeicao` e `EstresseClinico`; `revisado: DD/MM/YYYY`), padronizar `> [!IMPORTANT]` no aviso de rodapé (`Injustica`, `Solidao`, `Traicao`), remover backticks em citações (`Raiva`, `EstresseClinico`), remover `LGBTQ+` órfão no glossário de `Solidao.md` L438, padronizar 4 passos no fechamento de `Medo.md`, remover negrito em `**Medo**` no Manifesto de `Medo.md` L33 e padronizar acentuação nos diagramas Mermaid (`Vergonha`, `Raiva`, `EstresseClinico`) e âncoras do Índice (`Rejeicao`).

### Onda 5 — Roteiros de Vídeo (`03.2.04_RoteirosDeVideo/`)

- [x] 5.1 Conforme **D6**: substituir `[SEU NOME]` nos 30 roteiros (e Slide 01 de `Ansiedade_ProfissionaisSaude.md`).
- [x] 5.2 Remover vazamento de jargão interno na fala do teleprompter: `"Lente Única"` em `Luto_ProfissionaisSaude.md` (L110) e `Ansiedade_PublicoGeral.md` (L49), e códigos numéricos internos `(0.1 e 0.2)` nos títulos de Ato de `Tristeza_PublicoGeral.md`.
- [x] 5.3 Conforme **D7**: remover citações `[N]` e crases de código da `Parte 1` (Teleprompter) nos 11 roteiros afetados (`Solidao`, `Injustica`, `Culpa`, `Abandono`, `Luto`, `Humilhacao`, `Vergonha`, `Tristeza` em B2H; `Humilhacao`, `Ansiedade`, `Medo`, `Tristeza` em B2C; mais `Raiva_B2H` L98).
- [x] 5.4 Corrigir ordenação estrutural:
  - `Solidao_ProfissionaisSaude.md`: reordenar `[RELATO PESSOAL - MOMENTO 3]` (L123) e `[RELATO PESSOAL - MOMENTO 2]` (L142).
  - `Humilhacao_ProfissionaisSaude.md` (L198/L210) e `Traicao_ProfissionaisSaude.md` (L195): posicionar `[SLIDE 21]`/`[SLIDE 22]` e `[SLIDE 20]` *antes* dos respectivos blocos falados.
- [x] 5.5 Padronizar frontmatter e micro-revisões textuais: unificar `tipo: roteiro-videoaula` nos 30 arquivos, preencher `resumo:` nos 7 arquivos ausentes, corrigir acentos YAML em `Culpa_B2H` e `Tristeza_B2H`, corrigir concordância isolada em `03.2.04.01.01_ProfissionaisSaude.md` (L178 `"vista"` → `"visto"`), unificar `"falência alostática"` → `"falha alostática"` em `Culpa_B2H` (L53/L233), fechar pontos finais em `Traicao_B2H/B2C` e `Humilhacao_B2C`, e capitalizar nome da emoção no encerramento de `Culpa_B2H` (L199) e `Humilhacao_B2C` (L215).

### Onda 6 — Livros, eBooks e Marketing (`03.2.07_LivrosEEbooks/` e `03.4_Marketing/`)

- [x] 6.1 Corrigir defeitos críticos nos 15 eBooks (`03.2.07.01_EbooksEmocaoUnica/`):
  - `Rejeicao_Ebook_PublicoGeral.md` L146: corrigir inversão de sentido (*"Ela **não** entrega ao corpo uma nova forma..."*) + L138 (`"registra"` → `"registre"`).
  - `Medo_Ebook_PublicoGeral.md`: atualizar CTA final para incluir os 4 degraus completos (25 perguntas, videoaula com prática de 10 min, Farmácia Emocional e Algoritmo Emocional).
  - `Injustica`, `Vergonha`, `Raiva` e `Traicao`: incluir `CVV 188` e `SAMU 192` no Aviso Educativo inicial.
  - Corrigir typos pontuais (`Luto` L36 `"entre"` → `"entra"` e frontmatter `Produto e Conteúdo`; `Tristeza` L84 `"Aquietude"` → `"A quietude"`; `Culpa` L20 repetição `"caminho com caminhos"`).
- [x] 6.2 Conforme **D5**: se aprovado, migrar os outros 14 eBooks para o padrão editorial completo de `Abandono_Ebook_PublicoGeral.md` (`colecao`, `rodape`, blocos `::: abertura` e diagrama `::: mermaid`).
- [x] 6.3 Conforme **D2**: alinhar redação de contagem de emoções em `03.2.07.00_mapa.md`, `Outline_LivroTese.md` e `Outline_LivroCases.md`.
- [x] 6.4 Em `03.4_Marketing/` (conforme **D11**):
  - Ajustar `bloco: Marketing` em `03.4.02.01_PlanoRelatosPessoais.md`, corrigir typo `"decisao"` em `03.4.02.01.01_Medo.md` L20, corrigir tag `estresseclinico` → `estresse-clinico` em `03.4.02.05.02_EstresseClinico.md`, padronizar pontuação `- **Título.**` em `Ansiedade`/`Luto`/`Tristeza` de `03.4.01_Sintomas` e ajustar numeração da nota na L123 / itálico do gancho #2 na L146 de `03.4.03.01_JBTD_Medicos.md`.
  - Se **D11 = A**: renomear `03.4.03_JBTD/` → `03.4.03_JTBD/` e `03.4.03.01_JBTD_Medicos.md` → `03.4.03.01_JTBD_Medicos.md`, propagando todos os wikilinks (`00.02`, `01.05`, `03.00`, `03.4.00`, `03.4.02_CampanhasECopys`, `03.4.03.00_mapa`).

### Onda 7 — Verificação Determinística Final, Atualização de Estado e Arquivamento

- [x] 7.1 Executar `python3 auditoria/audit.py --stdout` e confirmar **0 achados ALTO** de integridade, caminhos e referências.
- [x] 7.2 Executar `python3 auditoria/auditar_conteudo.py` sobre `03.2.04`, `03.2.06`, `03.2.07` e `03.2.08` e confirmar **0 apontamentos**.
- [x] 7.3 Testar compilação no motor editorial (`cd 02_Tatico/02.09_Brand/ativos/editorial && node build.mjs catalogo && node qa.mjs out/catalogo.html`) confirmando **0 falhas**.
- [x] 7.4 Atualizar `PROJECT_STATE.md` com o resultado da entrega e próximo passo exato (Onda 1 do `02.6.04_BacklogLancamento.md`).
- [x] 7.5 Conforme **D12**: arquivar `_planos/PLAN-20261219-1836_AlinhamentoRegrasELinksVault.md` (e este plano após 100% de conclusão) em `99_Arquivo/99.6_PlanosExecutados/` e registrar no índice correspondente.

---

## 5. Sugestão de como seguir

Recomendo executar em **3 passos curtos**:

1. **Agora (aprovação):** Responda às 12 decisões (`D1` a `D12`) — se concordar com todas as recomendações, basta responder **"Aprovo todas as opções A (e informe se D6 será `Bruno Blanco` ou `Bruno`)"**.
2. **Bloco 1 de execução (Ondas 1, 2 e 3 — ~alta alavancagem):** Consertar primeiro `auditoria/`, alinhar `03.1`/`03.2.06`/`03.2.08.01` e sincronizar `02.09_Brand/` para ter o QA determinístico e o motor editorial 100% confiáveis.
3. **Bloco 2 de execução (Ondas 4, 5, 6 e 7 — polimento do acervo):** Sanar referências científicas (`Medo` + conflitos de autoria), limpar os roteiros de vídeo, corrigir os eBooks e fechar a higiene de Marketing com validação automática zero-tokens no final.

---

## 6. Critério de conclusão

O saneamento estará 100% concluído quando:
1. Todas as 12 decisões (`D1`–`D12`) tiverem sido aprovadas explicitamente pelo fundador e aplicadas sem desvios.
2. `python3 auditoria/audit.py --stdout` rodar com **0 achados `ALTO`** (com `99_Arquivo/` respeitado conforme **D10** e `caminhos.py` funcional).
3. `python3 auditoria/auditar_conteudo.py` rodar com **0 apontamentos** em roteiros, dossiês e eBooks.
4. `node build.mjs` + `node qa.mjs` passarem sem erros de seletor CSS, tokens ou caminhos em `02.09_Brand/ativos/editorial/`.
5. `PROJECT_STATE.md` estiver atualizado e pronto para iniciar a Onda 1 do `02.6.04_BacklogLancamento.md`.

## 7. Decisões aprovadas pelo fundador e fechamento (19/12/2026)

- **Decisões aplicadas:** `D1=A` (14 dossiês B2H), `D2=A` (14 emoções canônicas + desdobramento Estresse Clínico), `D3=A` (Medo 24 refs no catálogo), `D4=NotebookLM` (todas as correções bibliográficas verificadas via motor NotebookLM), `D5=B` (correções de conteúdo/compliance/typos nos 15 eBooks sem migrar layout ainda), `D6=C` (mantidos `[SEU NOME]` e placeholders de prática), `D7=A` (removidos `[N]` e crases da Parte 1 dos roteiros), `D8=A` (3 zonas ativas, 2 comunidades, 1-a-1 externo sem CRM), `D9=A` (`02.09_Brand/` sincronizado a `02.03_DesignSystem.md`), `D10=A` (auditoria corrigida ignorando `99_Arquivo/`), `D11=A` (higiene `03.2.03` + `03.4` e renomeação `JBTD` → `JTBD`), `D12=A` (arquivamento autorizado em `99.6_PlanosExecutados/`).
- **Validação final:** `auditar_conteudo.py` (`73 arquivos, 0 apontamentos`), `build.mjs catalogo + qa.mjs` (`11/11 OK — QA aprovado`), `audit.py` (`0` links quebrados reais no cofre ativo).
