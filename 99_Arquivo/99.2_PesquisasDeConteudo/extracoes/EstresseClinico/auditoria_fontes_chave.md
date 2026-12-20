---
tipo: auditoria_pos_extracao
emocao: Estresse Clínico
slug: EstresseClinico
fontes_auditadas: 4
auditado_em: 07/12/2026 13:52
---

# Estresse Clínico — Auditoria Cirúrgica de Fontes-Chave

## Ref (5) — Konlan et al. (2022)
- **UUID:** `dd222204-c8a8-4b2e-a513-16dc690a3e89`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Burnout and allostatic load among health workers engaged in human resourced-constrained hospitals in Accra, Ghana - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 7.2 que há forte evidência ligando estresse laboral crônico e burnout à carga alostática, citando 'AOR = 17.59 in N = 1,264 health workers (5)'.
- **Pergunta:** O relatório afirma que o estudo encontrou AOR = 17.59 em N = 1,264 profissionais de saúde ligando burnout à carga alostática. Esse número (AOR = 17.59) e o N = 1,264 constam exatamente como achado empírico próprio do artigo? Qual é a variável exata de exposição e desfecho associada a esse AOR = 17.59 (ex.: burnout alto vs. baixo, subescala específica ou outro preditor)? O delineamento é estritamente transversal?

**(A) O que os autores mediram e testaram empiricamente**

* **Desenho e causalidade:** Estudo observacional **estritamente transversal** (*hospital-based cross-sectional study*) realizado entre março e novembro de 2020 em três hospitais públicos de Acra, Gana (níveis primário, secundário e terciário) [1-4]. Os autores declaram explicitamente que o estudo **não estabelece causalidade**, apenas associações [5, 6].
* **Amostra (*N*):** **1.264 profissionais de saúde** humanos (taxa de resposta de 84,10%; abaixo do cálculo amostral mínimo planejado de 1.366), divididos em **703 clínicos** (55,62%) e **561 não clínicos** (44,38%), com idade média de 40,81 ± 8,33 anos [1, 6-8].
* **Variáveis medidas:**
  * **Exposição (Burnout):** Versão modificada e validada de 22 itens do *Maslach Burnout Inventory Human Services Survey* (MBI-HSS), avaliando Exaustão Emocional (EE, 9 itens), Despersonalização (DP, 5 itens) e Realização Pessoal (PA, 8 itens) [9]. O diagnóstico de burnout global exigiu escores altos em EE e DP e escore baixo em PA [10]. A prevalência de burnout global foi de **20,57%** (*n* = 260), maior em não clínicos (26,74%) do que em clínicos (15,65%; *p* < 0,001; o resumo grafa 15,64%) [11, 12].
  * **Desfecho (Carga alostática elevada / *allostatic overload*):** Índice somado (0 a 11 pontos) a partir de **11 biomarcadores** dicotomizados (0/1) de quatro sistemas — neuroendócrino (cortisol plasmático), cardiovascular (pressão arterial sistólica média, diastólica média e frequência cardíaca), antropométrico (IMC e relação cintura-quadril) e metabólico (HDL, LDL, colesterol total, triglicerídeos e glicemia plasmática de jejum) — dicotomizado pela mediana (≥ 5,5 = carga alostática alta) [13]. A prevalência de carga alostática alta foi de **26,27%** (*n* = 332) [11, 12].
  * **Covariáveis de ajuste na regressão logística multivariável:** Idade, sexo, nível de resiliência (*Brief Resilience Scale*), turno de trabalho habitual e histórico familiar de doenças cardiovasculares [4, 14, 15].
