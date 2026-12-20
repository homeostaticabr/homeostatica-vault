## Source (6) — Cardiovascular diseases and depression: A meta-analysis and Mendelian randomization analysis | Molecular Psychiatry

- **UUID:** `cfd795d4-6578-4c75-a406-e8e8922f7890`
- **URL:** https://www.nature.com/articles/s41380-025-03003-2
- **Char count:** `124777` | **Extracted:** 05/12/2026 14:59

### 0. Vancouver Metadata & Study Profile
- **Authors:** Zeng J, Qiu Y, Yang C, Fan X, Zhou X, Zhang C, Zhu S, Long Y, Hashimoto K, Chang L, Wei Y (author order corrected on 09 May 2025) [1, 2].
- **Exact Full Title:** Cardiovascular diseases and depression: A meta-analysis and Mendelian randomization analysis [1, 3].
- **Journal / Source, Year, Volume(Issue):Pages, DOI/URL:** *Molecular Psychiatry*, 2025, 30([Not reported in source]; issue date September 2025):4234–4246, DOI: https://doi.org/10.1038/s41380-025-03003-2 [1, 3].
- **Study Design:** Systematic review and meta-analysis (conducted per PRISMA guidelines and registered in PROSPERO: CRD42023484984) of population-based and community-based prospective cohort, follow-up, and longitudinal human studies, paired with a two-sample bidirectional Mendelian randomization (MR) analysis using summary-level human genome-wide association study (GWAS) datasets [4-7].
- **Population / Sample:**
  - **Meta-analysis:** 39 human studies published between 2013 and 2024 encompassing 63,444 patients with cardiovascular disease (CVD), of whom 12,308 were diagnosed with depression (19 studies on coronary artery disease [CAD], 16 on heart failure, and 4 on other CVD types) [8-10]. Anxiety prevalence was reported in 10 studies (1,473 cases among 6,366 total participants), and all-cause mortality was examined in 15 studies (N = 36,375) [10].
  - **Mendelian Randomization (GWAS summary-level human cohorts):** CVD from FinnGen (412,181 samples: 201,529 cases; 210,652 controls); CAD from CVDKP (210,842 cases; 1,167,328 controls); myocardial infarction from GWAS Catalog (61,505 cases; 577,716 controls); heart failure from GWAS Catalog (115,150 cases; 1,550,331 controls); hypertension from GWAS Catalog (129,909 cases; 354,689 controls); major depressive disorder (MDD) from PGC (170,756 cases; 329,443 controls); depression from FinnGen (47,696 cases; 35,290 controls); and anxiety from PGC (5,580 cases; 11,730 controls) [11].

---

### A. Empirical Measurements & Own Findings
**Note on Target Construct (Anger):** The authors did not measure or analyze anger as a primary construct or outcome; their empirical analyses focused exclusively on depression, MDD, anxiety, CVD subtypes, and all-cause mortality [8, 10, 12]. (Anger appears only once in the reference list within the title of an included meta-analysis cohort study by Nakamura et al., 2013 [13]).

- **Constructs, Diagnostic Criteria, and Analytical Methods:**
  - **Meta-analysis:** Evaluated baseline prevalence of depression and anxiety diagnosed via established systems (ICD-10, DSM-IV, or DSM-5) using diagnostic interviews or validated scales, as well as hazard ratios (HRs) for all-cause mortality [6, 14]. Study quality was scored using the Newcastle-Ottawa Scale (NOS), with most included articles scoring 7 to 9 points [9, 15]. Heterogeneity was assessed with Cochran's Q test and the \\(I^2\\) statistic, and leave-one-out sensitivity analyses were conducted in R 4.3.2 (`meta` and `metafor` packages) [15, 16].
  - **Bidirectional MR:** Instrumental variables (IVs) were single nucleotide polymorphisms (SNPs) selected at \\(P < 5 \times 10^{-8}\\) (relaxed to \\(P < 5 \times 10^{-5}\\) when fewer than 3 SNPs were identified), pruned for linkage disequilibrium (\\(r^2 < 0.001\\), 10,000 kb), filtered for instrument strength (\\(F\\)-statistic \\(> 10\\)), adjusted for confounders (gender, race, physical activity, obesity, BMI, HDL cholesterol, total cholesterol, dyslipidemia) via LDtrait, and cleared of palindromic SNPs [17]. Primary causal estimation used inverse-variance weighted (IVW) models, complemented by weighted median and MR-Egger methods, MR-PRESSO outlier removal, MR-Egger intercept pleiotropy tests, Cochran's Q heterogeneity tests, leave-one-out analyses, and false discovery rate (FDR) correction (\\(P_{\text{FDR}} < 0.05\\) significant; \\(P < 0.05\\) without FDR survival suggestive) [18, 19].

