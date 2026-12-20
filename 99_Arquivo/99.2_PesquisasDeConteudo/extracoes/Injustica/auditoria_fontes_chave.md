---
tipo: auditoria_pos_extracao
emocao: Injustiça
slug: Injustica
fontes_auditadas: 4
auditado_em: 07/12/2026 13:11
---

# Injustiça — Auditoria Cirúrgica de Fontes-Chave

## Ref (9) — Schwartz (2017)
- **UUID:** `8ac56194-5a29-4b99-9408-8e0807f9cbc4`
- **Categoria de risco:** `causalidade_simples`
- **Fonte no manifesto:** Long-term physical health consequences of perceived inequality- Results from a twin comparison design.pdf
- **Afirmação no relatório:** O relatório afirma na Seção 7.2 que este estudo de comparação entre gêmeos (N = 290) 'prova' ('proving') que a desigualdade percebida recente prediz maior carga alostática de 24 biomarcadores independente de genética/ambiente familiar (9), e na Seção 5.1 lista HbA1c, glicemia de jejum, HOMA-IR, colesterol HDL/LDL, triglicerídeos e circunferência da cintura como elevados pela desigualdade percebida em gêmeos (9).
- **Pergunta:** 1) O desenho da análise entre desigualdade percebida na Onda II e carga alostática em gêmeos é transversal ou longitudinal, e o artigo realmente permite afirmar causalidade ('proving') ou apenas associação intra-par após controle genético/familiar? 2) Quais biomarcadores específicos compõem o índice de 24 biomarcadores neste estudo (por exemplo, HbA1c, glicemia de jejum, HOMA-IR, HDL/LDL, triglicerídeos e circunferência da cintura constam todos no artigo ou alguns vêm de outra fonte)?

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho

* **Amostra e espécie:** Humanos adultos da coorte americana *Midlife Development in the United States* (MIDUS), restritos à subamostra de gêmeos do mesmo sexo participantes do *Biomarker Project* na Onda II: **N = 290 indivíduos (145 pares)**, sendo **164 monozigóticos (82 pares)** e **126 dizigóticos (63 pares)**, com idade média de 57,06 anos, 96,21% caucasianos e 60,69% mulheres [1-4].
* **Desenho (transversal vs. longitudinal) e causalidade:**
  * A análise principal entre **desigualdade percebida na Onda II e carga alostática (AL)** tem desenho **transversal (contemporâneo)**, pois tanto a entrevista da Onda II quanto a coleta de biomarcadores ocorreram no MIDUS II (2004 a 2006) [1, 5-7].
  * Embora o estudo possua uma medida anterior na Onda I (1995 a 1996), o autor declara explicitamente que não foi possível estimar modelos longitudinais mais sofisticados (pois o MIDUS III não coletou biomarcadores) e que a ordem temporal não pode ser estabelecida de forma efetiva [1, 7].
  * **Não há prova causal ("proving")**: os modelos de comparação de gêmeos (regressão de efeitos fixos com equações de estimação generalizadas, GEE) testam apenas **associação intra-par (within-family)** após controle para confundidores genéticos/familiares latentes e nove covariáveis observadas (exercício, tabagismo, álcool, *fast food*, dificuldade financeira, escolaridade, idade, sexo e raça) [3, 8-12]. O autor conclui que os achados não fornecem evidência inequívoca [13].
* **Variáveis e resultados numéricos exatos (significativos vs. não significativos):**
  * **Desigualdade na Onda II (efeito significativo):** associada positivamente à AL na regressão multivariada basal (\\(b = 0,14, SE = 0,05, p = 0,005\\)), no efeito entre famílias (\\(b = 0,21, SE = 0,08, p < 0,009\\)) e no **efeito intra-par** (\\(b = 0,19, SE = 0,09, p = 0,027\\)) [12, 14-16].
  * **Desigualdade na Onda I (efeito não significativo):** sem associação estatisticamente significativa na regressão basal (\\(b = 0,08, SE = 0,05, p = 0,119\\)), entre famílias (\\(b = 0,12, SE = 0,08, p = 0,146\\)) ou **intra-par** (\\(b = 0,10, SE = 0,09, p = 0,220\\)) [14-17].
  * **Desigualdade ao longo da vida / *Lifetime* (média das Ondas I e II):** significativa na regressão basal (\\(b = 0,14, SE = 0,05, p = 0,007\\)) e entre famílias (\\(b = 0,18, SE = 0,07, p = 0,017\\)), mas **não significativa no efeito intra-par** (\\(b = 0,17, SE = 0,09, p = 0,055\\)) [12, 14-16].
  * **Sistemas isolados (análise de sensibilidade):** modelos intra-par testando cada um dos 7 escores de sistema separadamente não revelaram padrão consistente de associações significativas [18].