* **Números exatos e direção dos efeitos (desfecho: carga alostática alta):**
  * **Burnout global (variável exata: `Yes` vs. `No` [referência] na Tabela 5 e nos Resultados; no Resumo é descrito textualmente como aumento de uma unidade):** **Associação positiva significativa** — OR bruto = 14,38 (IC 95%: 10,44–19,81; *p* < 0,001) e **AOR = 17,59 (IC 95%: 11,7–26,4; *p* < 0,001)** [11, 16, 17].
  * **Exaustão Emocional (`Low` como referência):** Nível **Alto** apresentou **associação positiva significativa** (AOR = 17,90; IC 95%: 11,57–27,8; *p* < 0,001; no texto corrido o IC é grafado como 11,6–27,8) [16, 17]. Nível **Moderado** foi **não significativo** (AOR = 0,78; IC 95%: 0,47–1,31; *p* = 0,355) [17].
  * **Despersonalização (`Low` como referência):** Nível **Moderado** (AOR = 5,94; IC 95%: 3,34–10,58; *p* < 0,001) e nível **Alto** (AOR = 9,74; IC 95%: 6,90–13,76; *p* < 0,001) apresentaram **associações positivas significativas** [17].
  * **Realização Pessoal (comparação contra ausência de baixa realização pessoal / linha de referência sem rótulo explícito na Tabela 5):** Nível **Baixo** foi **não significativo** no modelo ajustado (AOR = 1,10; IC 95%: 0,74–1,64; *p* = 0,643), apesar de significativo no modelo bruto (OR bruto = 0,67; IC 95%: 0,48–0,94; *p* = 0,021) [15, 16]. Nível **Moderado** apresentou **associação negativa significativa** (AOR = 0,18; IC 95%: 0,12–0,26; *p* < 0,001) [15].

**(B) O que é apenas citação secundária de outros autores**

* A definição conceitual de alostase, carga alostática e seu papel como mediador para doenças crônicas não transmissíveis (DCNTs), atribuída a Sterling e Eyer, McEwen e Gianaros e outros estudos [18-20].
* Os mecanismos fisiopatológicos discutidos para explicar a ligação entre burnout e DCNTs — especificamente disfunção do feedback negativo do eixo hipotálamo-hipófise-adrenal (HPA), hipercortisolemia crônica, perda do efeito protetor do estrogênio em mulheres e adoção de estilos de vida não saudáveis (má alimentação, álcool e tabagismo) — são apresentados na Discussão como argumentos de outros autores, **não testados** como vias causais ou mediadores neste estudo [21, 22].
* Comparações de prevalência de burnout em outros países e regiões (Quênia, China, Arábia Saudita, Nigéria, Índia, Egito e Botsuana) e o debate metodológico sobre pontos de corte do MBI (Maslach e Leiter) [5, 15, 23].

**(C) Veredito padronizado**

**`Confirmado`** — O artigo relata empiricamente em sua própria amostra transversal de *N* = 1.264 profissionais de saúde que o burnout global (`Yes` vs. `No`) está associado à carga alostática alta com AOR = 17,59 (IC 95%: 11,7–26,4; *p* < 0,001), sem inferência causal [1, 5, 16, 17].

---
🔍 Se quiser auditar outro número ou subanálise do relatório em alguma das demais fontes do caderno, é só indicar qual trecho verificar.

---

## Ref (6) — Chmiel & Kurpas (2025)
- **UUID:** `fca76e68-334a-40c2-91e3-1f67e609f84d`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Burnout and the Brain—A Mechanistic Review of Magnetic Resonance Imaging (MRI) Studies - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 4.1 que 'hippocampal volume was unaffected across every burnout MRI study (6)', que o aumento da amígdala foi 'observed exclusively in women, persisting even after 1.5 years of rehabilitation (6)', e na Seção 7.1 que glicocorticoides/glutamato/citocinas induzem 'amygdala hypertrophy/hyperactivity and prefrontal/ACC dendritic shrinkage and gray matter loss (6)'.
- **Pergunta:** O relatório afirma que (1) o volume do hipocampo não foi afetado em NENHUM estudo de MRI de burnout revisado, (2) o aumento da amígdala foi observado exclusivamente em mulheres e persistiu após 1,5 ano de reabilitação, e (3) há encolhimento dendrítico no PFC/ACC e hipertrofia da amígdala. Todas essas três afirmações constam no artigo? No caso de encolhimento dendrítico e mecanismos celulares (glicocorticoides/glutamato/citocinas), isso é achado empírico dos estudos de MRI em humanos com burnout ou citação secundária/hipótese mecanicista baseada em modelos pré-clínicos?

### (A) O que os autores mediram/testaram empiricamente neste trabalho

