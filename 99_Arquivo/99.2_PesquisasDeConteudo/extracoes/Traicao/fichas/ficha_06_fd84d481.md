## Source (6) — Perceived stress and allostatic load: Results from the All of Us Research Program | PLOS One

- **UUID:** `fd84d481-a6c4-44a0-9c36-328492152d3f`
- **URL:** https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0330106
- **Char count:** `83104` | **Extracted:** 05/12/2026 16:48

*Note: This single source examines perceived stress, allostatic load, and social determinants of health in the All of Us Research Program; it does not directly investigate or mention betrayal [1-3]. All extracted data below are strictly restricted to what is reported in this source.*

### 0. Vancouver Metadata & Study Profile
- **Authors:** Morley F, Mount L, An A, Phillips E, Tamimi RM, Kensler KH [4, 5].
- **Exact Full Title:** Perceived stress and allostatic load: Results from the *All of Us* Research Program [1, 4, 5].
- **Journal / Source, Year, Volume(Issue):Pages, DOI/URL:** *PLoS One*, 2025, 20(8):e0330106, https://doi.org/10.1371/journal.pone.0330106 (URL: https://journals.plos.org/plosone/article?id=10.1371%2Fjournal.pone.0330106) [1, 5, 6].
- **Study Design:** Cross-sectional analysis of human observational cohort data from the *All of Us* Research Program (Controlled Tier V7 data release, enrolled 2017–2022) [1, 7, 8].
- **Population / Sample:** N = 7,415 community-dwelling adults aged 18–65 years in the United States (median age at enrollment: 52.4 years; 73.5% non-Hispanic White, 9.9% non-Hispanic Black, 8.8% Hispanic, 4.4% another race/ethnicity, 3.3% unknown; adults aged ≥65 years were excluded) [1, 7-9].

### A. Empirical Measurements & Own Findings
- **Constructs, Psychometric Tools, and Covariates Measured:**
  - **Perceived Stress:** 14-item Cohen's Perceived Stress Scale (PSS), categorized as low (0–13), moderate (14–26), and high (27–40), and modeled continuously via restricted cubic splines (3 knots at the 10th, 50th, and 90th percentiles) [1, 2, 10].
  - **Individual & Neighborhood Social Determinants of Health (SDoH):** Neighborhood Social Cohesion Scale (NSCS; higher scores indicate lower cohesion), Neighborhood Disorder Scale (NDS), UCLA-6 Item Loneliness Scale (LON), Everyday Discrimination Scale (EDS), and a 2-item subset of Children's HealthWatch Hunger Vital Sign (HVS) for food insecurity [1, 3].
  - **Sociodemographic & Behavioral Covariates:** Age, sex at birth, race/ethnicity, nativity, employment, education, marital status, health insurance, poverty-to-income ratio (PIR: <200%, 200–400%, >400% of federal poverty level), cigarette smoking, electronic cigarette use, and alcohol consumption (AUDIT-C) [11-13].
- **Allostatic Load (AL) Biomarkers & Scoring:**
  - 12-component AL score (range 0–12) spanning 7 physiological systems, measured within a 3-year window (except medication use and asthma diagnosis):
    - **Cardiovascular:** systolic blood pressure, diastolic blood pressure, heart rate [14].
    - **Lipid metabolism:** HDL cholesterol, total cholesterol, triglycerides [14].
    - **Glucose metabolism:** glucose [14].
    - **Renal:** creatinine [14].
    - **Immune:** albumin, white blood cell count, and self-reported or EHR-recorded asthma diagnosis [14, 15].
    - **Anthropometric:** waist-to-hip ratio [14].
  - High-risk points were assigned for >75th percentile (<25th percentile for HDL and albumin), using sex-specific quartiles for HDL, waist-to-hip ratio, and creatinine [15]. Medication use from EHR RXNORM codes (antihypertensives, lipid modifiers, diabetes medications) assigned participants to the high-risk quartile for the corresponding system (systolic blood pressure, LDL cholesterol per text, and glucose) [14]. High AL was defined as AL score ≥6 (>75th percentile) vs. Low AL (<6) [15]. Inverse probability weighting (IPW) was applied to account for non-random EHR biomarker availability [12, 16].