* **Composição exata do índice de 24 biomarcadores (7 sistemas fisiológicos) [5, 19-21]:**
  * **Sistema Cardiovascular (3):** frequência cardíaca em repouso (bpm), pressão arterial sistólica (mmHg) e pressão de pulso (mmHg) [19].
  * **Metabolismo da Glicose (3):** hemoglobina A1c (**HbA1c %**), glicose sanguínea (**Blood Glucose mg/dL**, obtida de coleta sanguínea em jejum) e resistência à insulina (**HOMA-IR**) [1, 19].
  * **Metabolismo Lipídico (5):** índice de massa corporal (BMI), **razão cintura-quadril** (*Waist to Hip Ratio*), colesterol **LDL** (mg/dL), colesterol **HDL** (mg/dL) e **triglicerídeos** (mg/dL) [20]. **Circunferência da cintura isolada: NÃO CONSTA NA FONTE.**
  * **Inflamação (5):** proteína C-reativa (mg/L), interleucina-6 (pg/mL), E-selectina (ng/mL), molécula de adesão intracelular-1 (ICAM-1, ng/mL) e fibrinogênio (mg/dL) [20].
  * **Eixo HPA (2):** cortisol urinário (\\(\mu\\)g/g) e sulfato de deidroepiandrosterona (DHEA-S, \\(\mu\\)g/dL) [21].
  * **Sistema Nervoso Simpático (2):** epinefrina urinária (\\(\mu\\)g/g) e norepinefrina urinária (\\(\mu\\)g/g) [21].
  * **Sistema Nervoso Parassimpático (4, transformados em log):** variabilidade da frequência cardíaca de baixa frequência (\\(\text{msec}^2\\)), variabilidade de alta frequência (\\(\text{msec}^2\\)), desvio padrão dos intervalos R-R (msec) e raiz quadrada da média das diferenças sucessivas (RMS) [21, 22].

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão

* **Fundamentação metodológica do desenho de gêmeos para inferência causal:** a afirmação de que modelos de comparação entre irmãos/gêmeos fortalecem a inferência causal ou testam hipóteses quase-causais ao controlar fatores genéticos e familiares latentes apoia-se em citações metodológicas prévias (Lahey & D'Onofrio, 2010; Turkheimer & Harden, 2014; Hamdi et al., 2016) [10, 11, 23].
* **Exigência de três ondas para modelos longitudinais avançados:** a justificativa de que modelos longitudinais mais sofisticados tipicamente requerem três ondas de dados é citada de Nagin (2005) e Singer & Willett (2003) [7].
* **Efeito maior de discriminação recente vs. ao longo da vida e associação com desfechos de saúde:** a comparação com achados prévios sobre discriminação recente e crônica provém da meta-análise de Pascoe & Smart Richman (2009), e as ligações de AL com doenças terciárias provêm de estudos externos (Juster et al., 2010; Mattei et al., 2010; Seeman et al., 2001) [7, 24-26].
* **Protocolo de coleta e cálculo em 4 etapas da AL:** o protocolo de coleta biológica do MIDUS (Love et al., 2010) e o método de quartis de risco para o escore de AL (Brooks et al., 2014; Friedman et al., 2015; Karlamangla et al., 2014) são referenciados de trabalhos anteriores [1, 27].

### (C) VEREDITO PADRONIZADO

* **Pergunta 1 (Desenho transversal e alegação de causalidade / "proving"):** **`Parcial`** — A análise significativa na Onda II é transversal (contemporânea) e estabelece apenas associação intra-par robusta após controle genético/familiar, sem comprovar causalidade ou ordem temporal (a análise longitudinal da Onda I foi não significativa e o autor recusa evidência inequívoca) [7, 12-14, 17].
* **Pergunta 2 (Lista dos 24 biomarcadores):** **`Parcial`** — HbA1c, glicose sanguínea em jejum, HOMA-IR, LDL, HDL e triglicerídeos constam todos no índice de 24 biomarcadores do artigo, mas a circunferência da cintura isolada não consta na fonte (o artigo utiliza razão cintura-quadril e IMC) [1, 19, 20].

---

## Ref (11) — Mattson et al. (2026)
- **UUID:** `861041dc-7387-4c45-ae4d-1be51c77c3cd`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Moral Injury: Appreciating Its Impact and Managing Its Sequelae
- **Afirmação no relatório:** O relatório afirma na Seção 3.5 que eventos adversos na infância e trauma infantil medeiam transtorno de personalidade borderline adulto e TEPT via lesão moral e vergonha (11), e na Seção 4.1 que a lesão moral está associada a atividade alterada da DMN em repouso correlacionada com ruminação (11).
- **Pergunta:** 1) Este artigo é uma revisão narrativa/clínica ou apresenta dados empíricos próprios? 2) A afirmação de que trauma infantil/ACEs se relacionam a transtorno de personalidade borderline e TEPT mediados por lesão moral e vergonha consta na fonte (como citação secundária ou dado próprio) e com essa exata direção de mediação? 3) A associação entre lesão moral, atividade alterada da Default Mode Network (DMN) em repouso e ruminação consta na fonte como achado próprio ou citação secundária?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**

