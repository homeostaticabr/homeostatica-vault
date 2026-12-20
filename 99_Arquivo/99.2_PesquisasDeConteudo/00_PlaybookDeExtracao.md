---
tipo: norma
bloco: Arquivo
responsavel: "Founder (Bruno) e [NOME_DO_AGENTE]"
resumo: "Playbook V2 autossuficiente para saneamento full-text, extração isolada por fonte (1 UUID = 1 ficha) em inglês e consolidação das 15 pastas científicas."
revisado: 05/12/2026 14:35
depende_de:
  - 00.04_Convencoes
  - 00.05_Constituicao
  - 01.4.01_Core
tags:
  - arquivo
  - playbook
  - notebooklm
  - extracao
  - v2
  - english
---

# Playbook V2 de Extração Científica — Execução em Novos Chats (Inglês)

Este documento substitui o fluxo V1 em blocos multi-fonte e permite que **qualquer agente em um chat limpo** execute a extração e consolidação de uma emoção com **fontes 100% full-text**, **extração isolada por artigo (`1 UUID = 1 ficha`)** (eliminando contaminação cruzada no RAG), **profundidade integral sem cortes artificiais** e **redação final em inglês** (autorizada pelo Founder conforme [[00.04_Convencoes]]). Mapa: [[99_Arquivo/99.2_PesquisasDeConteudo/99.2.00_mapa]].

---

## 1. Prompt Pronto para Colar no Novo Chat

Substitua `<SLUG>` pelo identificador exato da emoção em [[00_ControleDeProgresso]] (ex.: `Ansiedade`, `Rejeicao`, `Abandono`, `Culpa`, `Vergonha`, `Humilhacao`, `Injustica`, `Luto`, `Tristeza`, `Solidao`, `Raiva`, `Traicao`, `Burnout`, `EstresseClinico`):

```text
Leia apenas os seguintes arquivos antes de começar (não varra outras pastas do vault):
1. `00_Nucleo/00.04_Convencoes.md`
2. `00_Nucleo/00.05_Constituicao.md`
3. `01_Estrategia/01.4_Solucao/01.4.01_Core.md`
4. `99_Arquivo/99.2_PesquisasDeConteudo/00_PlaybookDeExtracao.md`
5. `99_Arquivo/99.2_PesquisasDeConteudo/prompts/02_TemplateRelatorioBase.md`

Execute integralmente o fluxo V2 do Playbook para a emoção `<SLUG>`, usando o modelo aprovado do piloto V2 `03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/01_Ameaca/Rejeicao.md` como referência de estilo, idioma (inglês) e profundidade.
```

---

## 2. Passo a Passo Determinístico para o Agente Executor

### Passo 1 — Conferir whitelist saneada e sincronizar o NotebookLM (100% *full-text*, sem duplicatas)
1. Ler `99_Arquivo/99.2_PesquisasDeConteudo/scripts/config_pastas.json` para confirmar `slug`, `notebook_id`, `emocao`, `grupo` e `destino`.
2. Conferir `99_Arquivo/99.2_PesquisasDeConteudo/extracoes/<SLUG>/fontes_manifesto.json` e garantir que a triagem V2 já foi concluída/aprovada pelo Founder (`include: true` apenas em fontes *full-text* íntegras, sem links só-resumo do PubMed, sem PDFs-imagem e sem duplicatas).
   - Se o manifesto ainda não estiver atualizado para V2 (`"versao_pipeline": "V2"` ausente):
     1. Rodar `python3 "99_Arquivo/99.2_PesquisasDeConteudo/scripts/listar_fontes.py" --slug <SLUG>` e `python3 "99_Arquivo/99.2_PesquisasDeConteudo/scripts/buscar_fulltext_e_recentes.py" <SLUG>`.
     2. Apresentar `triagem_v2.md` e `sugestoes_curadoria_v2.md` para aprovação do Founder.
     3. Após aprovação, sincronizar o próprio caderno no NotebookLM via `sincronizar_notebook_v2.py <SLUG> [--add-url <URL> ...] --limpar-excluidas --executar`, mantendo o caderno 100% limpo e fiel à base final (removendo excluídas/duplicatas e subindo os PMC aprovados).
   - **Nunca** consultar fontes com `"include": false`. Fontes aprovadas cujo corpo completo se revele inacessível após a extração (ex.: *paywall* com apenas resumo e referências ingeridos) devem ser removidas e renumeradas conforme a regra do **Passo 3**.