- **Direction of Significant vs. Non-Significant Effects:**
  - **Stress Distribution:** 3,213 (43.3%) reported low stress, 3,566 (48.1%) moderate stress, and 636 (8.6%) high stress; overall median PSS was 15 and varied inversely with age (18 for 18–39 years, 16 for 40–54 years, 12 for 55–64 years) [9]. Nominally higher stress was observed among participants who were female, never married, Hispanic, unable to work, lower PIR, or reporting higher neighborhood disorder, discrimination, loneliness, and lower neighborhood social cohesion [9].
  - **Categorical Logistic Regression (PSS vs. High AL):**
    - *Model 1 (age, sex):* High vs. low stress significantly increased odds of high AL (OR = 2.18, 95% CI = 1.78, 2.66); moderate vs. low stress also increased odds (OR = 1.28, 95% CI = 1.11, 1.42) [17].
    - *Model 2 (+ sociodemographics):* Association attenuated but remained significant for high vs. low stress (OR = 1.46, 95% CI = 1.17, 1.81) [17].
    - *Model 3 (+ SDoH; primary model):* Further attenuated (OR = 1.28, 95% CI = 1.00, 1.63) [17].
    - *Model 4 (+ behavioral mediators: smoking, e-cigarettes, alcohol):* Essentially unchanged (OR = 1.29, 95% CI = 1.01, 1.65), indicating minimal mediation by these health behaviors [1, 17, 18]. Sensitivity analysis restricted to a 2-year biomarker window yielded similar results [17].
  - **Restricted Cubic Splines:** Continuous PSS was significantly associated with increased odds of high AL across Models 1–4 (Model 1 p for nonlinearity = 0.003), with substantial attenuation after sociodemographic and SDoH adjustment [13, 18].
  - **Stratified Heterogeneity (Model 3):**
    - *Age tertiles:* Non-significant heterogeneity (p-heterogeneity = 0.62); positive association across adults, strongest and nearly linear in ages 18–46, elevated for above-average stress in ages 47–57, and minimal increased risk in ages 58–65 [19, 20].
    - *Sex at birth:* Non-significant heterogeneity (p-heterogeneity = 0.81) [19].
    - *PIR:* Suggestive heterogeneity (p-heterogeneity = 0.12); individuals below the median PIR had higher baseline odds of high AL overall but little appreciable increase in AL with higher stress, whereas individuals above the median PIR showed suggestive increases in high AL odds with higher stress [19, 21].

### B. Secondary Literature & Mechanisms Cited
- **Epidemiology of Stress:** U.S. adult high-stress prevalence rose from 19% in 2019 to 24% in 2023 across all age groups except adults >65 years (American Psychological Association) [22]. Non-Hispanic Black and Hispanic individuals report higher stress than non-Hispanic White individuals (Fields et al.), and younger generations (Gen X, Gen Z, Millennials) face rising stress while adults >65 report lower stress and steady emotional well-being attributed to learned resilience and coping skills (Piao et al.; Mikneviciute et al.; Fields et al.; Cunningham et al.; Varma et al.) [20, 22-24].
- **Neurological Capacity & Appraisal:** Identical stressors elicit varying physiological magnitudes depending on inherent neurological capacity and self-regulation skills shaped by lived experiences (McEwen, Gray, & Nasca), as well as individual threat appraisal (Cohen, Kamarck, & Mermelstein) [2, 22, 23, 25].
- **Allostasis, AL, and Weathering:** AL models how physiologic systems respond to stressors to maintain stability; stress hormones such as cortisol and epinephrine elevate first, producing subclinical dysregulation across cardiovascular, metabolic, and immune systems (McEwen & Stellar; McEwen) [23, 26]. Cumulative physiologic cost produces "weathering," premature biological aging, chronic conditions (coronary heart disease, metabolic syndrome, hypertension, diabetes), and premature mortality (Geronimus et al.; McEwen; Mattei et al.) [22, 23, 26]. AL increases sharply before age 60 and plateaus afterward (Crimmins et al.) [8, 20, 24].
- **Social Determinants, SES, and Poverty:** Interpersonal dynamics (daily interactions, family/social dynamics, isolation, social support) and neighborhood/environmental contexts compound perceived stress and AL (Brenner et al.; Bateman et al.; Akilah et al.; Barrington et al.; Clark et al.; Dunkel Schetter et al.) [23, 25, 27]. Higher education, wealth, and strong home social support correlate with lower AL (Guidi et al.; Geronimus et al.; Cuevas et al.; Thomas Tobin & Hargrove) [23, 24, 28]. Poverty accelerates biological aging such that younger individuals in poverty exhibit biological risk comparable to wealthier individuals two decades older, with mortality differentials peaking in the 50s and disappearing in old age due to survivorship bias (Crimmins, Kim, & Seeman) [21, 24].

### C. Deep Extraction by 7-Pillar Items
- **0. Homeostasis, Allostasis, Allostatic Load & Allostatic Failure Context:**
  - Allostasis is the adaptive process by which physiologic systems respond to stressors to maintain internal stability [26]. When stress becomes chronic, repeated activation of stress mediators produces cumulative physiologic wear and tear—termed allostatic load (AL) and "weathering"—resulting in subclinical multisystem dysregulation, accelerated biological aging, and progression toward chronic disease and premature mortality [22, 26]. Age-related AL accumulation rises sharply prior to age 60 and subsequently plateaus [8, 20].