* **Desenho e natureza do artigo (Pergunta 1):** Trata-se de um relato clínico de discussão de caso (*Rounds in the General Hospital*) composto por uma vinheta clínica qualitativa única e uma revisão narrativa/clínica da literatura [1-4].
* **Amostra (*N*) e espécie:** 1 caso clínico humano (Dr A, médica de atenção primária de 50 anos) descrito qualitativamente na vinheta e no desfecho clínico [4, 5].
* **Variáveis, números exatos, direção dos efeitos e causalidade:** NÃO CONSTA NA FONTE qualquer coleta de dados empíricos próprios, variáveis quantitativas medidas pelos autores, testes estatísticos, valores numéricos de efeito ou prova causal [4, 5].
* **Dados empíricos próprios sobre trauma infantil/ACEs e DMN/ruminação (Perguntas 2 e 3):** NÃO CONSTA NA FONTE.

---

**(B) O que é apenas citação secundária de outros autores**

* **1) Natureza da revisão:** Toda a base empírica discutida no artigo provém de citações secundárias da literatura (81 referências) [6-9]. Os próprios autores registram que não há estudos longitudinais empíricos conhecidos por eles demonstrando como lesão moral e TEPT coevoluem [10].
* **2) Trauma infantil, transtorno de personalidade borderline, TEPT, lesão moral e vergonha (Pergunta 2):** Consta como citação secundária de Bekes et al. (2023) [7, 11]. O texto relata que, em um estudo com 240 pacientes psiquiátricos internados (*N* = 240), o impacto do trauma infantil (*childhood trauma*) sobre transtorno de personalidade borderline atual, TEPT e perturbações na auto-organização (descritas como sintomas de TEPT complexo no título da referência 32) foi mediado por lesão moral e vergonha, exatamente nessa direção de mediação [7, 11]. A fonte não informa tamanhos de efeito, *p*-valores, intervalos de confiança ou se o desenho permitiu inferência causal, e não utiliza o termo "ACEs" nessa passagem [11]. O termo *adverse childhood events* aparece apenas em outra citação secundária (Aronson et al., 2025; *N* = 5.245 veteranos pós-11/09), sobre associação com maior crescimento pós-traumático [7, 12].
* **3) Lesão moral, Default Mode Network (DMN) em repouso e ruminação (Pergunta 3):** Consta exclusivamente como citação secundária na seção de tratamentos [9, 13]. Os autores citam Barnes et al. (2019) e Fulton et al. (2025) para afirmar que a lesão moral foi associada a alterações em redes cerebrais ligadas ao processamento autorreferencial, como a *default mode network* (DMN), e citam Terpou et al. (2022) para afirmar que um estudo recente de lesão moral encontrou atividade patológica em regiões-chave da DMN correlacionada com ruminação [9, 13]. A menção a estado de repouso (*resting-state*) não aparece no corpo do texto, constando apenas no título da referência 78 (*"Resting-state neural signatures of moral injury: associations with rumination"*) [9, 13]. A fonte não reporta *N*, métricas estatísticas ou prova causal para esses estudos [13].

