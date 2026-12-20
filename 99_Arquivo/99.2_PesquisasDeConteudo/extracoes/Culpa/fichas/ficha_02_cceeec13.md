## Source (2) — Cardiovascular diseases and depression: A meta-analysis and Mendelian randomization analysis - PMC

- **UUID:** `cceeec13-608a-44ed-835f-e709248c79be`
- **URL:** https://pmc.ncbi.nlm.nih.gov/articles/PMC12339367/
- **Char count:** `165335` | **Extracted:** 05/12/2026 13:51

### 0. Vancouver Metadata & Study Profile
- **Authors:** Zeng J, Qiu Y, Yang C, Fan X, Zhou X, Zhang C, Zhu S, Long Y, Hashimoto K, Chang L, Wei Y (corrected author order per published erratum) [1, 2].
- **Exact Full Title:** Cardiovascular diseases and depression: A meta-analysis and Mendelian randomization analysis [3].
- **Journal / Source, Year, Volume(Issue):Pages, DOI/URL:** *Mol Psychiatry*, 2025 Apr 17;30(9):4234–4246. doi: 10.1038/s41380-025-03003-2 (PMCID: PMC12339367; PMID: 40247128; URL: https://pmc.ncbi.nlm.nih.gov/articles/PMC12339367/; Correction: *Mol Psychiatry*. 2025 May 14;30(9):4444, doi: 10.1038/s41380-025-03049-2) [3-5].
- **Study Design:** Systematic review and meta-analysis of population-based and community-based prospective cohort, follow-up, and longitudinal human studies (2013–2024; PRISMA-compliant; PROSPERO: CRD42023484984), paired with a two-sample bidirectional Mendelian randomization (MR) analysis using summary-level human genome-wide association study (GWAS) data [6-9].
- **Population / Sample:**
  - **Meta-analysis:** 39 studies encompassing 63,444 patients with cardiovascular disease (CVD), including 12,308 diagnosed with depression [4, 9]. Anxiety prevalence was analyzed across 10 studies (1,473 anxious patients out of 6,366 total), and all-cause mortality across 15 studies (N = 36,375) [10]. Studies originated predominantly from the United States, the Netherlands, Japan, and China [9].
  - **MR Analysis (GWAS summary datasets):**
    - *CVD (FinnGen, Finland):* N = 412,181 (201,529 cases; 210,652 controls) [11, 12].
    - *Coronary artery disease (CAD; CVDKP, European & East Asian):* N = 1,378,170 (210,842 cases; 1,167,328 controls) [11, 12].
    - *Myocardial infarction (MI; GWAS Catalog, European):* N = 639,221 (61,505 cases; 577,716 controls) [11, 12].
    - *Heart failure (GWAS Catalog, African, East Asian, & European):* N = 1,665,481 (115,150 cases; 1,550,331 controls) [11, 12].
    - *Hypertension (GWAS Catalog, European):* N = 484,598 (129,909 cases; 354,689 controls) [11, 12].
    - *Depression (FinnGen, Finland):* N = 406,986 (47,696 cases; 35,290 controls reported in Table 1 and text) [11, 12].
    - *Major depressive disorder (MDD; PGC, European):* N = 500,199 (170,756 cases; 329,443 controls) [11, 12].
    - *Anxiety (PGC, European):* N = 17,310 (5,580 cases; 11,730 controls) [11, 12].

---

### A. Empirical Measurements & Own Findings
- **Constructs, Instruments, and Analytical Methods:**
  - **Meta-analysis:** Depression and anxiety diagnoses in included studies were established via ICD-10 or DSM-IV/DSM-5 diagnostic interviews or validated symptom scales [7]. Study quality was rated using the Newcastle-Ottawa Scale (NOS; most scored 7–9 out of 9) [9, 13]. Pooled prevalence and unadjusted all-cause mortality hazard ratios (HRs) were estimated using random-effects models due to high heterogeneity (assessed via Cochran's Q and \\(I^2\\)), alongside leave-one-out sensitivity and subgroup analyses [13, 14].
  - **Bidirectional MR:** Single nucleotide polymorphisms (SNPs) were selected at \\(P < 5 \times 10^{-8}\\) (relaxed to \\(P < 5 \times 10^{-5}\\) when \\(< 3\\) SNPs were available), clumped for linkage disequilibrium (\\(r^2 < 0.001\\), 10,000 kb), filtered for instrument strength (\\(F > 10\\)), checked for confounders (gender, race, physical activity, obesity, BMI, HDL cholesterol, total cholesterol, dyslipidemia) via LDtrait, and cleared of palindromic SNPs [15]. Primary causal estimates used inverse-variance weighted (IVW) regression, supplemented by weighted median and MR-Egger methods, MR-PRESSO outlier removal, MR-Egger intercept pleiotropy testing, Cochran's Q heterogeneity testing, leave-one-out analysis, and false discovery rate (FDR) correction [16, 17].
- **Primary Meta-analysis Findings:**
  - **Overall Depression Prevalence in CVD:** 20.8% (95% CI: 17.3–25.1%; \\(I^2 = 99.25\%\\)) [14].
  - **Subgroup Depression Prevalence:** 19.8% (95% CI: 16.0–24.6%) in CAD patients and 24.7% (95% CI: 17.9–34.3%) in heart failure patients [14].
  - **Overall Anxiety Prevalence in CVD:** 23.2% (95% CI: 17.3–29.2%) [14].
  - **All-Cause Mortality:** Depressive symptoms in CVD patients were significantly associated with increased unadjusted all-cause mortality compared with non-depressed CVD patients (HR = 2.095, 95% CI: 1.723–2.546) [14]. Leave-one-out analysis confirmed no single study disproportionately drove the pooled estimate [14].
- **Primary MR Findings (Direction and Significance):**
  - **Forward MR (Overall CVD \\(\rightarrow\\) MDD/Anxiety):** Null findings via IVW for overall CVD on MDD (OR = 1.003, 95% CI: 0.960–1.047, \\(P = 0.905\\); 50 SNPs) and on anxiety (OR = 1.187, 95% CI: 0.942–1.495, \\(P = 0.146\\); 51 SNPs) [18, 19].
  - **Forward MR (CVD Subtypes \\(\rightarrow\\) Depression/MDD, IVW):** Significant pre-FDR associations were observed for CAD \\(\rightarrow\\) MDD (OR = 1.021, 95% CI: 1.001–1.041, \\(P = 0.035\\)), MI \\(\rightarrow\\) depression (OR = 1.038, 95% CI: 1.005–1.072, \\(P = 0.022\\)), heart failure \\(\rightarrow\\) MDD (OR = 1.064, 95% CI: 1.003–1.129, \\(P = 0.039\\)), and hypertension \\(\rightarrow\\) depression (OR = 1.517, 95% CI: 1.210–1.903, \\(P < 0.001\\)) [19, 20]. After FDR correction, only the hypertension-depression link remained statistically significant, while the others were classified as suggestive [20].
  - **Reverse MR (Depression/MDD \\(\rightarrow\\) CVD, IVW):** Strong causal effects surviving FDR correction were found for depression \\(\rightarrow\\) CAD (OR = 1.183, 95% CI: 1.057–1.325, \\(P = 0.004\\)), depression \\(\rightarrow\\) MI (OR = 1.214, 95% CI: 1.091–1.351, \\(P < 0.001\\)), MDD \\(\rightarrow\\) CVD (OR = 1.168, 95% CI: 1.073–1.270, \\(P < 0.001\\)), MDD \\(\rightarrow\\) CAD (OR = 1.337, 95% CI: 1.222–1.462, \\(P < 0.001\\)), MDD \\(\rightarrow\\) MI (OR = 1.281, 95% CI: 1.142–1.438, \\(P < 0.001\\)), and MDD \\(\rightarrow\\) heart failure (OR = 1.107, 95% CI: 1.025–1.196, \\(P = 0.010\\)) [21]. (Figure 5C also reports MDD \\(\rightarrow\\) hypertension: OR = 1.013, 95% CI: 1.001–1.025, \\(P = 0.035\\) [19].)
  - **Reverse MR (Anxiety \\(\rightarrow\\) CVD):** A weak nominal association was observed for anxiety \\(\rightarrow\\) heart failure (OR = 1.008, 95% CI: 1.000–1.016, \\(P = 0.048\\)), which did not survive FDR correction, and no causal relationship was found with other CVDs [21, 22].
  - **Sensitivity Checks:** MR-PRESSO global tests and MR-Egger intercepts were non-significant (\\(P > 0.05\\)), indicating no horizontal pleiotropy; \\(F\\)-statistics exceeded 10, and leave-one-out plots showed no single-SNP dominance [22, 23].

---

### B. Secondary Literature & Mechanisms Cited (Intro / Review / Discussion)
- **Epidemiology & Subthreshold Risk:** Prior meta-analyses reported ~18.4% overall depression prevalence in CVD (Rafiei et al.), 15–20% in CAD, 21.6% in heart failure (Rutledge et al.), and up to 47% in specific regions [24]. Pooled cohort data (Harshfield et al.) showed even subthreshold depressive symptoms below MDD criteria correlate with incident CVD [25, 26]. Sex and regional differences were noted, with stronger depression-mortality links in urban settings (Santosa et al.), in U.S. women (Zhang et al.), and in Chinese men (Meng et al.), and higher cardiac anxiety in the Americas and among women (Karami et al.) [24, 25].
- **Biological & Molecular Pathways Linking Depression and CVD:**
  - *Immune/Inflammatory:* Heightened inflammatory markers, including interleukin-6 (IL-6) and C-reactive protein (CRP), which may have a causal relationship with depression and CVD (Khandaker et al.; Mattina et al.; Shao et al.) [27, 28].
  - *Neuroendocrine & Autonomic:* Abnormal hypothalamic-pituitary-adrenal (HPA) axis function, elevated circulating cortisol, and heightened sympathetic nervous system (SNS) activity / cardiac autonomic dysregulation contributing to hypertension and CVD (Carney et al.; Wang et al.; Vaccarino & Bremner; Tokioka et al.) [27-29].
  - *Neurotrophic & Neurochemical:* Reduced brain-derived neurotrophic factor (BDNF) (Hashimoto; Fioranelli et al.) and serotonin dysfunction following MI (Yang et al.) [27, 28].
  - *Vascular, Hematologic, & Microbial:* Endothelial dysfunction, platelet hyperactivation (Amadio et al.), exosomal signaling disruptions (Yang et al.), and gut microbiota/metabolite imbalances (Huang et al.; Yang et al.) [27, 28].
- **Cardiometabolic & Behavioral Mediators:** Four causal cardiometabolic mediators—hyperlipidemia, hypertension, type 2 diabetes, and prescription opioid use—were cited as linking depression to CVD (Lu et al.; Civieri et al.) [29]. Chronic stress and inflammation in depression dysregulate lipid metabolism (elevating cholesterol and triglycerides, promoting atherosclerosis) [28, 29]. Unhealthy behaviors (poor diet, physical inactivity, smoking, substance abuse, medication non-compliance) also contribute [27-29]. Prescription opioids used for pain/anxiety in CVD patients can trigger hemodynamic, vascular, and proarrhythmic events, while genetic liability to opioid use increases MDD/anxiety risk (Chow et al.; Krantz et al.; Rosoff et al.) [29]. One cited study (Cao et al. / Li et al.) reported antidepressant use, rather than depression itself, correlated with higher CVD risk [25, 30].

---

### C. Deep Extraction by 7-Pillar Items (Expand ONLY items supported by this source)
*Note on Construct Scope:* **Guilt** is not mentioned or studied in this source. The source exclusively examines **depression / MDD** and **anxiety** in relation to **cardiovascular diseases**. Below are only the 7-pillar items supported by this source's text regarding depression/anxiety and CVD:

- **2. Associated or Derived Emotions:** Anxiety frequently co-occurs with depression in CVD populations; the meta-analysis estimated anxiety prevalence at 23.2% (95% CI: 17.3–29.2%) among CVD patients, alongside a 20.8% prevalence of depression [14]. Cited literature also notes loneliness alongside depressive symptoms in older adults with incident CVD [25].
- **7. Compensatory Behavioral Patterns:** Unhealthy lifestyle behaviors—specifically poor diet, physical inactivity, smoking, substance abuse, and non-compliance with cardiac medications—are documented in cited literature as behavioral pathways through which depression increases cardiovascular risk [27-29].
- **11. Possible Systemic Origins:** Shared environmental factors (e.g., diet, physical activity, smoking, alcohol consumption, socioeconomic status, urban vs. rural economic context, healthcare access) are cited as contributors to CVD-depression comorbidity and heterogeneity across populations [24, 25, 28, 31].
- **13. Biochemistry, Neurotransmitters, Hormones & Neuromodulators:** Cited literature implicates elevated circulating stress hormones such as cortisol, heightened inflammatory cytokines/markers (IL-6, CRP), reduced brain-derived neurotrophic factor (BDNF), serotonin dysfunction (post-MI), and elevated triglycerides/cholesterol in the depression-CVD link [27-29].
- **14. Systemic Physiological Responses:** Cited mechanisms include cardiac autonomic nervous system dysregulation, heightened sympathetic nervous system activity, endothelial dysfunction, platelet hyperactivation, dysregulation of lipid metabolism (promoting atherosclerosis), hemodynamic/proarrhythmic vascular reactions (via opioid use/withdrawal), and gut microbiota imbalances [27-29].
- **15. Stress Axes Activation (HPA & SAM):** Depression is associated in cited literature with abnormal hypothalamic-pituitary-adrenal (HPA) axis function, elevated circulating cortisol, and heightened sympathetic nervous system activity, which contribute to hypertension development and worsening [28, 29].
- **16. Associated Functional Complaints:** Restless sleep (cited in middle-aged and older adults in relation to depressive symptoms and CVD incidence) and chest pain (in cited CHD literature) are noted [25, 32].
- **20. Integrative Psychophysiological Loop:** The authors' bidirectional MR and cited literature support a reinforcing loop in which depression/MDD causally increases the risk of CAD, MI, and heart failure via chronic stress, HPA-axis and sympathetic activation, systemic inflammation, lipid/metabolic dysregulation (hyperlipidemia, diabetes, hypertension), and unhealthy behaviors, while specific CVD subtypes—most notably hypertension—in turn increase depression risk [20, 21, 28, 29].
- **21. Biomarkers & Associations with Physical/Mental Conditions:** Investigated phenotypes and cited biomarkers include IL-6, CRP, triglycerides, cortisol, and BDNF [27-29]. Empirically, depression/MDD is associated with increased all-cause mortality in CVD (HR = 2.095) and causally linked to CAD, MI, and heart failure, while hypertension is causally linked to depression [14, 20, 21]. Cited literature also links depression/CVD comorbidity to type 2 diabetes, hyperlipidemia, and prescription opioid use [29].

---

### D. Author-Stated Methodological Limitations
- **Unverifiable MR Assumptions:** Although MR reduces observational confounding, its core instrumental variable assumptions are difficult to verify definitively; therefore, MR can suggest rather than conclusively prove causality [33].
- **Sample Size for Subgroups:** Even with large GWAS consortia (FinnGen, CVDKP, GWAS Catalog, PGC), sample sizes may still limit statistical power for subgroup analyses of specific CVD subtypes or depressive phenotypes [33].
- **Meta-analysis Bias & Heterogeneity:** The meta-analysis is subject to potential publication bias and substantial inter-study heterogeneity (e.g., \\(I^2 = 99.25\%\\) for depression prevalence), driven by differences in study design, diagnostic criteria, measurement scales, and population demographics [14, 25, 33].
- **GWAS Data Quality & Phenotypic Variability:** Variation in data quality, phenotype definitions, and measurement methods across underlying GWAS datasets can introduce heterogeneity and affect robustness [33, 34].
- **Population Stratification & Residual Confounding:** Differences in ancestry or unmeasured environmental exposures across GWAS populations may introduce population stratification bias, and lifestyle/environmental confounders (diet, physical activity, smoking, alcohol, socioeconomic status) may still indirectly influence results [31].
- **Small Effect Sizes & Polygenicity:** Several forward MR odds ratios were close to 1 (indicating modest practical impact), and the high polygenicity of depression may obscure subtype-specific genetic links to CVD [26, 34].

---

### E. Items Not Covered in This Source
- **With respect to Guilt (Target Construct):** `0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21` (Guilt is not addressed anywhere in this source).
- **With respect to the source's actual constructs (Depression / MDD / Anxiety and CVD):** `0, 1, 3, 4, 5, 6, 8, 9, 10, 12, 17, 18, 19`.
