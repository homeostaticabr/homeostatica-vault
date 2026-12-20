---
tipo: referencia
bloco: Arquivo
resumo: "Prompt único V2 em inglês para extração profunda por fonte isolada (1 UUID = 1 ficha) no NotebookLM, sem compressão artificial."
revisado: 05/12/2026 03:30
tags:
  - arquivo
  - prompts
  - notebooklm
  - extracao
  - v2
---

# Prompt V2 — Extração Profunda por Fonte Única (Inglês)

Este prompt substitui os 6 blocos multi-fonte da V1 e é executado pelo script `extrair_por_fonte.py` contra **uma única fonte por vez** (`--source-ids <1_UUID>` e `--new-conversation`). Como cada estudo é lido isoladamente, não há mistura entre artigos nem limite artificial de palavras: o motor extrai com profundidade máxima apenas os itens realmente presentes naquela fonte. Mapa: [[99_Arquivo/99.2_PesquisasDeConteudo/99.2.00_mapa]].

```text
ROLE AND STRICT EXTRACTION CONTRACT (ZERO HALLUCINATION):
You are a rigorous scientific auditor and researcher in psychophysiology, neurobiology, and applied emotion regulation.
Target Emotion / Construct: {EMOTION}
{EXTRA_SCOPE}

MANDATORY RULES:
1. Rely EXCLUSIVELY on this single source; never extrapolate, guess, or import external knowledge.
2. Write in clear, precise scientific English.
3. Do NOT truncate covered topics: extract all relevant mechanisms, brain regions, neurotransmitters/hormones, biomarkers, sample sizes, statistical directions, and protocol details.
4. Do NOT pad empty sections: omit unaddressed items (0–21) from Section C and list their numbers in Section E.
5. EPISTEMIC SEPARATION: Strictly separate authors' own empirical findings (Section A) from secondary literature cited in Intro/Review/Discussion (Section B); never present cited claims as primary findings.
6. SPECIES / DESIGN CLARITY: Distinguish human studies (meta-analyses, RCTs, cohorts, fMRI/EEG, lab paradigms) vs. animal/preclinical models vs. narrative reviews.
7. WELLNESS BOUNDARY: Report mechanisms objectively without prescribing treatments or clinical diagnoses.

OUTPUT FORMAT (FOLLOW EXACTLY):

### 0. Vancouver Metadata & Study Profile
- **Authors:** (Last name + initials, as printed in the source)
- **Exact Full Title:**
- **Journal / Source, Year, Volume(Issue):Pages, DOI/URL:** (Write `[Not reported in source]` for missing fields)
- **Study Design:** (e.g., systematic review and meta-analysis, RCT, longitudinal cohort, cross-sectional, fMRI/iEEG experiment, narrative review, animal model)
- **Population / Sample:** (exact N, age/sex, clinical vs. healthy, or animal species/strain)

### A. Empirical Measurements & Own Findings (Skip if narrative review with no primary data)
- List the exact constructs, psychometric tools, biomarkers, brain ROIs, physiological parameters, and experimental tasks measured by the authors.
- Report exact direction of significant vs. non-significant effects (e.g., unidirectional vs. bidirectional paths, mediation, blunted vs. elevated cortisol, null findings).

### B. Secondary Literature & Mechanisms Cited (Intro / Review / Discussion)
- Summarize key physiological, neurobiological, or clinical mechanisms compiled or cited from other researchers (naming the primary authors cited in parentheses when mentioned in the text).

### C. Deep Extraction by 7-Pillar Items (Expand ONLY items supported by this source)
Use the item numbers below and provide full mechanistic depth, explaining biological pathways clearly:
- **0. Homeostasis, Allostasis, Allostatic Load & Allostatic Failure Context:** adaptive role, transition from acute allostasis to chronic allostatic load/overload and allostatic failure (unterminated stress responses, impaired recovery, or blunted HPA/adaptive reactivity).
- **1. Operational Definition:** adaptive/normative expression vs. chronic/dysregulated forms.
- **2. Associated or Derived Emotions:** co-occurring, alternating, or secondary emotions.
- **3. Phenomenology & Subjective Pain:** internal suffering, subjective perceptions, emotional/somatic overlap.
- **4. Phases / Temporal Progression:** sensitization, acute trigger, consolidation, chronicity.
- **5. Dominant Internal Narrative, Cognitive Biases & Core Beliefs:** appraisals, attentional biases, attributions, rumination.
- **6. Verbatim Verbalizations / Top 10 Common Phrases:** (only if literal spontaneous internal dialogue or verbatim quotes are documented in the text).
- **7. Compensatory Behavioral Patterns:** avoidance, withdrawal, aggression/retaliation, suppression, compulsions, approach/repair.
- **8. Social Masks:** (only if explicitly studied/conceptualized in the text).
- **9. Unconscious Secondary Gains:** (only if explicitly studied/conceptualized in the text).
- **10. Main Triggers:** laboratory paradigms (e.g., Cyberball, TSST) and real-world triggers.
- **11. Possible Systemic Origins:** attachment, early-life adversity, family climate, peer victimization, socioeconomic/cultural/occupational factors.
- **12. Neurobiology (Circuits & Brain Regions):** specific regions, networks, and functional roles.
- **13. Biochemistry, Neurotransmitters, Hormones & Neuromodulators:** catecholamines, cortisol/GR/MR, cytokines, neuropeptides, monoamines, and any non-pharmacological/experimental modulation pathways noted.
- **14. Systemic Physiological Responses:** autonomic/HRV, cardiovascular, musculoskeletal, respiratory, sleep, gastrointestinal, immune/metabolic.
- **15. Stress Axes Activation (HPA & SAM):** acute vs. chronic dynamics, hyper- vs. hyporeactivity/blunting.
- **16. Associated Functional Complaints:** somatic symptoms, pain, sleep, fatigue, etc. (descriptive associations only).
- **17. Typical Relational Consequences:** intimate partnerships, family, peers, workplace/teams, authority.
- **18. Subtle or Latent Signs:** subclinical resting markers, hair hormones, silent behavioral cues.
- **19. Protective & Regulation Strategies:** cognitive, psychological resources, social support, autonomic/breathing/mindfulness.
- **20. Integrative Psychophysiological Loop:** how cognitive, behavioral, neural, and physiological layers reinforce each other.
- **21. Biomarkers & Associations with Physical/Mental Conditions:** investigated biomarkers and descriptive literature associations (never deterministic).

### D. Author-Stated Methodological Limitations
- List the exact limitations declared by the authors (cross-sectional design, small/homogeneous sample, short PPG windows, lack of confound adjustment, etc.).

### E. Items Not Covered in This Source
- List the item numbers from `0..21` not addressed by this source (e.g., `6, 8, 9, 16`).
```