- **Primary Empirical Findings (Meta-Analysis):**
  - **Depression prevalence in CVD:** Overall estimated prevalence was 20.8% (95% CI: 17.3–25.1%; \\(I^2 = 99.25\%\\)) [16]. Subgroup prevalences were 19.8% (95% CI: 16.0–24.6%) in CAD and 24.7% (95% CI: 17.9–34.3%) in heart failure (cited as 25.1% in the Discussion) [16, 20].
  - **Anxiety prevalence in CVD:** Overall estimated prevalence was 23.2% (95% CI: 17.3–29.2%; cited as 23.4% in the Discussion) [16, 20].
  - **All-cause mortality:** Depressive symptoms were significantly associated with increased unadjusted all-cause mortality compared with non-depressed CVD patients (HR = 2.095, 95% CI: 1.723–2.546) [16]. Leave-one-out analysis showed no single study disproportionately drove the pooled results [16].

- **Primary Empirical Findings (Bidirectional MR):**
  - **Forward MR (CVD \\(\rightarrow\\) Depression/Anxiety):** Overall CVD showed no significant causal association with MDD (OR = 1.003, 95% CI: 0.960–1.047, \\(P = 0.905\\); 50 SNPs) or anxiety (OR = 1.187, 95% CI: 0.942–1.495, \\(P = 0.146\\); 51 SNPs) [12, 21]. Across CVD subtypes, IVW revealed initial associations for CAD \\(\rightarrow\\) MDD (OR = 1.021, 95% CI: 1.001–1.041, \\(P = 0.035\\)), myocardial infarction \\(\rightarrow\\) depression (OR = 1.038, 95% CI: 1.005–1.072, \\(P = 0.022\\)), heart failure \\(\rightarrow\\) MDD (OR = 1.064, 95% CI: 1.003–1.129, \\(P = 0.039\\)), and hypertension \\(\rightarrow\\) depression (OR = 1.517, 95% CI: 1.210–1.903, \\(P < 0.001\\)) [21, 22]. After FDR correction, only the hypertension–depression association remained statistically significant, while the others were classified as suggestive [22].
  - **Reverse MR (Depression/MDD/Anxiety \\(\rightarrow\\) CVD):** Strong FDR-significant causal associations were identified for depression \\(\rightarrow\\) CAD (OR = 1.183, 95% CI: 1.057–1.325, \\(P = 0.004\\)), depression \\(\rightarrow\\) myocardial infarction (OR = 1.214, 95% CI: 1.091–1.351, \\(P < 0.001\\)), MDD \\(\rightarrow\\) CVD (OR = 1.168, 95% CI: 1.073–1.270, \\(P < 0.001\\)), MDD \\(\rightarrow\\) CAD (OR = 1.337, 95% CI: 1.222–1.462, \\(P < 0.001\\)), MDD \\(\rightarrow\\) myocardial infarction (OR = 1.281, 95% CI: 1.142–1.438, \\(P < 0.001\\)), and MDD \\(\rightarrow\\) heart failure (OR = 1.107, 95% CI: 1.025–1.196, \\(P = 0.010\\)) [21, 23]. MDD \\(\rightarrow\\) hypertension showed an initial association (OR = 1.013, 95% CI: 1.001–1.025, \\(P = 0.035\\)) [21], and anxiety \\(\rightarrow\\) heart failure showed a weak initial association (OR = 1.008, 95% CI: 1.000–1.016, \\(P = 0.048\\)) that did not survive FDR correction [23].
  - **Sensitivity Checks:** MR-PRESSO global tests and MR-Egger intercept tests were non-significant (\\(P > 0.05\\)), indicating no horizontal pleiotropy; \\(F\\)-statistics were \\(> 10\\), and leave-one-out analyses confirmed no single SNP drove the results [24, 25].

---