---

**(C) VEREDITO PADRONIZADO**

* **Pergunta 1 (Revisão narrativa/clínica vs. dados empíricos próprios):** `Confirmado` — O artigo é um relato clínico de discussão de caso com vinheta qualitativa única (*N* = 1) e revisão narrativa da literatura, sem dados empíricos ou análises quantitativas próprias [2-5].
* **Pergunta 2 (Trauma infantil/ACEs → borderline e TEPT mediados por lesão moral e vergonha):** `Citação secundária` — A mediação exata (trauma infantil → lesão moral e vergonha → transtorno de personalidade borderline, TEPT e perturbações na auto-organização) consta apenas como citação secundária de Bekes et al. (2023, *N* = 240), sem uso do termo ACEs nessa passagem e sem relato de números de efeito [7, 11].
* **Pergunta 3 (Lesão moral, DMN em repouso e ruminação):** `Citação secundária` — A associação entre lesão moral, atividade alterada da DMN e ruminação consta exclusivamente como citação secundária na discussão (referências 77–79), com o termo *resting-state* restrito ao título da referência 78 e sem estatísticas ou prova causal [9, 13].

---
🔍 Posso auditar outra fonte selecionada do caderno usando os mesmos critérios para verificar se os estudos primários citados trazem os valores estatísticos completos e o desenho original.

---

## Ref (14) — Sullivan et al. (2023)
- **UUID:** `b4faaddb-8e2e-48f9-a0dd-95e9247a006b`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Perceived Injustice as a Determinant of the Severity of Post-traumatic Stress Symptoms Following Occupational Injury - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 1.4 que injustiça percebida e sintomas de estresse pós-traumático (PTSS) exibem efeitos cross-lagged bidirecionais e mutuamente mantenedores ao longo de 3–6 meses (14), e nas Seções 5.1 e 6.1 que a injustiça percebida está associada a / impulsiona ('drives') tensão muscular (14).
- **Pergunta:** 1) O estudo mediu empiricamente 'tensão muscular' (muscle tension) nos participantes ou essa informação é citação secundária / não consta no artigo? 2) O modelo cross-lagged longitudinal ao longo de 3–6 meses realmente encontrou efeitos bidirecionais (ambas as direções significativas) entre injustiça percebida e PTSS, ou o efeito foi unidirecional? Indique exatamente o que foi medido vs. citado.

### (A) O que os autores MEDIRAM e TESTARAM empiricamente

* **Desenho e temporalidade:** Estudo de coorte prospectivo observacional (seguindo diretrizes STROBE) com três coletas online (REDCap) separadas por intervalos de **3 semanas**, totalizando **6 semanas** de acompanhamento (e não 3 a 6 meses) [1-3]. O critério de inclusão exigia lesão ocupacional ocorrida dentro de até 3 meses antes do recrutamento (média de afastamento na linha de base: 7,20 semanas; variação de 4 a 12 semanas) [4, 5].
* **Amostra:** \\(N = 187\\) trabalhadores humanos (92 homens e 95 mulheres; idade média de 36,71 anos, variação de 18 a 61 anos) afastados por lesão musculoesquelética (entorse, distensão ou queda; costas/pescoço) [4-6].
* **Variáveis medidas (exclusivamente por autorrelato):**
  * Sintomas de estresse pós-traumático (PTSS) via *Post-Traumatic Stress Checklist* (PCL, escore 17–85) [7].
  * Injustiça percebida via *Injustice Experiences Questionnaire* (IEQ, escore 0–48) [8, 9].
  * Intensidade da dor via *Numerical Rating Scale* (NRS, 0–10) [8].
  * Número de locais de dor [10].
  * Catastrofização da dor via *Pain Catastrophizing Scale* (PCS, escore 0–52) [9, 10].
  * Incapacidade via *Pain Disability Index* (PDI, escore 0–70) [6, 9].
  * **Tensão muscular (*muscle tension*):** NÃO CONSTA NA FONTE como variável medida empiricamente (nenhuma medida fisiológica ou eletromiográfica foi coletada) [6-8, 10].
