---
tipo: norma
bloco: Arquivo
responsavel: "Founder (Bruno) e [NOME_DO_AGENTE]"
resumo: "Playbook V2 de auditoria pós-extração: Fase 0 determinística (custo zero de tokens) + auditoria cirúrgica por fonte única no NotebookLM com veredito padronizado e regra de ampliação."
revisado: 07/12/2026 13:49
depende_de:
  - 00_PlaybookDeExtracao
  - 00.05_Constituicao
tags:
  - arquivo
  - playbook
  - auditoria
  - notebooklm
  - economia-de-tokens
  - v2
---

# Playbook V2 de Auditoria Pós-Extração — Integridade e Fontes-Chave

Este protocolo garante que a base científica das 15 pastas (pipeline V2, `1 UUID = 1 ficha`) esteja **100% íntegra, livre de fontes só-resumo e auditada contra distorções de redação ou atribuição**, mantendo custo mínimo de tokens e sem inflar contexto.

> [!IMPORTANT] Limite de Escopo desta Fase
> - **Referência primária:** relatório original em inglês em `99_Arquivo/99.4_TextosEmocoesIngles/`.
> - **NÃO mexer agora** nos roteiros de vídeo (`03.2.04_RoteirosDeVideo`) nem fazer reescrita completa de relatórios. **Ajustes cirúrgicos pontuais** aprovados pelo Founder podem ser aplicados diretamente tanto no relatório EN (`99.4`) quanto no PT-BR (`03.2.03`) na mesma etapa.

---

## 0. Fase 0 — Auditoria Determinística e Saneamento (0 tokens de IA / 0 cota NotebookLM)

Antes de rodar qualquer consulta no NotebookLM, execute obrigatoriamente os scripts em `99_Arquivo/99.2_PesquisasDeConteudo/scripts/`:

1. **Diagnóstico completo de integridade (15 emoções):**
   ```bash
   python3 "99_Arquivo/99.2_PesquisasDeConteudo/scripts/auditar_integridade_v2.py"
   ```
   - Usa `extracoes/<SLUG>/fontes_manifesto.json` (`include: true`) como **fonte oficial da verdade**.
   - Cruza manifesto × *Canonical Vancouver Index* de `fichas_consolidadas.md` × Seção `8` dos relatórios EN (`99.4`) e PT (`03.2.03`) × catálogos `99.4.00_ReferenciasCientificas.md` e `00_ReferenciasCientificas.md`.
   - Detecta citações órfãs, referências nunca citadas, divergências entre citações EN vs. PT, fontes inválidas (*abstract-only / landing page / paywall*) e erros na tabela `## 0.` dos catálogos.
2. **Saneamento e renumeração de fontes inválidas (se detectadas):**
   - Simular exclusão e renumeração: `python3 "99_Arquivo/99.2_PesquisasDeConteudo/scripts/auditar_integridade_v2.py" --slug <SLUG> --excluir-invalidas`
   - Após validação do Founder, aplicar com `--executar` e sincronizar o caderno no NotebookLM via `sincronizar_notebook_v2.py <SLUG> --limpar-excluidas --executar`.
3. **Correção da tabela `## 0.` dos catálogos de referências:**
   - Conferir o recalculo no diagnóstico e aplicar após aprovação com `--corrigir-tabela --executar`.
4. **Limpeza de arquivos órfãos legados V1 em `fichas/`:**
   - Simular listagem (`--dry-run`, padrão):
     ```bash
     python3 "99_Arquivo/99.2_PesquisasDeConteudo/scripts/limpar_legado_fichas.py"
     ```
   - Após validação do Founder, deletar definitivamente o legado com `--executar`.

---

## 1. Prompt Pronto para Colar em Chat Limpo (1 Chat por Emoção)

Substitua `<SLUG>` pelo slug exato em `scripts/config_pastas.json` (piloto obrigatório: `Rejeicao`; depois `Medo`, `Ansiedade`, `Abandono`, `Culpa`, `Vergonha`, `Humilhacao`, `Injustica`, `Luto`, `Tristeza`, `Solidao`, `Raiva`, `Traicao`, `Burnout`, `EstresseClinico`):