* **Desenho do estudo:** Trata-se de uma **revisão mecanicista** (guiada por princípios PRISMA adaptados para síntese mecanicista), e não de um experimento primário com coleta própria de neuroimagem [1, 2]. Os autores buscaram estudos clínicos em inglês (janeiro de 2000 a maio de 2025) nas bases PubMed/MEDLINE, ResearchGate, Scopus, Google Scholar e Cochrane Library [3, 4]. De 239 registros iniciais, 170 foram removidos na triagem, 69 passaram por leitura integral (56 excluídos) e 13 foram incluídos, somando-se 4 por busca manual nas referências (**total = 17 estudos clínicos de MRI**) [4].
* **Amostra agregada (estudos humanos revisados):** Aproximadamente **1.365 participantes** humanos (cerca de **880** com burnout/exaustão clinicamente significativos e **470** controles; ~67% mulheres; faixa etária de 20 a 46 anos), avaliados majoritariamente com o *Maslach Burnout Inventory* (MBI) [1, 5, 6].
* **Variáveis, números e direção dos efeitos significativos vs. não significativos:**
  * **MRI Estrutural (8/17 estudos):**
    * **Amígdala:** Aumento de volume (hipertrofia macroscópica) replicado em estudos como [7] (n = 58 vs. 65; bilateral nos núcleos basal, lateral, central e total, apenas em mulheres), [8] (n = 48 vs. 80; aumento apenas em mulheres, com interação diagnóstico × sexo; persistiu no seguimento de 1,5 ano pós-reabilitação com n = 25 vs. 19) e [9] (n = 40 vs. 40; aumento bilateral com predomínio direito) [10-13]. Nenhum dos estudos detectou alteração estrutural da amígdala em homens [11], e o estudo [14] (n = 30 vs. 68) não encontrou alteração amigdaliana [10].
    * **Córtex Pré-Frontal (PFC) e Córtex Cingulado Anterior (ACC):** Redução de massa cinzenta ou espessura cortical em vmPFC bilateral e ínsula esquerda (exaustão emocional) e vmPFC esquerdo/tálamo (despersonalização) em [15] (n = 43); redução em ACC, giro frontal médio bilateral, caudado e putâmen em [14] (n = 30 vs. 68); afinamento de PFC (que se recuperou após 1,5 ano de reabilitação) e STG esquerdo em [8]; afinamento de mPFC em [9] [8, 10]. Em direção oposta, [16] (n = 300 mulheres) encontrou associação positiva fraca entre estresse percebido e espessura do LPFC esquerdo, sem relação com fadiga cognitiva [8, 10, 17].
    * **Estriado (Caudado e Putâmen):** Redução volumétrica em [11] (n = 55), [14] (n = 30 vs. 68), [8] (significativa apenas em homens na linha de base, recuperando-se em 1,5 ano) e [9] (n = 40 vs. 40) [10, 14].
    * **Hipocampo (efeito nulo):** Todos os estudos estruturais que mediram o hipocampo — [7], [15], [14], [8] (linha de base e 1,5 ano), [9] e [18] (n = 20 vs. 16, incluindo subcampos CA1 e CA2/3) — relataram **ausência de diferença significativa** de volume ou densidade de massa cinzenta em comparação aos controles [9, 10, 19]. *(Nota: na Seção 7.3, os autores mencionam que metade dos artigos de burnout não detecta perda de volume hipocampal no contexto da heterogeneidade metodológica geral [20], embora na Seção 3.4.4 afirmem que todo estudo da revisão que o mediu relatou efeito nulo [9]).*
  * **fMRI em tarefa e repouso (9/17 estudos):** Alterações funcionais no DLPFC/MFG (hiperativação em [21, 22] e hipoativação em [23]), escalonamento anormal do dACC sob estresse agudo em [24], menor acoplamento amígdala–mPFC/dlPFC e maior acoplamento amígdala–ínsula/cerebelo em [25], perda longitudinal de conectividade *rich-club* em [26], menor eficiência global em [27] e distorção de gradientes funcionais em [28] [29].
  * **Marcadores neuroendócrinos, imunes e transcriptômicos acoplados à MRI:** 5 estudos coletaram dados endócrinos (cortisol salivar sem diferença de grupo em [24] e [25]; curva diurna de cortisol achatada em [23]; resposta embotada de ACTH ao CRH e **IL-1β elevada** em [18]) [10, 22, 23, 30]; o estudo [28] correlacionou mapas de conectividade com expressão gênica cortical do *Allen Human Brain Atlas* (genes de ritmo circadiano e manutenção sináptica/astrocitária, incluindo liberação de GABA/glutamato) [18, 29, 31].