* **Resultados transversais (linha de base):**
  * Correlações positivas significativas com PCL: IEQ (\\(r = 0,62, p < 0,01\\)), PCS (\\(r = 0,59, p < 0,01\\)), PDI (\\(r = 0,33, p < 0,01\\)), NRS (\\(r = 0,28, p < 0,01\\)) e número de locais de dor (\\(r = 0,26, p < 0,01\\)) [11, 12].
  * Regressão hierárquica predizendo PCL: IEQ entrou na etapa final e acrescentou variância significativa (\\(R^2\text{ change} = 0,06, F(1, 179) = 21,4, p = 0,002\\) no texto / \\(p = 0,001\\) na Tabela 3) [12, 13]. Na equação final, foram preditores únicos significativos: IEQ (\\(\beta = 0,36, p < 0,01\\)), PCS (\\(\beta = 0,31, p < 0,01\\)) e NRS (\\(\beta = 0,12, p < 0,05\\)); foram não significativos: idade (\\(\beta = -0,02\\)), sexo (\\(\beta = -0,08\\)), semanas desde a lesão (\\(\beta = -0,02\\)) e número de locais de dor (\\(\beta = 0,09\\)) [12, 13].
* **Resultados longitudinais (*cross-lagged* em 6 semanas):**
  * Efeito de mudança precoce em injustiça (\\(\Delta\text{IEQ}_{1\text{–}2}\\)) sobre mudança tardia em PTSS (\\(\Delta\text{PCL}_{2\text{–}3}\\)), controlando para \\(\Delta\text{PCL}_{1\text{–}2}\\) (\\(\beta = -0,27, p < 0,01\\)), \\(\Delta\text{IEQ}_{2\text{–}3}\\) (\\(\beta = 0,29, p < 0,01\\)) e \\(\Delta\text{NRS}_{1\text{–}2}\\) (\\(\beta = 0,04\\), não significativo): **significativo** (\\(\beta = 0,17, u\text{-}\beta = 0,17, R^2\text{ change} = 0,02, F(1, 182) = 5,7, p = 0,02\\)) [14, 15].
  * Efeito de mudança precoce em PTSS (\\(\Delta\text{PCL}_{1\text{–}2}\\)) sobre mudança tardia em injustiça (\\(\Delta\text{IEQ}_{2\text{–}3}\\)), controlando para \\(\Delta\text{IEQ}_{1\text{–}2}\\) (\\(\beta = -0,15, p < 0,05\\)), \\(\Delta\text{PCL}_{2\text{–}3}\\) (\\(\beta = 0,31, p < 0,01\\)) e \\(\Delta\text{NRS}_{1\text{–}2}\\) (\\(\beta = 0,01\\), não significativo): **significativo** (\\(\beta = 0,16, u\text{-}\beta = 0,17, R^2\text{ change} = 0,03, F(1, 182) = 4,4, p = 0,03\\)) [15, 16].
* **Causalidade vs. associação:** **Não houve prova causal**, apenas associação temporal e predição sequencial observacional; os próprios autores ressalvam que fatores de vulnerabilidade compartilhados (como raiva ou depressão) e variáveis contextuais não medidas podem explicar a relação bidirecional [17, 18].

---

### (B) O que é apenas citação secundária na introdução, revisão ou discussão

* **Tensão muscular (*muscle tension*):** Aparece exclusivamente em uma frase da Discussão como hipótese teórica atribuída a outro trabalho (Sullivan, 2020, ref. 77), sugerindo que percepções de injustiça poderiam desencadear uma cascata de reações cognitivas (ruminação), emocionais (raiva), comportamentais (comportamento de dor) e físicas (tensão muscular) que dificultam a recuperação [19, 20].
* **Mecanismos explicativos da bidirecionalidade:** Na Discussão, a ideia de que a ruminação ligada à injustiça acentua o impacto emocional e de que o sofrimento ligado ao PTSS evoca avaliações de injustiça, bem como o possível papel de raiva ou depressão como fatores compartilhados, é apresentada com base em literatura secundária citada [17, 21].