```text
Execute o protocolo de auditoria pós-extração V2 em `99_Arquivo/99.2_PesquisasDeConteudo/01_PlaybookDeAuditoriaPosExtracao.md` para a emoção `<SLUG>`.
Regras rígidas de economia e rigor:
1. NÃO use subagentes (nem em paralelo).
2. Leia APENAS o relatório EN em `99_Arquivo/99.4_TextosEmocoesIngles/...` (conforme `destino_en` em `scripts/config_pastas.json`), apenas a tabela `Canonical Vancouver Index (1..N)` no topo de `extracoes/<SLUG>/fichas_consolidadas.md` (pare antes da primeira ficha) e o arquivo `extracoes/<SLUG>/auditoria_fontes_chave.md` gerado pelo script.
3. NUNCA abra arquivos individuais de `extracoes/<SLUG>/fichas/`, nunca leia o corpo de `fichas_consolidadas.md` e nunca use `nlm source content`.
4. Formule perguntas de alto risco qualitativo (lastro epistêmico / achado próprio vs. citação secundária, causalidade simples / associação vs. prova causal, translação animal->humano) ancoradas em afirmações concretas do relatório; perguntas genéricas são proibidas. Não foque em auditoria estatística complexa (tamanhos de efeito, IC 95%, p-valores).
5. NÃO altere roteiros de vídeo nem reescreva relatórios completos nesta etapa; registre o resultado no relatório de auditoria, sinalize divergências para validação do Founder e aplique ajustes cirúrgicos no EN e no PT-BR apenas após aprovação.
```

---

## 2. Passo a Passo Determinístico para o Agente (Auditoria por IA)

### Etapa 1 — Seleção de Afirmações de Alto Risco (0 leitura de PDF ou fichas)
1. Conferir `destino_en` em `99_Arquivo/99.2_PesquisasDeConteudo/scripts/config_pastas.json` e ler o relatório alvo em inglês (`99_Arquivo/99.4_TextosEmocoesIngles/...`).
2. Ler **exclusivamente** a tabela `## Canonical Vancouver Index (1..N)` no topo de `99_Arquivo/99.2_PesquisasDeConteudo/extracoes/<SLUG>/fichas_consolidadas.md` (somente as primeiras ~40 linhas, até o primeiro `---`) para mapear cada referência `(N)` ao seu `UUID` aprovado (`include: true`).
3. Selecionar **de 3 a 4 referências prioritárias** com afirmações de **maior risco qualitativo e de lastro** no texto (foco: garantir que os 21 itens tenham respaldo real nos artigos citados, sem alucinações, fontes inventadas ou extrapolações causais/de espécie; **não** priorizar auditoria estatística complexa como `d`, `r`, `SMD`, `IC 95%` ou `p-valores`). **Perguntas genéricas são estritamente proibidas** (ex.: *"O que o artigo diz sobre X?"*). Toda pergunta deve testar uma afirmação concreta do relatório dentro de pelo menos uma destas 3 categorias obrigatórias:
   - **`lastro_epistemico`:** verificar se a informação/mecanismo/desfecho atribuído à fonte realmente consta no artigo (eliminando alucinações) e distinguir se foi **medido/observado empiricamente** no estudo ou se é **citação secundária** da introdução/revisão/discussão;
   - **`causalidade_simples`:** alegações de causa ou direcionalidade (ex.: *"causa"*, *"leva a"*, *"provoca"*) — verificar se o estudo testou intervenção/longitudinalidade ou se é apenas **associação transversal/observacional** descrita com verbo causal;
   - **`translacao_preclinica`:** estudos pré-clínicos/em modelo animal usados no texto para embasar conclusões fisiológicas ou clínicas em humanos sem ressalva explícita de espécie.
4. Gravar `99_Arquivo/99.2_PesquisasDeConteudo/extracoes/<SLUG>/auditoria_perguntas.json` no formato:

```json
[
  {
    "ref": "18",
    "autor": "Chiang et al. (2019)",
    "uuid": "68d3afa0-5b43-4e13-baa3-3459dac9b404",
    "categoria_risco": "lastro_epistemico",
    "afirmacao_relatorio": "O relatório afirma na Seção 5.1 que reavaliação cognitiva atenuou a resposta de cortisol salivar no TSST (18).",
    "pergunta": "O relatório afirma que a reavaliação cognitiva atenuou a resposta de cortisol salivar no TSST. Essa informação consta no artigo como achado empírico próprio (qual a direção observada), é citação secundária de outro estudo ou não consta na fonte?"
  }
]
```

### Etapa 2 — Auditoria Cirúrgica no Motor do NotebookLM
Executar no terminal:

```bash
python3 "99_Arquivo/99.2_PesquisasDeConteudo/scripts/auditar_fontes_chave.py" <SLUG>
```

- O script consulta **1 UUID por vez** (`--source-ids <1_UUID>` e `--new-conversation`), validando contra `fontes_manifesto.json` (`include: true`).
- O NotebookLM processa o PDF isoladamente e devolve resposta estruturada separando **(A) dados empíricos medidos**, **(B) citações secundárias** e o **Veredito padronizado**, salvando em `extracoes/<SLUG>/auditoria_fontes_chave.md`.