* **Causalidade vs. associação:** Os autores deixam explícito na Seção 7.1 que predominam desenhos transversais capazes apenas de mostrar **associações/correlações**, afirmando que não é possível determinar se o estresse crônico molda o cérebro ou se traços prévios predispõem ao burnout e que **afirmações causais permanecem tentativas** [32, 33].

---

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão

* **Encolhimento/retração dendrítica e hipertrofia dendrítica celular:**
  * A retração dendrítica em neurônios do **hipocampo e córtex pré-frontal medial (mPFC)** e o crescimento dendrítico/adição de espinhas na amígdala basolateral (BLA) são **citações secundárias de modelos animais** (estresse por restrição, imobilização ou derrota social em roedores; ref. 44) [34].
  * A poda de espinhas dendríticas e o encolhimento de árvores apicais no **vmPFC e giro frontal médio dorsolateral (DLPFC/MFG)** por corticosterona e noradrenalina via canais de potássio dependentes de cálcio/cAMP são apresentados como **citação secundária/mecanismo celular** baseado em modelos de estresse em roedores e revisões de neuroimagem (refs. 81, 82) [35].
  * **Encolhimento dendrítico especificamente no ACC:** **NÃO CONSTA NA FONTE** (o artigo relata redução de massa cinzenta/eficiência nodal no ACC em humanos [7, 10], mas não cita encolhimento dendrítico especificamente nessa região).
* **Mecanismos celulares (glicocorticoides, glutamato e citocinas):**
  * Nos estudos de MRI em humanos com burnout revisados, **não houve medição direta** de remodelamento dendrítico, sinaptogênese ou sinalização sináptica glutamatérgica/GABAérgica in vivo (os autores inclusive apontam na Seção 7.3 a ausência de espectroscopia por ressonância magnética [MRS] para medir glutamato) [17].
  * As explicações envolvendo ativação de receptores de glicocorticoides na amígdala aumentando CRF, elevação do drive glutamatérgico, queda do tônus GABAérgico, ativação microglial e citocinas pró-inflamatórias (como IL-6 e TNF-α) comprometendo a barreira hematoencefálica e a regulação glial de glutamato são **citações secundárias e hipóteses mecanicistas** baseadas em modelos pré-clínicos e revisões de estresse/depressão (ex.: refs. 44, 45, 59, 63, 81, 82, 94–97, 160) [34-39].

---

### (C) VEREDITO PADRONIZADO

**`Parcial`** — A revisão confirma o achado nulo de volume hipocampal nos estudos de MRI de burnout que o mediram, a persistência do aumento da amígdala após 1,5 ano de reabilitação e sua detecção exclusiva em amostras/subgrupos femininos (embora o resumo e a conclusão usem o termo "predominantemente em mulheres"), mas o encolhimento dendrítico (não citado para o ACC e não mensurável diretamente por MRI) e os mecanismos celulares de glicocorticoides, glutamato e citocinas são hipóteses mecanicistas e citações secundárias de modelos pré-clínicos, e não achados empíricos da MRI em humanos com burnout [1, 9, 11, 34, 35, 40].

---

**Fontes consultadas nesta rodada:**
* Burnout and the Brain—A Mechanistic Review of Magnetic Resonance Imaging (MRI) Studies - PMC

---