---

### (C) VEREDITO PADRONIZADO

* **Pergunta 1 (Medição empírica de "tensão muscular"):** `Citação secundária`
  **Justificativa:** O artigo não mediu tensão muscular nos participantes, mencionando o termo apenas uma vez na Discussão por meio de citação secundária a Sullivan (2020) [6-8, 10, 19, 20].
* **Pergunta 2 (Efeitos bidirecionais no modelo *cross-lagged* ao longo de 3–6 meses):** `Parcial`
  **Justificativa:** O modelo *cross-lagged* de fato encontrou efeitos bidirecionais estatisticamente significativos entre mudanças na injustiça percebida e nos PTSS, mas o acompanhamento longitudinal durou apenas 6 semanas (em intervalos de 3 semanas), e não 3 a 6 meses [1, 2, 14, 15]

---

## Ref (15) — Wolter & Kleinmann (2025)
- **UUID:** `2306ca62-cce2-436e-ae8b-728e34a1cbde`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Perceived injustice in patients with chronic pain - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 3.1 que na dor crônica a injustiça percebida impulsiona ('drives') comportamentos protetivos de dor (evitar carga física para prevenir mais dano) em vez de expressões comunicativas de dor (15), e na Seção 3.5 que trauma infantil, negligência parental e perda parental na infância (CID-10 Z61) predizem significativamente injustiça percebida elevada na idade adulta (15).
- **Pergunta:** 1) O achado de que a injustiça percebida está associada a comportamentos protetivos de dor em vez de expressões comunicativas de dor é um dado empírico medido neste estudo de 2025 ou é uma citação secundária de outro trabalho (e o desenho permite o verbo causal 'drives')? 2) A relação entre trauma infantil, negligência parental e perda parental (CID-10 Z61) e escores elevados no IEQ foi medida empiricamente nesta coorte de Wolter & Kleinmann (2025) ou é citação secundária?

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho

* **Desenho e prova causal:** Análise retrospectiva transversal baseada em revisão de prontuários e questionários preenchidos durante avaliação interdisciplinar da dor entre 01/10/2020 e 31/12/2020 [1-3]. O estudo testou apenas associações e diferenças entre grupos (correlações de Pearson/Spearman, teste t não pareado, Mann-Whitney e ANOVA de uma via/Kruskal-Wallis), sem manipulação experimental ou seguimento longitudinal, não havendo prova causal [3, 4].
* **Amostra (N):** Humanos adultos com dor crônica de um centro terciário de dor na Alemanha; de 191 pacientes elegíveis, 164 (86%) completaram o *Injustice Experience Questionnaire* (IEQ), sendo 67 homens e 97 mulheres, com idade média de 50,3 anos (DP 14,2) [1, 2, 5, 6].
* **Variáveis medidas:** Injustiça percebida (IEQ total e subescalas *blame* e *severity*), intensidade da dor (NRS), localização da dor, incapacidade relacionada à dor (PDI abreviado), depressão, ansiedade e estresse (DASS), qualidade de vida habitual (FW 7), diagnósticos clínicos (CID-10: F45.41, depressão, ansiedade, transtorno de somatização, distúrbio do sono), fatores psicossociais (códigos Z da CID-10: família Z63, trabalho Z56, biografia Z61, finanças Z59) e variáveis sociodemográficas [6-9].
* **Comportamentos protetivos vs. expressões comunicativas de dor:** NÃO CONSTA NA FONTE como dado empírico medido neste estudo de 2025. Os autores mediram apenas o diagnóstico codificado de transtorno de somatização (\\(n = 7\\) com vs. \\(n = 157\\) sem), relatando no texto que o IEQ não se correlacionou a esse transtorno e usando isso apenas como conjectura cautelosa na discussão [6, 10].
* **Trauma infantil, negligência parental e perda parental (CID-10 Z61):** Medidos empiricamente de forma agregada sob a categoria única de diagnóstico psicossocial biográfico (CID-10 Z61), presente em \\(n = 37\\) pacientes e ausente em \\(n = 127\\) [9, 11]. Os escores no grupo Z61 foram significativamente maiores no IEQ total (mediana 29,0, IIQ: 21,0 a 35,5 vs. 23,0, IIQ: 16,0 a 29,0; \\(p = 0,002\\)), na subescala *blame* (11,0 vs. 8,0; \\(p = 0,003\\)) e na subescala *severity* (16,0 vs. 15,0; \\(p = 0,020\\)) [12]. Não houve análise separada para trauma, negligência ou perda parental isoladamente [9, 12].
* **Demais efeitos significativos vs. não significativos:** O IEQ total correlacionou-se positivamente com DASS Depressão (\\(r = 0,6125, p < 0,001\\)), Ansiedade (\\(r = 0,5033, p < 0,001\\)), Estresse (\\(r = 0,4981, p < 0,001\\)) e DASS Total (\\(r = 0,6189, p < 0,001\\)), e negativamente com FW 7 (\\(r = -0,2927, p < 0,0001\\)), sendo também maior em pacientes com F45.41 (\\(p < 0,001\\)), depressão codificada (\\(p < 0,001\\)), licença médica (\\(p = 0,010\\)), pedido de pensão (\\(p = 0,022\\)) e menor escolaridade (\\(p = 0,014\\)) [12-14]. Não houve associação significativa com idade (\\(p = 0,842\\)), sexo (\\(p = 0,901\\)), localização da dor (\\(p = 0,562\\)), NRS total (\\(p = 0,146\\)), PDI (\\(p = 0,149\\)) ou códigos Z de família (\\(p = 0,083\\)), trabalho (\\(p = 0,362\\)) e finanças (\\(p = 0,644\\)) [12, 13, 15-17].