### Passo 2 — Extração Isolada por Fonte no NotebookLM (`1 UUID = 1 ficha`)
Executar no terminal dentro do workspace `/Users/brunoblanco/Obsidian Vault/Grupo Marab/02_Homeostatica`:

```bash
python3 "99_Arquivo/99.2_PesquisasDeConteudo/scripts/extrair_por_fonte.py" <SLUG>
```

- O script ordena as fontes aprovadas de forma determinística, atribui a numeração Vancouver canônica `(1)`..`(N)`, consulta **1 único UUID por chamada** (`--source-ids <1_UUID>` + `--new-conversation`) com o prompt V2 em inglês de `01_BlocosDeExtracao.md`, salva as fichas individuais em `extracoes/<SLUG>/fichas/` e gera `extracoes/<SLUG>/fichas_consolidadas.md`.
- Como cada artigo é lido sozinho no NotebookLM, elimina-se o viés de mistura entre introduções e resultados de artigos diferentes.

### Passo 3 — Leitura Econômica das Fichas Consolidadas e Gate de Integridade *Full-Text*
O agente deve ler **exclusivamente**:
- `99_Arquivo/99.2_PesquisasDeConteudo/extracoes/<SLUG>/fichas_consolidadas.md`
- *(Não ler PDFs inteiros nem chamar `nlm source content` para todas as fontes; consultar `nlm source content <UUID>` apenas em caso excepcional de dúvida pontual em um dado crítico.)*

**Regra obrigatória para fonte sem acesso ao texto completo (*paywall* / só-resumo):**
Mesmo quando `char_count >= 8000` (por exemplo, páginas de periódicos com *login wall* que ingerem apenas título, resumo e uma lista extensa de referências), se alguma ficha em `fichas_consolidadas.md` apontar ausência do corpo integral do artigo:
1. Alterar `"include": false` em `extracoes/<SLUG>/fontes_manifesto.json` com `motivo` explícito (ex.: `"Corpo bloqueado por paywall; apenas resumo e referências ingeridos"`).
2. Remover a fonte do caderno no NotebookLM via `sincronizar_notebook_v2.py <SLUG> --limpar-excluidas --executar` (ou aguardar substituição por versão aberta/PMC ou PDF integral aprovado pelo Founder).
3. Remover a ficha antiga em `extracoes/<SLUG>/fichas/` e re-executar `python3 "99_Arquivo/99.2_PesquisasDeConteudo/scripts/extrair_por_fonte.py" <SLUG>` para **renumerar sequencialmente** a lista canônica Vancouver `(1)..(N)` sem buracos antes de iniciar o Passo 4 e o Passo 5. *(O script reutiliza automaticamente o cache local por UUID das fichas já extraídas, consumindo 0 cota do NotebookLM para fontes inalteradas.)*

### Passo 4 — Redação e Consolidação do Relatório Base em Inglês
Escrever o arquivo final no caminho `destino` indicado em `config_pastas.json`, seguindo integralmente `02_TemplateRelatorioBase.md` (V2 em inglês) e estas **6 regras obrigatórias**:

1. **Idioma e pureza editorial:** redigir integralmente em inglês científico claro e direto, conforme solicitação explícita do Founder (`00.04_Convencoes` Seção `8.6`), sem inserir tabelas de tradução ou referências a processos internos de idioma.
2. **Sem metalinguagem (*primary-source direct style*):** nas seções `0` a `7`, nunca abrir seções ou parágrafos com *"The literature in this folder describes..."* ou *"The selected articles show..."*. Afirmar diretamente o mecanismo/achado e ancorar com `(1)`, `(2)`.
3. **Separação epistêmica rigorosa:** distinguir claramente dados empíricos medidos pelos autores (com amostra, desenho, direção exata dos efeitos significativos vs. não significativos), sínteses de revisões narrativas e modelos animais/pré-clínicos.
4. **Profundidade integral (4.000+ palavras quando o acervo comportar):** explicar homeostase, alostase, carga alostática, sistema nervoso autônomo e eixos HPA/SAM com clareza didática e precisão bioquímica/neurobiológica.
5. **Conformidade com `00.05_Constituicao`:** escopo estritamente educativo e de bem-estar; zero promessa de cura, tratamento, prevenção ou diagnóstico clínico individual; compostos experimentais (ex.: acetaminofeno, propranolol) citados apenas como ferramentas de pesquisa descritas nos artigos, nunca como recomendação.
6. **Seções 8 e 9 completas:** listar todas as referências `(1)`..`(N)` em estilo Vancouver com **Autor(es) + Título completo do artigo + Periódico/Ano/Vol/Páginas + DOI** na Seção `8`; isolar lacunas explícitas com `[RESERVED SPACE / GAP IN SCIENTIFIC BASE]` e listar limitações metodológicas dos autores na Seção `9`.

### Passo 5 — Atualização dos Registros Centrais
Ao finalizar o relatório da emoção `<SLUG>`, atualizar exatamente estes 3 arquivos:
1. `03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/00_ReferenciasCientificas.md`: atualizar a linha da emoção na tabela consolidada do topo (`## 0.`) com as contagens por classificação de estudo, preencher a seção da emoção com as referências completas em estilo Vancouver `(1)`..`(N)` idênticas à Seção `8` e registrar no histórico.
2. `03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/03.2.03.00_mapa.md`: alterar o status da emoção de `A preencher` para `Consolidado` e registrar no histórico.
3. `99_Arquivo/99.2_PesquisasDeConteudo/00_ControleDeProgresso.md`: atualizar a linha da emoção com Triagem V2, Extração `Concluída (V2 1-por-1)`, Relatório Base `Consolidado (EN)` e Revisão Founder `Aguardando validação`.

---

## 3. Regra Especial para o Grupo Estresse (`Burnout` e `EstresseClinico`)

- **`Burnout`:** focar no burnout ocupacional geral (`Burnout - [Estresse Ocupacional]`).
- **`EstresseClinico`:** focar no desdobramento B2H para profissionais de saúde (`Trauma Vicário, Fadiga da Compaixão, Estresse Traumático Secundário e Burnout`), distinguindo explicitamente nos pilares os achados específicos de **Burnout**, **Secondary Traumatic Stress**, **Vicarious Trauma** e **Compassion Fatigue**, mantendo a contagem oficial do produto em 14 emoções conforme [[00.09_GlossarioETaxonomia]].

---

## 4. Histórico de alterações

- **Data:** 05/12/2026 14:35
- **Alteração realizada:** Atualização de `extrair_por_fonte.py` para reutilizar cache local por UUID (`ficha_*_<UUID8>.md`) durante renumerações Vancouver, eliminando reconsultas e consumo de cota no NotebookLM para fontes já extraídas.

- **Data:** 05/12/2026 04:06
- **Alteração realizada:** Inclusão no **Passo 1** e **Passo 3** da regra obrigatória de remoção, limpeza no NotebookLM e renumeração Vancouver `(1)..(N)` quando uma fonte aprovada revelar corpo bloqueado por *paywall* ou acesso restrito a resumo/referências.
- **Data:** 05/12/2026 01:20
- **Alteração realizada:** Migração para o **Playbook V2** (idioma inglês, fontes *full-text* saneadas via `listar_fontes.py` V2 / `buscar_fulltext_e_recentes.py`, extração isolada `1 UUID = 1 ficha` via `extrair_por_fonte.py` sem corte artificial de palavras).
- **Data:** 03/12/2026 14:25
- **Alteração realizada:** Congelamento do Playbook V1 pós-validação do Piloto de Medo.