## Ref (10) — Coelho et al. (2023)
- **UUID:** `38b234a9-6ad4-4fa8-92a1-5aaef58e8739`
- **Categoria de risco:** `causalidade_simples`
- **Fonte no manifesto:** Emotional Exhaustion, a Proxy for Burnout, Is Associated with Sleep Health in French Healthcare Workers without Anxiety or Depressive Symptoms: A Cross-Sectional Study - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 5.1 que 'Poor sleep health (RU-SATED) is strongly associated with emotional exhaustion even in healthcare workers without anxiety or depression (adjusted OR = 2.50 for good sleep health protecting against EE) (10)' e na Seção 7.2 classifica como 'Strong evidence' o 'protective effect of good sleep health against emotional exhaustion (10)'.
- **Pergunta:** O relatório afirma 'adjusted OR = 2.50 for good sleep health protecting against EE' e fala em 'protective effect' com 'Strong evidence'. No artigo, o adjusted OR = 2.50 refere-se a boa saúde do sono protegendo contra exaustão emocional ou a má saúde do sono aumentando a chance de exaustão emocional (ou vice-versa)? Além disso, o estudo é estritamente transversal (sem teste longitudinal ou de intervenção que sustente efeito protetor causal)?

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho

* **Desenho:** Estudo observacional **transversal** (*cross-sectional*) por questionário online, conduzido entre junho e outubro de 2020 (após o primeiro *lockdown* da COVID-19 na França, de 17 de março a 11 de maio de 2020), sem acompanhamento longitudinal nem grupo de intervenção [1-3].
* **Espécie e Amostra (\\(N\\)):** Humanos — **1.069 profissionais de saúde** (*healthcare workers*, HCWs) do Hospital Universitário de Bordeaux, França (taxa de resposta de 13,0% dos 8.211 elegíveis; idade média de \\(39,2 \pm 11,3\\) anos; 900 [84,2%] mulheres; 866 [81,0%] enfermeiros e 203 [19,0%] médicos) [3-5].
* **Variáveis medidas:**
  * *Variável explicativa principal:* Saúde do sono pela escala francesa **RU-SATED v2.0** (escore de 0 a 12; dicotomizado na mediana em boa saúde do sono \\(> 8\\)), abrangendo 6 dimensões (*Regularity, Satisfaction, Alertness, Timing, Efficiency, Duration*) [1, 6].
  * *Variável dependente:* **Ausência de exaustão emocional (EE)** (usada como *proxy* de burnout geral), medida pelo item único do *Maslach Burnout Inventory* ("*I feel burned out from my work*"; presença definida como frequência \\(\ge\\) "uma vez por semana") [7, 8].
  * *Estratificação e covariáveis:* Sintomas de ansiedade e depressão (PHQ-4, ponto de corte \\(\ge 3\\)), idade, sexo, categoria profissional, status socioeconômico percebido, esquema de trabalho (fixo ou em turnos), trabalho noturno, teletrabalho, atuação em unidade COVID-19 e saúde autopercebida [3, 8-10].