---

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão

* **Comportamento protetivo vs. comunicativo de dor:** A distinção entre comportamento protetivo e comunicativo de dor e o achado de que o IEQ se correlaciona apenas ao comportamento protetivo (e não ao comunicativo) são citações secundárias do estudo de Sullivan et al. (2009) em pacientes com lesão por chicote (*whiplash*), trazidas na Discussão [18, 19]. Mesmo nessa citação, Wolter e Kleinmann (2025) descrevem uma associação/correlação ("examined the association", "IEQ correlated only to protective"), e não causalidade ("drives") [18].
* **Trauma infantil e negligência como precursores de dor crônica e mediação pela injustiça:** Na Discussão, o impacto do trauma infantil na dor crônica (Maatta et al., 2019; Kascakova et al., 2020; Johnson et al., 2020) e o achado de que a injustiça percebida medeia a relação entre negligência infantil percebida e funcionalidade (Ziadni et al., 2021) são citações secundárias usadas para contextualizar os resultados do código Z61 [20, 21].

---

### (C) VEREDITO PADRONIZADO para a afirmação auditada

* **Pergunta 1 (comportamentos protetivos vs. expressões comunicativas e verbo causal "drives"):** `Citação secundária`
  **Justificativa:** A associação entre IEQ e comportamentos protetivos de dor (em vez de comunicativos) não foi medida no estudo de 2025, sendo apenas citada de Sullivan et al. (2009) na discussão, e nenhum dos dois trabalhos autoriza o verbo causal "drives" por se tratarem de análises correlacionais e, no caso de Wolter e Kleinmann (2025), retrospectivas e transversais [3, 4, 18].

* **Pergunta 2 (relação entre trauma infantil, negligência parental e perda parental sob CID-10 Z61 e escores no IEQ):** `Confirmado`
  **Justificativa:** A associação entre a categoria biográfica agregada CID-10 Z61 (que engloba trauma infantil, negligência parental e perda parental na infância) e escores significativamente mais altos no IEQ total e nas subescalas *blame* e *severity* foi medida empiricamente por comparação de grupos na coorte de 2025 (\\(n = 37\\) vs. \\(n = 127\\)), embora sem desagregação dos três fatores individuais e sem prova causal [3, 9, 11, 12].

---
