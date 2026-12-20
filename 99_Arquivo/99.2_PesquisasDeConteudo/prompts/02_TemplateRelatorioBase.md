---
tipo: referencia
bloco: Arquivo
resumo: "Template oficial V2 em inglês do Relatório Base Científico interno destinado aos arquivos de 03.2.03_TextosDasEmocoes."
revisado: 05/12/2026 02:48
tags:
  - arquivo
  - template
  - relatorio-base
  - emocoes
  - v2
---

# Official Template V2 — Scientific Base Report per Emotion (English)

Este template define a estrutura exata dos arquivos finais em inglês em [[03.2.03.00_mapa]] (produzidos em inglês mediante solicitação explícita do fundador conforme [[00.04_Convencoes]]). Mapa de staging: [[99_Arquivo/99.2_PesquisasDeConteudo/99.2.00_mapa]].

---

```markdown
---
tipo: conteudo
bloco: Produto e Conteúdo
grupo: <Functional Group in English>
emocao: <Emotion Name in English>
status: consolidado
fontes_cientificas: <N unique full-text articles>
revisado: DD/MM/YYYY HH:MM
depende_de:
  - 00.05_Constituicao
  - 01.4.01_Core
tags:
  - conteudo
  - emocao
  - <grupo-slug>
  - <emocao-slug>
  - base-cientifica
  - english
---

# <Emotion Name in English>

> [!NOTE] Internal Reference Document (Single Scientific Source)
> This Base Report consolidates exclusively the evidence extracted from the **<N> approved full-text scientific sources** in the `<NotebookLM Folder Name>` notebook. It is **not delivered directly to end users**: it serves as the single scientific reference for deriving educational video scripts (`03.2.04`), articles, and wellness materials (`03.4`), strictly respecting the educational and non-clinical wellness scope of [[00.05_Constituicao]]. In-text citations follow **Vancouver** style `(1)`, `(2)` and the complete catalog is centralized in [[00_ReferenciasCientificas#<Emotion Name>]].

## 0. Introduction

Executive synthesis of the emotion within the `<Functional Group>` group, its original adaptive evolutionary role, and its physiological translation across **homeostasis**, **allostasis**, **allostatic load / overload**, and **allostatic failure** (failure to switch off stress activation, impaired post-stress recovery, or failure to mount an adequate adaptive response), anchored directly in sources `(1)`, `(2)`.

> [!IMPORTANT] Direct Writing Rule (No Metalanguage)
> Throughout sections `0` to `7`, **never** open sections or paragraphs with phrases such as *"The literature in this folder describes..."*, *"The selected articles show..."*, or *"The sources document..."*. State the phenomenon or physiological mechanism directly and anchor claims with Vancouver citations `(N)`. Keep explicit references to folder gaps restricted to Section `9`.

---

## 1. Phenomenology and Operational Definition

### 1.1. Clear operational definition
...

### 1.2. Associated or derived emotions
...

### 1.3. Core subjective distress
...

### 1.4. Phases or temporal progression
...

---

## 2. Cognition and Associated Beliefs

### 2.1. Dominant internal narrative and associated beliefs
...

### 2.2. Top 10 most common phrases
*(If not covered by empirical sources, mark explicitly `[RESERVED SPACE / GAP IN SCIENTIFIC BASE]` and register in Section 9.1.)*

---

## 3. Behavior and Triggers

### 3.1. Compensatory behavioral patterns
...

### 3.2. Common social masks
*(Mark `[RESERVED SPACE / GAP IN SCIENTIFIC BASE]` if not covered.)*

### 3.3. Unconscious secondary gains
*(Mark `[RESERVED SPACE / GAP IN SCIENTIFIC BASE]` if not covered.)*

### 3.4. Main triggers
...

### 3.5. Possible systemic origins
...

---

## 4. Neurobiology and Biochemistry

### 4.1. Neurobiology of the emotion
...

### 4.2. Biochemistry, neurotransmitters, and neuromodulators
*(Include a `[!NOTE]` callout verifying equivalence between described biological mechanisms and non-pharmacological regulation strategies supported by the sources; frame any experimental drugs strictly as research tools, never clinical recommendations.)*

---

## 5. Physiology and Stress Axes

### 5.1. Systemic physiological responses
...

### 5.2. Activation of stress axes (HPA and SAM)
...

---

## 6. Impact on Well-Being and Signs of Overload

### 6.1. Associated functional complaints
*(Include educational somatic reading `[!NOTE]` callout: descriptive literature associations only, no individual diagnostic inference.)*

### 6.2. Typical relational consequences
...

### 6.3. Subtle or latent signs
...

### 6.4. Protective and regulation strategies
...

---

## 7. Integration and Scientific Evidence

### 7.1. Integrative psychophysiological model
*(Narrative synthesis + Mermaid `flowchart TD` diagram integrating triggers, neural salience/control, cognitive/behavioral feedback, stress axes, and allostatic overload.)*

### 7.2. Strength of scientific evidence
- **Associated physiological evidence:** ...
- **Relationships with allostatic load:** ...
- **Descriptive associations with physical or mental health conditions (educational reading):** ...
- **Investigated biomarkers:** ...

| Evidence Level | Findings Supported by the Sources | References |
| :--- | :--- | :--- |
| **Strong evidence** | ... | `(1, 2)` |
| **Moderate evidence** | ... | `(3)` |
| **Consistent biological plausibility** | ... | `(4)` |
| **Limited or emerging evidence** | ... | `(5)` |

---

## 8. Scientific References (Vancouver Style)

Complete standardized catalog centralized in [[00_ReferenciasCientificas#<N>. <Emotion Name>]]. Numbered correspondence `(1)` to `(N)` used in this report (always include authors + **full article title** + journal/year/vol/pages + DOI):

1. Surname AB, Surname CD. Full scientific article title. *Journal*. Year;Vol(Issue):Pages. doi:...

---

## 9. Gaps and Methodological Limitations

### 9.1. Topics not covered by the curated sources (reserved for future enrichment)
- *(List every subtopic lacking source support with clear indication of what is missing.)*

### 9.2. Methodological limitations declared by the authors
- *(List actual study limitations reported in the papers: cross-sectional design, small/homogeneous samples, short PPG windows, unadjusted confounders, animal models, etc.)*

---

## 10. Change Log

- **Date:** DD/MM/YYYY HH:MM
- **Change:** Initial consolidation of V2 English Scientific Base Report from single-source fact sheets in `99_Arquivo/99.2_PesquisasDeConteudo/extracoes/<slug>/fichas/`.
```