* **Números exatos e direção dos efeitos (modelo modelou boa saúde do sono \\(\rightarrow\\) ausência de EE, com OR \\(> 1\\) para facilitar a interpretação) [8]:**
  * *Prevalências:* 474 (44,3%) apresentaram boa saúde do sono (média RU-SATED \\(7,9 \pm 2,4\\)) e 143 (13,4%) relataram EE (38 [8,0%] entre os com boa saúde do sono vs. 105 [17,6%] entre os com má saúde do sono) [1, 5, 11, 12].
  * *Efeitos significativos:*
    * Boa saúde do sono associou-se a menor chance de EE (isto é, maior chance de ausência de EE) na análise bruta (\\(\text{OR} = 2,46\\) [IC 95%: \\(1,66\text{–}3,64\\)], \\(p < 0,001\\)) e na análise **ajustada** (**\\(\text{OR} = 2,50\\)** [IC 95%: \\(1,61\text{–}3,88\\)], \\(p < 0,001\\)) [12].
    * Na análise de sensibilidade contínua, o escore RU-SATED correlacionou-se inversamente com a EE (\\(\beta = -0,12\\) [\\(-0,16; -0,08\\)], \\(p < 0,001\\)) [12].
    * Nas análises estratificadas ajustadas, a associação manteve-se significativa em profissionais **sem** sintomas de ansiedade (\\(n = 685\\); \\(\text{OR} = 2,66\\) [\\(1,20\text{–}5,89\\)], \\(p = 0,014\\)) e **sem** sintomas depressivos (\\(n = 902\\); \\(\text{OR} = 2,56\\) [\\(1,47\text{–}4,46\\)], \\(p < 0,001\\)), bem como ao incluir ansiedade, depressão e seu termo de interação como covariáveis (\\(\text{OR} = 2,35\\) [\\(1,10\text{–}5,04\\)], \\(p = 0,028\\)) [13].
    * Entre as dimensões individuais (ajustadas), apenas **Satisfação** (menor chance de EE em \\(\sim 2\text{x}\\) para *às vezes* e \\(\ge 5\text{x}\\) para *geralmente/sempre* satisfeitos) e **Alerta** (menor chance de EE em \\(\sim 2\text{x}\\) para *geralmente/sempre* alertas) foram significativas na amostra total; em análise *post hoc*, **Regularidade** associou-se a burnout entre trabalhadores noturnos (\\(n = 199\\)) [14-16].
    * Sexo masculino, categoria de enfermeiro (vs. médico) e status socioeconômico confortável (vs. difícil) tiveram menor chance de EE no modelo ajustado [12].
  * *Efeitos não significativos:*
    * Associação não significativa nos subgrupos **com** sintomas de ansiedade (\\(n = 384\\); \\(\text{OR} = 1,52\\) [\\(0,83\text{–}2,77\\)], \\(p = 0,166\\)) e **com** sintomas depressivos (\\(n = 167\\); \\(\text{OR} = 1,24\\) [\\(0,50\text{–}3,12\\)], \\(p = 0,641\\)) [13].
    * Trabalho em turnos e trabalho noturno nos modelos multivariados para EE, além das outras quatro dimensões do RU-SATED (*Regularity, Timing, Efficiency, Duration*) na análise ajustada principal [12, 14].
* **Causalidade vs. Associação:** Houve **apenas associação transversal**; os autores afirmam explicitamente que nenhuma inferência causal pode ser feita devido ao desenho transversal e que estudos longitudinais são necessários [1, 17, 18].
* **Termos e testes específicos auditados:**
  * Uso das expressões literais *"protective effect"* e *"Strong evidence"*: **NÃO CONSTA NA FONTE**.
  * Teste longitudinal ou de intervenção neste estudo: **NÃO CONSTA NA FONTE**.

---

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão

* Definição tridimensional de burnout (Maslach et al., 1996) e sua associação com mortalidade, morbidade cardiometabólica, depressão, suicídio e comprometimento cognitivo [19].
* Prevalências globais de burnout em médicos (6,0%) e enfermeiros (11,2%) e aumento de exaustão, insônia, ansiedade e depressão durante a pandemia de COVID-19 [19, 20].
* Arcabouço teórico da saúde do sono como dimensão positiva e modificável (Buysse, 2014), validações da escala RU-SATED/SATED e associações prévias com risco cardiometabólico, acidentes automobilísticos, mortalidade em homens e depressão incidente em mulheres [16, 20, 21].
* Resultados prévios sobre interação entre sono, saúde mental e EE em bombeiros (\\(n = 6.307\\)) ou variabilidade da frequência cardíaca em adultos (\\(n = 84\\)) [20].
* Modelo demanda-controle (Karasek) e eficácia variável de intervenções comportamentais no sono conforme a dimensão-alvo (Albakri et al., 2021) [16, 21].

---

### (C) VEREDITO PADRONIZADO

**Parcial** — O artigo confirma o \\(\text{OR ajustado} = 2,50\\) (\\(1,61\text{–}3,88\\)) para a associação entre boa saúde do sono e a ausência de exaustão emocional (menor chance de EE, e não má saúde do sono aumentando a EE), porém trata-se de estudo estritamente transversal que proíbe inferência causal e não emprega os termos *"protective effect"* nem *"Strong evidence"* [8, 12, 17].

---

🔍 Posso auditar outra referência do relatório usando o mesmo protocolo se você quiser verificar os demais números ou afirmações.

---