- **5. Dominant Internal Narrative, Cognitive Biases & Core Beliefs:**
  - While specific cognitive biases or beliefs are not studied, the authors ground their exposure measurement in threat appraisal: the physiologic stress response and its magnitude are dictated by the extent to which an individual appraises an experience as a threat, rather than the objective occurrence of the event itself [2].
- **7. Compensatory Behavioral Patterns:**
  - Cigarette smoking, electronic cigarette usage, and alcohol consumption (AUDIT-C) were modeled as potential behavioral mediators on the causal pathway between perceived stress and AL [11, 12]. However, adjusting for these behaviors in Model 4 produced virtually no change in the stress–AL association [17, 18].
- **11. Possible Systemic Origins:**
  - Stress exposure and AL are shaped by upstream individual, interpersonal, and structural determinants, including daily interpersonal interactions, family and social dynamics, loneliness/isolation, everyday discrimination, food insecurity, neighborhood disorder, low neighborhood social cohesion, low PIR/poverty, Medicaid receipt, and historical injustices/systemic inequities [3, 9, 21, 22, 27, 29].
- **13. Biochemistry, Neurotransmitters, Hormones & Neuromodulators:**
  - Stress response hormones—specifically cortisol, epinephrine, and DHEA-S—are identified in the literature as primary mediators that elevate first during stress exposure to drive downstream subclinical dysregulation, although these hormones were not directly measured in the authors' EHR-based AL algorithm [26, 30].
- **14. Systemic Physiological Responses:**
  - Chronic stress-related dysregulation is operationalized across seven physiological systems: cardiovascular (systolic/diastolic blood pressure, heart rate), lipid metabolism (HDL cholesterol, total cholesterol, triglycerides), glucose metabolism (glucose), renal (creatinine), immune (albumin, white blood cell count, asthma diagnosis), and anthropometric (waist-to-hip ratio) [14, 15].
- **15. Stress Axes Activation (HPA & SAM):**
  - The source cites primary hormonal outputs of both stress axes—cortisol (HPA) and epinephrine (SAM)—as the initial responders to perceived threat that initiate subclinical multisystem dysregulation when chronically activated [26].
- **17. Typical Relational Consequences:**
  - Relational and social contexts are examined as upstream determinants of stress exposure, encompassing daily life interactions, family and social dynamics, social isolation/loneliness, social support, and interpersonal discrimination [3, 9, 27].
- **19. Protective & Regulation Strategies:**
  - Cited protective factors against high stress and AL include inherent neurological capacity and self-regulation skills, learned resilience and coping skills (observed in older adults), higher education and wealth, strong social support at home, and policy interventions targeting upstream social determinants [20, 22, 28, 29].
- **20. Integrative Psychophysiological Loop:**
  - Upstream social, environmental, and interpersonal determinants (e.g., neighborhood disorder, discrimination, loneliness, poverty) shape an individual's subjective threat appraisal (perceived stress) [2, 3, 27]. Modulated by neurological capacity, self-regulation, age, sex, and socioeconomic status, elevated perceived stress drives primary stress hormone release (cortisol, epinephrine), which accumulates across cardiovascular, metabolic, renal, immune, and anthropometric systems as high AL ("weathering"), accelerating biological aging and chronic disease risk [14, 21, 22, 26, 27].
- **21. Biomarkers & Associations with Physical/Mental Conditions:**
  - Investigated AL biomarkers: systolic/diastolic blood pressure, heart rate, HDL cholesterol, total cholesterol, triglycerides, glucose, creatinine, albumin, white blood cell count, asthma diagnosis, and waist-to-hip ratio, alongside antihypertensive, lipid-modifying, and diabetes medication records [14, 15]. Literature cited in the paper links chronic stress and AL to coronary heart disease, metabolic syndrome, hypertension, diabetes, chronic illness, and premature mortality [22, 26].

### D. Author-Stated Methodological Limitations
1. **Clinical Care Biomarker Ascertainment:** Several AL component biomarkers were obtained from EHRs during routine clinical care rather than standardized research protocols [12, 30].
2. **Absence of Primary Stress Hormones:** Cortisol, DHEA-S, and epinephrine could not be included in the AL algorithm due to limited availability in the EHR [30].
3. **3-Year Biomarker Window:** AL components were measured within a 3-year window, during which biomarkers can naturally fluctuate (though a 2-year window sensitivity analysis yielded similar results) [3, 17, 30].
4. **Survey Completion Selection Bias:** Inclusion required complete PSS, EDS, NSCS, LON, HVS, and NDS data from an optional survey completed by only 29% of *All of Us* participants, who had higher wealth, education, and employment than the overall cohort [3, 30].
5. **Cross-Sectional Design & Subgroup Sample Sizes:** The cross-sectional design limits causal inference, and limited sample sizes of Hispanic and non-Hispanic Black participants prevented evaluation of heterogeneity by race and ethnicity [1, 10].

### E. Items Not Covered in This Source
`1, 2, 3, 4, 6, 8, 9, 10, 12, 16, 18`