### Etapa 3 — Veredito Padronizado, Regra de Ampliação e Registro
1. Ler **exclusivamente** `99_Arquivo/99.2_PesquisasDeConteudo/extracoes/<SLUG>/auditoria_fontes_chave.md`.
2. Classificar cada afirmação auditada com um dos **4 vereditos rígidos**:
   - **`Confirmado`**: a afirmação, direção de efeito, números e atribuição de autoria/espécie batem integralmente com o artigo.
   - **`Parcial`**: o achado existe na fonte, mas há imprecisão relevante (ex.: efeito superestimado, associação escrita como causa, ressalva de espécie/amostra omitida ou valor divergente).
   - **`Citação secundária`**: o dado atribuído como achado empírico do artigo veio, na verdade, de outro trabalho citado na introdução/revisão/discussão.
   - **`Não consta`**: a afirmação, variável ou número não existe na fonte citada (erro de citação ou distorção grave).
3. **Regra obrigatória de ampliação (gatilho de escalada):**
   - Se surgir **1 alucinação ou erro grave de lastro** (`Não consta`, inversão causal ou uso de modelo animal como achado humano), **ampliar imediatamente a auditoria para TODAS as demais fontes daquela mesma categoria de risco na emoção** (nova rodada do `auditar_fontes_chave.py` com `--perguntas` apontando para um `auditoria_perguntas_ampliada.json`).
   - Casos de `Citação secundária` ou ajuste de verbo causal (`Parcial`) são corrigidos diretamente na frase afetada, sem necessidade de ampliar toda a emoção.
4. **Registro, estilo de redação e entrega ao Founder:**
   - **Não alterar** roteiros de vídeo nem reescrever relatórios completos nesta fase.
   - **Estilo de correção direta (obrigatório):** ao propor ou aplicar ajustes no texto, ir **direto ao ponto**, afirmando o fenômeno/informação encontrada e colocando a citação Vancouver ao final — **sem** meta-referências ao trabalho do cientista (evitar *"segundo literatura citada por..."*, *"os autores observaram que..."*), priorizando a informação relevante para a tese.
   - Se autorizado pelo Founder no chat, aplicar os ajustes cirúrgicos aprovados tanto no relatório EN (`99.4`) quanto no PT-BR (`03.2.03`) e registrar na Seção `10. Histórico de alterações` de ambos; caso contrário, listar as correções cirúrgicas propostas (trecho atual × ajuste necessário) para aprovação.
   - Atualizar o status da emoção na coluna `Auditoria Pós-Extração` de `99_Arquivo/99.2_PesquisasDeConteudo/00_ControleDeProgresso.md`.
   - Entregar resumo objetivo contendo: tabela de fontes auditadas, categoria de risco, veredito (`Confirmado` / `Parcial` / `Citação secundária` / `Não consta`), se o gatilho de ampliação foi acionado e correções necessárias.

---

## 3. Conferência Manual do Piloto (Calibração Humana)

No piloto (**Rejeição**), após a conclusão das Etapas 1–3, o Founder deve abrir manualmente **2 PDFs originais** e comparar diretamente com o veredito registrado em `auditoria_fontes_chave.md`. Só após essa calibração confirmar que o motor de auditoria é fiel ao texto original, expandir para as demais 14 emoções (1 chat limpo por emoção, seguindo a ordem de prioridade dos roteiros).

---

## 4. Histórico de alterações

- **Data:** 07/12/2026 13:49
- **Alteração realizada:** Liberação explícita da aplicação simultânea de **ajustes cirúrgicos aprovados pelo Founder tanto no relatório EN (`99.4`) quanto no PT-BR (`03.2.03`)**, mantendo o bloqueio apenas para reescrita completa de relatórios e alterações em roteiros de vídeo (`03.2.04`).
- **Data:** 07/12/2026 10:22
- **Alteração realizada:** Simplificação do protocolo V2 para foco argumentativo/qualitativo (alucinações e lastro real nos 21 itens): redução para `3–4 fontes` por emoção, substituição de auditoria estatística complexa (`numeros_efeitos`) pelas 3 categorias `lastro_epistemico`, `causalidade_simples` e `translacao_preclinica`, restrição do gatilho de ampliação para `Não consta` / inversão causal / confusão animal->humano, e inclusão da diretriz de redação direta (afirmar a informação relevante com citação ao final, sem meta-referências aos cientistas).
- **Data:** 07/12/2026 09:30
- **Alteração realizada:** Atualização para Playbook V2 de Auditoria Pós-Extração: inclusão da Fase 0 determinística (`auditar_integridade_v2.py` e `limpar_legado_fichas.py`), troca de `blocos_auditados_vancouver.md` pelo `Canonical Vancouver Index` de `fichas_consolidadas.md`, referência primária em `99.4_TextosEmocoesIngles`, proibição explícita de perguntas superficiais (4 categorias obrigatórias de alto risco), veredito padronizado em 4 níveis, gatilho de ampliação automática por erro grave e regras rígidas de economia de tokens (1 chat limpo por emoção, sem subagentes).
- **Data:** 04/12/2026 13:35
- **Alteração realizada:** Criação do Playbook de Auditoria Pós-Extração em 3 etapas com script `auditar_fontes_chave.py` para consulta isolada por UUID no NotebookLM.