### B. Secondary Literature & Mechanisms Cited (Intro / Review / Discussion)
All secondary mechanisms compiled by the authors pertain to **depression, anxiety, and CVD** (none pertain to anger):
- **Inflammatory & Immune Pathways:** Hyperactivation of the inflammatory response and elevated inflammatory markers—including interleukin-6 (IL-6), C-reactive protein (CRP), and triglycerides—are cited as potential causal or shared mechanisms linking depression and CVD (Mattina et al.; Shao et al.; Khandaker et al.; Yang et al.) [26-31].
- **Neurotrophic & Monoaminergic Pathways:** Reduced brain-derived neurotrophic factor (BDNF) levels, sigma-1 receptor chaperone signaling (Hashimoto; Fioranelli et al.) [26, 29, 32], and serotonin dysfunction following myocardial infarction (Yang et al.) [27, 31] are compiled as candidate molecular links.
- **Autonomic & Neuroendocrine (HPA Axis) Dysregulation:** Altered cardiac autonomic nervous system function, heightened sympathetic nervous system activity, abnormal hypothalamic-pituitary-adrenal (HPA) axis function, and elevated circulating cortisol are cited as contributors to hypertension and cardiovascular risk in depression (Carney et al.; Wang et al.; Tokioka et al.; Fuchs & Whelton; Yang et al.) [26, 27, 31-34].
- **Vascular, Hematologic & Metabolic Mediators:** Endothelial dysfunction, platelet hyperactivation (Amadio et al.) [26, 27, 35], and chronic-stress-driven dysregulation of lipid metabolism leading to elevated cholesterol and atherosclerosis [33] are cited. Four cardiometabolic mediators—hyperlipidemia, hypertension, diabetes (including type 2 diabetes mellitus, partially mediating CAD/MI risk; Lu et al.), and prescription opioid use (linked to hemodynamic changes, vascular reactions, and proarrhythmic/electrophysiological effects; Chow et al.; Krantz et al.; Rosoff et al.)—are highlighted in the Discussion (Civieri et al.) [30, 33, 36, 37].
- **Gut-Heart-Brain Axis & Exosomal Signaling:** Gut microbiota imbalance and exosomal signaling disruptions are cited as contributors to comorbid heart failure and post-MI depression (Huang et al.; Liao et al.; Yang et al.) [26, 27, 31, 35, 38].
- **Behavioral, Pharmacological & Contextual Factors:** Unhealthy lifestyle behaviors (poor diet, physical inactivity, smoking, substance abuse), non-compliance with cardiac medications, restless sleep, loneliness, sub-threshold depressive symptoms (Harshfield et al.) [39, 40], and potential mediating effects of antidepressant use (Cao et al. / Li et al.) [41] are cited as contributing to CVD incidence and mortality [26, 27, 39, 41].

---

### C. Deep Extraction by 7-Pillar Items
No items (`0–21`) are expanded because this source investigates **depression, anxiety, and cardiovascular diseases** and does not examine, define, or provide mechanistic data on the target construct **Anger** [8, 12].

---

### D. Author-Stated Methodological Limitations
- **Unverifiable MR Assumptions:** While MR mitigates some limitations of observational studies, it relies on core assumptions that are difficult to verify; therefore, MR can suggest but cannot definitively establish causality [42].
- **Subgroup Sample Size & Small Effect Sizes:** Despite using large GWAS consortia (FinnGen, CVDKP, GWAS Catalog, PGC), sample sizes may still limit subgroup analyses for specific CVD subtypes or depressive phenotypes [42]. Additionally, several statistically significant associations yielded odds ratios close to 1, indicating potentially limited practical impact and requiring cautious interpretation [43].
- **Meta-Analysis Bias & Heterogeneity:** The meta-analysis is subject to publication bias and substantial inter-study heterogeneity (e.g., \\(I^2 = 99.25\%\\) for depression prevalence) driven by differences in study methodologies, data collection instruments, diagnostic criteria, sample characteristics (age, sex), healthcare access, socioeconomic factors, and geographic/demographic contexts [16, 20, 39, 42].
- **GWAS Quality, Phenotype Heterogeneity & Polygenicity:** Data quality varies across GWAS datasets, and differences in phenotype definitions and measurement methods introduce variability [42]. Heterogeneity among CVD subtypes and the high polygenicity of depression may obscure specific subtype-level genetic links [44].
- **Pleiotropy & Unmeasured Confounding:** Horizontal or correlated pleiotropy, mechanism-specific causal effects, population stratification (unmeasured differences in ancestry or environmental exposures), and lifestyle/environmental confounders (diet, physical activity, smoking, alcohol consumption, socioeconomic status) may still bias or indirectly influence MR estimates [44, 45].

---

### E. Items Not Covered in This Source
`0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21` (none of the 7-pillar items are addressed for **Anger** in this source).