## Ref (21) — Khammissa et al. (2022)
- **UUID:** `f70178a4-dde4-4121-881e-b3d96b614bed`
- **Categoria de risco:** `translacao_preclinica`
- **Fonte no manifesto:** khammissa-et-al-2022-burnout-phenomenon-neurophysiological-factors-clinical-features-and-aspects-of-management.pdf
- **Afirmação no relatório:** O relatório cita (21) na Seção 4.1 para redução de arborização dendrítica, densidade de espinhos e densidade sináptica no PFC/ACC no burnout clínico, na Seção 4.2 para redução de ligação ao receptor 5-HT1A em estruturas límbicas/hipocampo/ACC, e na nota da Seção 4.2 para mindfulness e compaixão associados a mudanças estruturais/funcionais positivas no PFC, amígdala e hipocampo.
- **Pergunta:** O relatório atribui à fonte (21) achados de redução de arborização dendrítica/espinhos/sinapses no PFC/ACC no burnout clínico, redução de ligação 5-HT1A no hipocampo/ACC e mudanças estruturais/funcionais por mindfulness/compaixão. Na revisão (21), esses dados vêm de estudos empíricos em humanos com burnout (quais métodos, ex. PET/MRI) ou são citações secundárias de modelos animais/roedores de estresse crônico extrapolados para burnout?

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho
* **Desenho:** Revisão narrativa (*narrative review*) de artigos previamente publicados; os autores explicitam que não realizaram revisão sistemática nem metanálise [1-3].
* **Espécie/Amostra (N):** Nenhum participante humano ou animal foi envolvido no estudo [2].
* **Variáveis, números exatos, direção dos efeitos e causalidade:** NÃO CONSTA NA FONTE — por ser uma revisão narrativa sem coleta ou análise de dados primários, os autores não mediram variáveis, não testaram hipóteses empiricamente e não produziram prova causal nem associação estatística própria [2, 3].

---

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão
* **Redução de arborização dendrítica, espinhos dendríticos e densidade sináptica no PFC/ACC:** Apresentada apenas como citação secundária (referências 8, 41, 47 e 48), afirmando que o *burnout* clínico persistente está associado à redução do volume de substância cinzenta no córtex cingulado anterior (ACC) e no córtex pré-frontal dorsolateral (além de caudado e putâmen), com redução da arborização dendrítica, do número de espinhos dendríticos e da densidade sináptica [4].
* **Redução da ligação ao receptor 5-HT1A no hipocampo e ACC:** Apresentada apenas como citação secundária (referência 49), associando o *burnout* persistente à redução na ligação do receptor 5-HT1A em estruturas límbicas, hipocampo e ACC, além de disfunção regulatória entre amígdala, ACC e córtex pré-frontal medial [4, 5].
* **Mudanças estruturais e funcionais por *mindfulness* (e não por compaixão):** Apresentadas apenas como citação secundária (referências 57 e 59), associando a melhora da regulação emocional, atencional e comportamental induzida por *mindfulness* a mudanças estruturais e funcionais positivas no córtex pré-frontal, amígdala e hipocampo [6]. Sobre **compaixão**, o texto cita apenas (referências 57 e 58) que a reavaliação cognitiva via *mindfulness* permite encontrar senso de significado, compaixão e autoidentidade diante de experiências adversas, sem atribuir alterações cerebrais estruturais/funcionais a uma intervenção de compaixão [7].
* **Métodos (ex.: PET/MRI) e espécie/modelo (humanos com *burnout* vs. modelos animais/roedores de estresse crônico) dos estudos citados:** NÃO CONSTA NA FONTE. O texto da revisão não descreve os métodos de neuroimagem (como PET ou MRI) nem especifica se os achados citados (referências 8, 41, 47, 48, 49, 57 e 59) provêm de estudos em humanos com *burnout* ou de modelos animais/roedores de estresse crônico extrapolados para *burnout* [4-6].

---

### (C) VEREDITO PADRONIZADO
`Citação secundária` — Khammissa et al. (2022) é uma revisão narrativa sem dados empíricos próprios [2, 3] que reproduz os achados neurobiológicos e de *mindfulness* exclusivamente por citações secundárias, sem especificar os métodos (PET/MRI) ou modelos (humanos vs. roedores) dos estudos originais e sem atribuir mudanças estruturais/funcionais à compaixão [4, 5, 7]

---
