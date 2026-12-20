---
tipo: auditoria_pos_extracao
emocao: Tristeza
slug: Tristeza
fontes_auditadas: 19
auditado_em: 07/12/2026 13:01
---

# Tristeza — Auditoria Cirúrgica de Fontes-Chave

## Ref (2) — Osei et al. (2024)
- **UUID:** `fcf5aefd-61ad-43ca-a38c-bc5f36d5dce6`
- **Categoria de risco:** `causalidade_simples`
- **Fonte no manifesto:** Allostatic Load and Metabolic Syndrome in Depressed Patients: A Cross-Sectional Analysis - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 5.2 (e na Introdução) que, ao longo de duração prolongada ou sobrecarga metabólica, o aumento da sensibilidade de feedback negativo e a exaustão adrenal produzem hipocortisolismo/reatividade embotada — evidenciado por cortisol sérico matinal significativamente menor em pacientes deprimidos MetS+ vs. MetS− (340,90 vs. 410,13 nmol/l) e epinefrina plasmática menor (124,95 vs. 185,67 pg/ml) (2).
- **Pergunta:** O relatório usa os achados deste estudo (cortisol matinal e epinefrina plasmática menores em pacientes deprimidos MetS+ vs. MetS−) para sustentar que a sobrecarga metabólica ou duração prolongada 'produz' exaustão adrenal e hipocortisolismo. Esses valores e comparações constam no artigo como achados empíricos próprios? O desenho do estudo permite inferir causalidade ou progressão temporal para exaustão adrenal, ou trata-se apenas de associação transversal em que 'exaustão adrenal' é hipótese de discussão ou citação secundária?

### (A) O que os autores MEDIRAM e TESTARAM empiricamente

* **Desenho do estudo:** Análise secundária transversal (*cross-sectional analysis*) utilizando apenas dados da linha de base (*t0*, na admissão ao tratamento) do estudo observacional multicêntrico prospectivo controlado DEPREHA, conduzido entre janeiro de 2015 e dezembro de 2017 [1-3].
* **Espécie e amostra (N):** Humanos adultos (18 a 65 anos) com diagnóstico clínico de depressão (episódio depressivo ICD-10 F32.x ou F33.x, distimia F34.1 ou transtorno de ajustamento com reação depressiva prolongada F43.21) e mais de 21 dias de absenteísmo nos últimos 12 meses [1, 2]. De *n* = 240 participantes do DEPREHA, foram analisados *n* = 164 conjuntos completos de dados (131 mulheres, 79,9%; 33 homens, 20,1%), divididos em **MetS+** (*n* = 46; 28,0%) e **MetS-** (*n* = 118; 72,0%) [1, 2, 4, 5].
* **Variáveis e medições:** Coleta de sangue matinal (entre 7h e 9h; horário médio de 7,90 ± 0,48 h em MetS+ vs. 7,96 ± 0,74 h em MetS-, *p* = 0,634) para dosagem dos mediadores primários da Carga Alostática (AL): cortisol sérico e DHEA-S sérico (imunoensaio por eletroquimioluminescência), epinefrina (EPI) e norepinefrina (NE) plasmáticas (ELISA), além do cálculo do índice primário de carga alostática (Primary ALI) [6-9]. O diagnóstico de MetS seguiu os critérios de Alberti et al., substituindo a circunferência da cintura por IMC ≥ 25 kg/m² [10, 11]. As análises comparativas usaram o teste *t* de Welch e a regressão logística binária *stepwise* (ajustada por idade, sexo e escore BDI-II, com limiar de significância corrigido por Bonferroni de *p* < 0,01) [12, 13].
* **Efeitos significativos (direção e números exatos):**
  * **Cortisol sérico matinal:** Foi significativamente menor no grupo MetS+ (340,90 ± 132,98 nmol/l; *n* = 44) do que no grupo MetS- (410,13 ± 144,63 nmol/l; *n* = 113), com tamanho de efeito pequeno (Welch's *t* = 2,858, *p* = 0,005, Cohen's *d* = 0,489) [1, 9, 14]. Na regressão binária, houve associação inversa significativa no modelo não ajustado (*b* = -0,004, OR = 0,996, IC 95% = 0,994 a 0,996, *p* = 0,008 na Tabela 4 e Seção 3.3; o Resumo registra *b* = -0,003, *p* = 0,034) [1, 15, 16]. Após ajuste por idade (*b* = -0,003, OR = 0,997, *p* = 0,018), idade e sexo (*p* = 0,045) e no modelo totalmente ajustado por idade, sexo e BDI-II (*b* = -0,003, OR = 0,997, IC 95% = 0,994 a 1,000, *p* = 0,034), a associação não atingiu significância estatística pelo critério de Bonferroni (*p* > 0,01) [13, 15, 16]. Os autores destacam ainda que os valores de cortisol de ambos os grupos permaneceram dentro da faixa de referência matinal normal (127 a 497 nmol/l entre 6h00 e 10h30) [17].
  * **Epinefrina (EPI) plasmática:** Foi significativamente menor no grupo MetS+ (124,95 ± 84,38 pg/ml; *n* = 41) do que no grupo MetS- (185,67 ± 124,44 pg/ml; *n* = 103), com tamanho de efeito moderado (Welch's *t* = 3,373, *p* = 0,001, Cohen's *d* = 0,530) [1, 9, 14]. Na regressão binária, a EPI manteve associação inversa significativa com MetS em todos os modelos, do não ajustado (*b* = -0,005, OR = 0,995, *p* = 0,007) ao totalmente ajustado por idade, sexo e BDI-II (*b* = -0,006, OR = 0,994, IC 95% = 0,990 a 0,998, *p* = 0,007) [1, 18, 19].
* **Efeitos não significativos:** Não houve diferença entre MetS+ e MetS- nem associação significativa na regressão para **DHEA-S** (3,58 ± 2,14 vs. 4,02 ± 2,08 μmol/l; *p* = 0,234; regressão *p* = 0,226 a 0,878), **NE** (390,54 ± 213,61 vs. 390,77 ± 172,03 pg/ml; *p* = 0,993; regressão *p* = 0,382 a 0,992), **Primary ALI** (0,86 ± 0,96 vs. 1,01 ± 0,92; *p* = 0,210; regressão *p* = 0,080 a 0,198) e gravidade da depressão no **BDI-II** (22,42 ± 8,93 vs. 23,86 ± 10,49; *p* = 0,143) [5, 9, 13, 15, 19].
* **Causalidade e duração prolongada:** Não houve prova causal nem avaliação de progressão temporal. Os próprios autores afirmam na Seção 4.1 que a natureza transversal da análise proíbe quaisquer interpretações causais sobre a correlação encontrada e recomendam estudos longitudinais futuros [3, 20]. A medição empírica da duração prolongada da depressão ou da sobrecarga metabólica como variável preditora de exaustão adrenal **NÃO CONSTA NA FONTE** [2, 5, 9].

---

### (B) O que é apenas citação secundária de outros autores

* **Hipótese de exaustão/fadiga adrenal e hipocortisolismo:** Na Discussão (Seção 4) e na Conclusão (Seção 5), os autores não demonstram exaustão adrenal nos próprios dados, mas citam **Heim et al. (2000)** e **Maripuu et al. (2016)** para propor a hipótese de que a liberação prolongada de cortisol sob estresse crônico pode gerar hiperatividade do eixo HPA seguida de hipoatividade por disfunção adrenal ou fadiga adrenal (*adrenal dysfunction or adrenal fatigue*) e aumento da sensibilidade do feedback negativo, levando ao hipocortisolismo [20-23].
* **Relação prévia entre hipocortisolismo e MetS:** O achado de associação entre hipocortisolismo e MetS em 245 pacientes com depressão recorrente ou bipolar é atribuído à citação de **Maripuu et al. (2016)** [21, 23].
* **Mecanismos teóricos de alostase e disfunção metabólica:** A descrição da cascata em que o estresse crônico desregula o eixo HPA e o sistema simpático-adrenomedular (SAM), induz inflamação de baixo grau, resistência à insulina, acúmulo de gordura visceral ou exaustão de sistemas orgânicos provém exclusivamente da literatura citada na Introdução e Discussão (como McEwen & Stellar, Seeman et al., Leahy & Crews, Geer et al. e Anagnostis et al.) [21, 24-26].

---

### (C) VEREDITO PADRONIZADO

`Parcial`

**Justificativa:** Os níveis menores de cortisol matinal e epinefrina plasmática em pacientes deprimidos MetS+ em comparação a MetS- são achados empíricos próprios do artigo, mas o desenho transversal impede inferir causalidade ou progressão temporal, sendo a exaustão/fadiga adrenal e o hipocortisolismo por estresse prolongado apenas hipóteses de discussão apoiadas em citações secundárias [1, 3, 20, 21].

---

## Ref (10) — Hassamal (2023)
- **UUID:** `1da951b9-4ccd-4928-95df-c4b6480ecbcb`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Frontiers | Chronic stress, neuroinflammation, and depression: an overview of pathophysiological mechanisms and emerging anti-inflammatories
- **Afirmação no relatório:** O relatório afirma que: (a) até 27% dos pacientes com TDM exibem fenótipo neuroinflamatório de 'sickness behavior' (PCR > 3 mg/L) com trajetória grave, crônica e resistente ao tratamento (Seção 1.1); (b) em coortes de oncologia/hepatite C recebendo IFN-α exógeno, episódios depressivos maiores surgem nos primeiros 3 meses em ~30% dos pacientes (Seção 1.4); e (c) a polarização microglial M1 é evidenciada por aumento de 18% na ligação TSPO PET no PFC e ACC (Seção 4.1) (10).
- **Pergunta:** As três afirmações atribuídas à fonte (27% dos pacientes com TDM apresentando fenótipo neuroinflamatório com PCR > 3 mg/L; ~30% de episódios depressivos maiores nos primeiros 3 meses após IFN-α em oncologia/hepatite C; e aumento de 18% na ligação TSPO PET em PFC e ACC indicando polarização M1) constam exatamente com esses números e termos no artigo? Em caso positivo, trata-se de dados empíricos coletados pelo próprio autor ou de citações secundárias de outros estudos na revisão (e em humanos ou modelos animais)?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**

* **Desenho do estudo:** Artigo de revisão narrativa (*REVIEW article* / *overview*), sem coleta de dados primários ou experimentos próprios conduzidos pelo autor [1-3].
* **Espécie e amostra (N):** NÃO CONSTA NA FONTE (o autor não recrutou amostra humana nem conduziu experimentos próprios com modelos animais) [1, 2].
* **Variáveis, números exatos e direção dos efeitos:** NÃO CONSTA NA FONTE (não há variáveis medidas nem testes estatísticos realizados pelo próprio autor neste trabalho) [1, 2].
* **Causalidade vs. associação:** NÃO CONSTA NA FONTE como achado empírico próprio; o autor afirma explicitamente na síntese da literatura que as evidências acumuladas são observacionais e apoiam associação, mas não necessariamente causalidade com a depressão [2, 4].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**

* **Afirmação 1 (27% dos pacientes com TDM e PCR > 3 mg/L):** Consta de forma fragmentada e exclusiva como síntese/citação secundária da literatura em humanos [2, 3]. O resumo afirma que a neuroinflamação afeta **"até 27%"** (*"up to 27%"*) dos pacientes com TDM [2]. A introdução menciona **"1 em 4 pacientes"** com depressão e cita estudos de terceiros indicando que **PCR periférica > 3 mg/L** (*"exceeding 3 mg/L"*) é usada como marcador de subtipagem inflamatória, correlaciona-se com PCR no LCR e associa-se a um fenótipo semelhante ao *"sickness behavior"* [3, 5].
* **Afirmação 2 (~30% após IFN-α nos primeiros 3 meses em oncologia/hepatite C):** Consta apenas como citação secundária em humanos para **hepatite C** (citando Chiu et al., 2017): *"Approximately 30% of patients with hepatitis C develop major depression within the first 3 months of receiving IFN-α"* [6, 7]. O contexto de **"oncologia"** NÃO CONSTA NA FONTE.
* **Afirmação 3 (aumento de 18% na ligação TSPO PET em PFC e ACC indicando polarização M1):** Consta apenas como citação secundária de estudos de neuroimagem em humanos e de uma metanálise na seção de gliose [8, 9]. O texto cita que a **TSPO** é expressa na membrana mitocondrial externa da micróglia **M1** e atua como **medida indireta** de ativação microglial e neuroinflamação (citando Yao et al., 2020) [8, 9]. Em seguida, cita estudos PET mostrando maior captação de ligantes de TSPO no **córtex pré-frontal (PFC), córtex cingulado anterior (ACC) e formação hipocampal** de pacientes deprimidos (citando Setiawan et al., 2015) [8, 9]. Por fim, cita uma metanálise que estimou **aumento de 18% na disponibilidade de TSPO** (*"18% increase of TSPO availability"*) em pacientes deprimidos versus não deprimidos (citando Eggerstorfer et al., 2022), sem restringir esse percentual específico apenas a PFC e ACC [8, 9].

**(C) VEREDITO PADRONIZADO**

**Parcial**: As três afirmações aparecem exclusivamente como citações secundárias de estudos e metanálises em humanos (sem dados empíricos do próprio autor), porém apresentam nuances de redação ("até 27%", "disponibilidade de TSPO" na metanálise geral e TSPO como medida indireta de ativação M1) e a menção a "oncologia" não consta na fonte [2, 3, 6, 8].

---

## Ref (16) — Jiang et al. (2022)
- **UUID:** `982fa913-c598-45ad-ac76-9671a6a33340`
- **Categoria de risco:** `translacao_preclinica`
- **Fonte no manifesto:** Monoamine Neurotransmitters Control Basic Emotions and Affect Major Depressive Disorders - PMC
- **Afirmação no relatório:** O relatório atribui à fonte (16) que: (a) em modelos animais CUMS, o estresse precoce com competência percebida elicia raiva ativa, enquanto o estresse prolongado erode a competência percebida e transiciona para desamparo (Seção 1.2/1.4); (b) transferir microbiota de pacientes deprimidos para camundongos germ-free induz comportamentos tipo-depressivos (Seção 5.1); (c) cérebros humanos deprimidos mostram perda de astrócitos em regiões límbicas e comprometimento da depuração glinfática polarizada por AQP4 inibida por norepinefrina e CUMS (Seção 4.1); e (d) 5-HT gastrointestinal elevada está ligada a náusea e vômito (Seção 6.1) (16).
- **Pergunta:** Verifique para cada uma dessas quatro afirmações atribuídas à fonte (transição raiva -> desamparo em CUMS; transferência de microbiota de pacientes deprimidos para camundongos germ-free; perda de astrócitos em cérebros humanos deprimidos e inibição da depuração glinfática AQP4 por NE e CUMS; ligação de 5-HT GI elevada a náusea e vômito): cada uma consta no artigo? São achados empíricos próprios dos autores ou citações secundárias de literatura pré-clínica/humana? Quais pertencem estritamente a modelos animais vs. evidência humana?

Trata-se de um artigo de revisão teórica e narrativa da literatura, sem coleta de dados primários ou experimentos próprios conduzidos neste manuscrito [1-4].

---

### 1. Transição raiva -> desamparo em CUMS (*chronic unexpected mild stress*)

*   **(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho:** NÃO CONSTA NA FONTE. Não há desenho experimental próprio, espécie/amostra N, variáveis medidas, números exatos, testes estatísticos ou prova causal/correlacional conduzidos pelos autores neste artigo [1, 4, 5].
*   **(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão:** O texto menciona na seção 3.3 que a avaliação cognitiva (*cognitive appraisal*, discutida com base em Lazarus) pode ser treinada, citando como exemplo animais submetidos ao treinamento de CUMS: no início do treinamento, os animais mostrariam respostas de raiva por se julgarem competentes, mas, com o prolongamento do treinamento, perderiam a certeza de sua competência, deixariam de exibir raiva e entrariam em estado de desamparo (*helplessness*), característica do transtorno depressivo maior (MDD) [5]. Essa passagem não traz citação bibliográfica específica para o experimento de CUMS em si (apenas as referências prévias de avaliação cognitiva) nem apresenta dados numéricos, pertencendo estritamente a **modelo animal**, com extrapolação teórica dos autores para grupos humanos vulneráveis (adolescentes, idosos e mulheres) [5].
*   **(C) VEREDITO PADRONIZADO:** `Parcial` — A afirmação consta literalmente na seção 3.3 da revisão aplicada a modelo animal (CUMS), mas sem dados empíricos neste trabalho e sem referência primária específica anexada à transição em CUMS [5].

---

### 2. Transferência de microbiota de pacientes deprimidos para camundongos *germ-free*

*   **(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho:** NÃO CONSTA NA FONTE. Os autores não realizaram transplante de microbiota, não reportam N amostral, variáveis medidas, valores numéricos ou testes estatísticos próprios neste artigo [1, 4, 6].
*   **(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão:** Na seção 3.2 (*Brain–Gut Axis*), o artigo relata como citação secundária (atribuída a Zhang et al.) que o transplante do microbioma intestinal de **pacientes deprimidos** (doadores humanos) para **camundongos *germ-free*** (modelo animal receptor) induziu comportamentos do tipo depressivo nos camundongos receptores, sugerindo que alterações na flora intestinal podem induzir sintomas depressivos [6]. Não há detalhamento numérico ou estatístico desse estudo secundário no texto [6].
*   **(C) VEREDITO PADRONIZADO:** `Citação secundária` — O achado consta na seção 3.2 exclusivamente como relato secundário de estudo de terceiros (Zhang et al.) envolvendo microbiota de pacientes humanos transferida para modelo animal (*germ-free mice*) [6].

---

### 3. Perda de astrócitos em cérebros humanos deprimidos e inibição da depuração glinfática AQP4 por NE e CUMS

*   **(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho:** NÃO CONSTA NA FONTE. Neste artigo não há medições histológicas, de imagem, amostra N, números exatos ou testes estatísticos realizados pelos autores; referências a trabalhos anteriores do próprio laboratório (como a definição do sistema glinfático) são citações de publicações prévias, não dados gerados neste estudo [1, 4, 7, 8].
*   **(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão:**
    *   **Perda de astrócitos em cérebros humanos deprimidos:** Na seção 4.1, é relatado por citação secundária que pacientes com MDD apresentam redução no número e no tamanho dos astrócitos, com evidências crescentes de perda astrocitária em regiões-chave do sistema límbico em pacientes deprimidos (**evidência humana**) [7]. Na mesma seção, cita-se secundariamente que estudos em **modelos animais** sugeriram que a atrofia astrocitária pode ter papel causal na precipitação de sintomas depressivos [7].
    *   **Inibição da depuração glinfática AQP4 por CUMS e NE:** Na seção 4.3, cita-se secundariamente (atribuído a Liu et al.) que o CUMS reduziu a expressão polarizada de AQP4 e inibiu o sistema glinfático (**modelo animal**) [8]. Na sequência, cita-se secundariamente que a norepinefrina (NE) pode bloquear o sistema glinfático, o qual funciona de forma mais eficiente durante o sono (sem especificação de espécie ou números na frase) [8].
*   **(C) VEREDITO PADRONIZADO:** `Citação secundária` — Todos os elementos constam nas seções 4.1 e 4.3 exclusivamente como revisões de literatura secundária, dividindo-se entre evidência humana (perda de astrócitos em pacientes com MDD) e modelo animal/pré-clínico (atrofia astrocitária causal, redução de AQP4 por CUMS e bloqueio glinfático por NE) [7, 8].

---

### 4. Ligação de 5-HT GI elevada a náusea e vômito

*   **(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho:** NÃO CONSTA NA FONTE. Não há ensaio clínico, experimento pré-clínico, amostra N, variáveis mensuradas ou dados numéricos produzidos pelos autores neste artigo [1, 4, 9, 10].
*   **(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão:** O artigo afirma em dois trechos, por citação secundária, que o aumento de serotonina (5-HT) no trato gastrointestinal leva a reações aversivas de náusea e vômito (seção 2.1, descrito como o maior efeito colateral do aumento de 5-HT; e seção 3.1, no sistema digestório) [9, 10]. O texto não explicita nesses dois trechos se os dados primários das referências citadas são de **modelos animais** ou de **evidência humana** (NÃO CONSTA NA FONTE a discriminação de espécie para essa afirmação específica) [9, 10].
*   **(C) VEREDITO PADRONIZADO:** `Citação secundária` — A relação entre aumento de 5-HT gastrointestinal e náusea/vômito consta nas seções 2.1 e 3.1 apenas como citação secundária da literatura, sem dados empíricos próprios e sem especificação de espécie no texto [9, 10].

---

🔍 Posso auditar outras afirmações ou seções deste mesmo artigo seguindo o mesmo protocolo de separação entre dados empíricos e citações secundárias, se necessário.

---

## Ref (18) — Esperidião-Antonio et al. (2017)
- **UUID:** `781298ff-3793-412b-ada8-eac96c111a6c`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Neurobiology of emotions an update (Esperidião-Antonio etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf
- **Afirmação no relatório:** O relatório atribui à fonte (18) que: (a) durante indução aguda de tristeza por PET em adultos saudáveis, há ativação do giro cingulado subgenual/subcaloso e ínsula anterior (com ínsula seletivamente ativada por memória autobiográfica interna vs. filme externo) e hipometabolismo na depressão clínica (Seção 4.1); (b) dopamina (DA) é liberada agudamente durante a tristeza (Seção 4.2); (c) a neurotransmissão mediada por receptor mu-opioide desativa no giro cingulado rostral anterior, pálido ventral, amígdala e córtex temporal inferior durante tristeza sustentada (Seção 4.2); e (d) a oferta de ocitocina é reduzida durante a tristeza (Seção 4.2) (18).
- **Pergunta:** As quatro afirmações neurobiológicas atribuídas à fonte (PET na tristeza aguda ativando giro cingulado subcaloso e ínsula anterior seletivamente na evocação autobiográfica vs. filme; liberação aguda de dopamina durante a tristeza; desativação da neurotransmissão mu-opioide no cíngulo rostral anterior, pálido ventral, amígdala e córtex temporal inferior; e redução da oferta de ocitocina durante a tristeza) constam realmente no artigo? São achados empíricos originais dos autores ou citações secundárias de estudos específicos revisados no texto?

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho

* **Natureza do estudo:** Os autores não realizaram coleta de dados, experimentos ou testes empíricos; trata-se de um artigo de revisão e atualização teórica sobre a neurobiologia das emoções (versão atualizada em inglês de Esperidião-Antonio et al., 2008) [1-3].
* **Desenho, amostra (N), espécie, variáveis, números exatos, direção de efeitos e causalidade vs. associação:** NÃO CONSTA NA FONTE (o artigo não possui metodologia experimental própria, limitando-se à revisão da literatura e à elaboração de duas figuras neuroanatômicas ilustrativas pelos autores) [4, 5].

---

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão

* **PET na tristeza aguda ativando giro cingulado subcaloso e ínsula anterior (evocação autobiográfica vs. filme):** Citação secundária [6, 7]. Na seção sobre tristeza, o texto cita Goldin et al. (2005) para relatar que, em indivíduos normais, a indução de tristeza avaliada por PET associou-se à ativação da porção subgenual do giro do cíngulo e da ínsula anterior, além de desativação cortical (córtex pré-frontal direito e córtex parietal inferior) e redução do metabolismo de glicose no córtex pré-frontal [6]. Cita também Bear et al. (2008) sobre a ativação do córtex cingulado subcaloso (região cingulada anterior subgenual/ventral) após indução de tristeza, em contraste com hipometabolismo ou hipoperfusão observados em pacientes com depressão clínica [6]. Na seção sobre emoção e razão, cita Billot et al. (2017) e Bear et al. (2008) para afirmar que a ínsula é ativada durante a indução de memórias de momentos vivenciados (como alegria, tristeza, prazer, raiva ou outros), mas não quando a mesma sensação é provocada por um filme, sem atribuir essa dissociação ao giro cingulado subcaloso [7].
* **Desativação da neurotransmissão mu-opioide no cíngulo rostral anterior, pálido ventral, amígdala e córtex temporal inferior:** Citação secundária [8-10]. O artigo cita Zubieta et al. (2003) e Machado-Vieira et al. (2005) para descrever um estudo em humanos no qual a estimulação e manutenção de um estado de tristeza levou à desativação de neurotransmissores no giro cingulado rostral anterior, no pálido ventral, na amígdala e no córtex temporal inferior, correlacionando o aumento de sentimentos negativos à redução de sentimentos positivos e confirmando o papel dos receptores mu-opioides na regulação de experiências afetivas humanas [8-10].
* **Liberação aguda de dopamina durante a tristeza:** NÃO CONSTA NA FONTE (a dopamina é mencionada apenas nos tópicos de prazer/recompensa, felicidade e raiva) [11-13].
* **Redução da oferta de ocitocina durante a tristeza:** NÃO CONSTA NA FONTE (a ocitocina é mencionada apenas no tópico de empatia e compaixão) [14, 15].

---

### (C) VEREDITO PADRONIZADO

* **Veredito:** `Parcial`
* **Justificativa:** O texto é uma revisão bibliográfica sem dados empíricos originais [1, 2], na qual os achados de PET na tristeza (giro cingulado subcaloso e ínsula anterior) e de desativação mu-opioide constam apenas como citações secundárias de outros estudos [6-8], enquanto a liberação aguda de dopamina e a redução de ocitocina durante a tristeza não constam na fonte [11-14, 16].

---

# Rodada Ampliada (Gatilho de Escalada — `lastro_epistemico`)

## Ref (1) — Guidi et al. (2020)
- **UUID:** `23c31ede-f620-4bd1-9ad7-c8dc7bd3b597`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Allostatic Load and Its Impact on Health A Systematic Review (Guidi, Jenny Lucente, Marcella Sonino etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf
- **Afirmação no relatório:** O relatório atribui à fonte (1) que: (a) tristeza, desmoralização, perturbação do sono e perda de energia emergindo em até 6 meses após estressor identificável definem sobrecarga alostática pelos critérios clinimétricos DCPR (Seção 1.1/1.4); (b) a prevalência de sobrecarga alostática na fibromialgia é de 25% (Seção 6.1); e (c) carga alostática crônica associa-se a menor densidade mineral óssea da coluna, menor força do colo femoral, encurtamento de telômeros leucocitários e redução de substância branca / maior diferença de idade cerebral predita (Seção 5.1/6.3).
- **Pergunta:** Esses achados específicos (critério DCPR B.1 com tristeza e janela de 6 meses; prevalência de 25% de sobrecarga alostática na fibromialgia; menor densidade mineral óssea da coluna/força do colo femoral; encurtamento de telômeros leucocitários; e redução de substância branca/diferença de idade cerebral predita) constam na revisão sistemática? São resultados sintetizados de estudos originais humanos incluídos na revisão sistemática ou citações de fundo?

**(A) O que os autores mediram/testaram empiricamente neste trabalho**

* **Desenho e método do estudo:** Trata-se de uma revisão sistemática da literatura conduzida segundo as diretrizes PRISMA, com busca nas bases PubMed, PsycINFO, Web of Science e Cochrane Library (do início até dezembro de 2019), além de busca manual e exame de listas de referências [1, 2]. Os autores não realizaram coleta empírica primária nem metanálise estatística; executaram seleção, extração de dados e síntese qualitativa de estudos originais publicados em inglês [2-4].
* **Espécie e amostra (\\(N\\)):** Apenas estudos com seres humanos adultos (populações clínicas ou não clínicas; estudos pediátricos ou com adolescentes foram excluídos) [2, 3]. A busca inicial identificou **3.633** artigos, **524** textos completos foram avaliados para elegibilidade e **267** investigações originais foram incluídas na revisão [1, 4].
* **Variáveis e critérios de inclusão:** Carga alostática (avaliada por pelo menos 3 marcadores biológicos) ou sobrecarga alostática (determinada por critérios clinimétricos) [3].
* **Achados sintetizados nos Resultados da revisão (dentre os 267 estudos humanos incluídos):**
  * **Fibromialgia:** Um estudo preliminar em mulheres ambulatoriais com fibromialgia encontrou prevalência de sobrecarga alostática, baseada em critérios clinimétricos, de até **25%** da amostra (sem relato de \\(N\\) amostral ou valor de \\(p\\) na revisão) [5].
  * **Densidade mineral óssea e força femoral:** Um estudo transversal mostrou que níveis mais elevados de carga alostática estiveram **associados** a menor densidade mineral óssea da coluna vertebral e menores valores de força do colo femoral (sem relato de \\(N\\) ou magnitude numérica na revisão) [5].
  * **Telômeros leucocitários:** A revisão relata apenas que a carga alostática esteve **relacionada** ao comprimento dos telômeros leucocitários [6]. A direção específica dessa relação ("encurtamento") **NÃO CONSTA NA FONTE** [6].
  * **Substância branca e idade cerebral predita:** Em idosos, a carga alostática esteve **associada** à diferença de idade cerebral predita (*brain-predicted age difference*) e **inversamente relacionada** ao volume de substância branca e ao volume cerebral (sem relato de \\(N\\) ou valores numéricos exatos na revisão) [7].
* **Causalidade vs. associação e dados ausentes:** Não há prova causal estabelecida pela revisão para esses achados; o texto descreve explicitamente associações, correlações ou relações transversais e observacionais entre carga/sobrecarga alostática e piores desfechos de saúde [5-9]. Tamanhos amostrais individuais (\\(N\\)), estatísticas de efeito e valores de \\(p\\) dos estudos primários citados **NÃO CONSTA NA FONTE**.

---

**(B) O que é apenas citação secundária / de fundo na introdução, revisão ou discussão**

* **Critério DCPR B.1 (tristeza e janela de 6 meses):** Aparece exclusivamente na **Introdução** (texto e Tabela 1) como apresentação conceitual dos critérios clinimétricos do *Diagnostic Criteria for Psychosomatic Research* (DCPR) desenvolvidos em trabalhos anteriores [10, 11]. A Tabela 1 define o Critério B como a ocorrência de características associadas ao estressor **dentro de 6 meses** após seu início, incluindo no item 1 ao menos dois sintomas de uma lista que contém **tristeza** (*sadness*) [11]. Não se trata de um resultado empírico sintetizado dentre os 267 estudos incluídos, embora os critérios clinimétricos gerais tenham sido aplicados em estudos clínicos incluídos na revisão [5, 12, 13].

---

**(C) Veredito padronizado**

`Parcial` — Quatro dos achados auditados constam na seção de Resultados como sínteses de estudos humanos originais incluídos na revisão sistemática (embora sem especificar "encurtamento" para os telômeros leucocitários) [5-7], enquanto o critério DCPR B.1 com tristeza e janela de 6 meses aparece apenas como citação conceitual de fundo na Introdução [10, 11].

---

## Ref (3) — Saarimäki et al. (2022)
- **UUID:** `b5cc7812-3f0b-4011-987c-e71dddadbe83`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Classification of emotion categories based on functional connectivity patterns of the human brain - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 4.1 que, em fMRI 3T com narrativas emocionais de 1 minuto (N = 16 mulheres saudáveis), a conectividade de cérebro inteiro (264 nós) falhou em classificar tristeza acima do acaso (18%, FDR p = 0,291), enquanto a conectividade intra-DMN foi a única sub-rede entre 10 sistemas a classificar todas as seis emoções acima do acaso — incluindo tristeza a 26% (p = 0,0002), com subsistemas linha média posterior (22,5%), temporal esquerdo–frontal linha média (23,5%) e temporal direito–posterior linha média (21,5%).
- **Pergunta:** Todos esses números e resultados específicos (N = 16 mulheres; 264 nós; cérebro inteiro 18%, p = 0,291; intra-DMN única sub-rede dentre 10 a classificar todas as 6 emoções acima do acaso; tristeza intra-DMN 26%, p = 0,0002; subsistemas DMN 22,5%, 23,5% e 21,5%) constam exatamente como achados empíricos próprios dos autores neste estudo?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**

* **Desenho e amostra:** Estudo experimental com fMRI em humanos adultos saudáveis, com amostra de **N = 16 mulheres** voluntárias (20 a 30 anos, média de 24,3 anos, todas destras), além de um estudo piloto comportamental separado com 24 mulheres (20 a 37 anos, média de 24,4 anos) para validação dos estímulos [1].
* **Estímulos e variáveis:** Indução de 6 categorias emocionais (raiva, medo, nojo, alegria, tristeza e surpresa) e estado neutro por meio de 35 narrativas faladas de 1 minuto cada (5 por categoria), em 5 sessões de fMRI [1, 2]. Foram registradas avaliações pós-escaneamento de valência e excitação (arousal) [2], além de frequência cardíaca e respiração em 14 participantes exclusivamente para remoção de ruído fisiológico do sinal BOLD [3].
* **Matriz de conectividade e classificação:** A atividade BOLD foi extraída de **264 nós** (esferas de 1 cm baseadas na parcelação de Power et al., 2011), gerando matrizes de correlação de Pearson 264 × 264 por narrativa (com regressão da linha de base neutra) [4]. Um classificador linear SVM entre sujeitos (validação cruzada *leave-one-subject-out*, 480 amostras emocionais, nível do acaso ingênuo de 16,6%) foi treinado para o cérebro inteiro e separadamente dentro e entre **10 sub-redes funcionais** (sendo a Rede de Modo Padrão, DMN, composta por 58 nós) [5-7].
* **Resultados no cérebro inteiro (significativos vs. não significativos):** A acurácia média global foi de **26%** (p < 0,00001 por permutação), sendo significativamente acima do acaso para medo (35%, p < 0,00001), surpresa (31%, p < 0,00001), alegria (28%, p < 0,00001), raiva (23%, FDR p = 0,003) e nojo (23%, p = 0,003), mas **não significativa para tristeza (18%, p = 0,291)** [8].
* **Resultados nas 10 sub-redes e intra-DMN:** Dentre as 10 sub-redes testadas (conexões internas e entre pares), após correção para múltiplas comparações, **apenas a conectividade intra-DMN** apresentou classificação significativa (acurácia média de **30%**, p < 0,0001) [9]. Dentro da DMN, **todas as 6 emoções** foram classificadas acima do acaso: surpresa (35%, p < 0,00001), nojo (33%, p < 0,00001), alegria (31%, p < 0,00001), medo (30%, p < 0,00001), **tristeza (26%, p = 0,0002)** e raiva (24%, p = 0,001) [10].
* **Resultados nos subsistemas da DMN:** Ao dividir a DMN em 4 sub-redes espaciais (temporal esquerda, temporal direita, linha média frontal e linha média posterior), a classificação foi significativa para conexões dentro da **linha média posterior (22,5%, p = 0,008)**, entre **temporal esquerda e linha média frontal (23,5%, p < 0,001)** e entre **temporal direita e linha média posterior (21,5%, p = 0,032)** [7, 11].
* **Causalidade vs. associação:** Não houve prova causal de mecanismos neurais; o estudo mediu **associação/correlação** (coativação temporal do sinal BOLD por correlação de Pearson e decodificação multivariada por SVM), destacando que a conectividade funcional não implica necessariamente conexão física direta e que resultados de MVPA não permitem interpretação neurofisiológica direta, apenas demonstram que instâncias da mesma categoria compartilham propriedades classificáveis [12, 13].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**

* **Definições anatômicas e parcelação:** A definição dos 264 nós e das 10 sub-redes funcionais utilizadas no estudo deriva de Power et al. (2011, 2014) [4, 5, 14].
* **Achados prévios de atividade regional e MVPA:** Acurácias anteriores de classificação baseada em atividade de voxels (23% a 34% entre participantes; 50% a 60% intraparticicipante) e o envolvimento de regiões corticais da linha média, subcorticais e somatossensoriais são citados de trabalhos prévios (Saarimäki et al., 2016, 2018; Wager et al., 2015; Kragel e LaBar, 2015; Horikawa et al., 2020) [15-17].
* **Funções atribuídas à DMN e achados clínicos:** O papel da DMN em mentalização autorreferencial, integração transmodal, persistência pós-estímulo da conectividade e alterações na depressão ou humor triste é citado de estudos anteriores (Buckner et al., 2008; Andrews-Hanna et al., 2010, 2014; Harrison et al., 2008; Eryilmaz et al., 2011; Whitfield-Gabrieli e Ford, 2012; Margulies et al., 2016; Satpute e Lindquist, 2019) [16, 18-20].
* **Limites taxonômicos e autonômicos:** A estimativa de que as 6 categorias emocionais capturam apenas cerca de 30% da variância sistemática da experiência emocional (Cowen et al., 2019) [21] e a evidência de que variações do sistema nervoso autônomo isoladamente não distinguem categorias emocionais (Siegel et al., 2018) [15, 22] provêm de literatura secundária.

**(C) VEREDITO PADRONIZADO**

* **Confirmado:** Todos os números e resultados específicos auditados constam exatamente como achados empíricos próprios dos autores neste estudo, com a ressalva descritiva de que o valor de 18% (p = 0,291) no cérebro inteiro refere-se especificamente à classificação da tristeza, enquanto a acurácia média global do cérebro inteiro foi de 26% (p < 0,00001) [1, 4, 8-11].

---

## Ref (4) — Haapakoski et al. (2015)
- **UUID:** `470f0190-8049-48ee-a14f-e565e00abb0d`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Cumulative meta-analysis of interleukins 6 and 1β, tumour necrosis factor α and C-reactive protein in patients with major depressive disorder - PMC
- **Afirmação no relatório:** O relatório atribui à metanálise cumulativa (4) (58 estudos) que a depressão apresenta IL-6 elevada (d = 0,54) e PCR elevada (d = 0,47), com achados nulos para IL-1β e heterogêneos para TNF-α (Seção 4.2 e Tabela 7.2).
- **Pergunta:** Os números e conclusões atribuídos à fonte (58 estudos; IL-6 d = 0,54; PCR d = 0,47; resultado nulo para IL-1β e heterogeneidade para TNF-α em TDM) constam exatamente como resultados empíricos próprios desta metanálise?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**

* **Desenho e método:** Metanálise cumulativa de estudos observacionais transversais/caso-controle em humanos adultos (busca sistemática no PubMed, Embase e PsychInfo até maio de 2014, seguindo diretrizes PRISMA e avaliação de qualidade pela escala Newcastle-Ottawa, com modelo de efeitos aleatórios e cálculo de tamanho de efeito por *d* de Cohen) [1-7].
* **Amostra total e critérios:** Foram incluídos **58 artigos** comparando pacientes adultos com Transtorno Depressivo Maior (TDM) unipolar (confirmado por SCID ou MINI segundo critérios DSM-III/DSM-IV) e controles psiquiatricamente saudáveis, sem doenças físicas maiores [1, 3, 8]. O tamanho amostral agregado variou por marcador [8-12]:
  * **IL-6:** 31 estudos (*N* TDM = 1.045; *N* controles = 977) [9].
  * **PCR (CRP):** 20 estudos (*N* TDM = 746; *N* controles = 679) [10].
  * **TNF-α:** 31 estudos (*N* TDM = 1.214; *N* controles = 1.262) [11].
  * **IL-1β:** 14 estudos (*N* TDM = 491; *N* controles = 509) [12]. *(Nota: o texto da Discussão cita "15 estudos" para IL-1β, enquanto Resultados, Figura 4 e Tabela 1 reportam N = 14) [12-14].*
* **Variáveis analisadas:** Concentrações sanguíneas venosas não estimuladas de IL-6, PCR, TNF-α e IL-1β, além de covariáveis e subgrupos (uso de antidepressivos, qualidade NOS ≥ 6 e ≥ 7, idade, sexo, IMC, tamanho amostral, pacientes internados vs. ambulatoriais e gravidade da depressão) [3, 13, 15, 16].
* **Efeitos significativos (direção positiva: níveis maiores em TDM vs. controles):**
  * **IL-6:** Associação estatisticamente significativa de magnitude moderada (*d* = 0,54; IC 95% = 0,40–0,69; *p* < 0,0001), estável desde 2006 após 23 estudos adicionais, com heterogeneidade moderada (*Q* = 68,5; *p* < 0,0001; *I*² = 56,2%) e sem viés de publicação aparente [1, 9]. Manteve-se significativa em estudos de alta qualidade (*d* = 0,60; *p* < 0,0001) e em pacientes sem antidepressivos (*d* = 0,65; *p* < 0,0001) [16].
  * **PCR (CRP):** Associação estatisticamente significativa de magnitude moderada (*d* = 0,47; IC 95% = 0,28–0,65; *p* < 0,0001 nos Resultados e Resumo; listada como *d* = 0,46 na Tabela 1), estável após os 14 primeiros estudos com adição de mais seis, com heterogeneidade moderada (*Q* = 51; *p* < 0,0001; *I*² = 62%) e sem viés de publicação aparente [1, 10, 13]. Manteve-se significativa em estudos de alta qualidade (*d* = 0,69; *p* < 0,0001) e sem medicação (*d* = 0,88; *p* < 0,0001) [17].
  * **TNF-α (significativo no agregado, porém inconsistente/heterogêneo):** Associação positiva no conjunto total (*d* = 0,40; IC 95% = 0,15–0,65; *p* = 0,002), mas com **alta heterogeneidade** (*Q* = 254; *p* < 0,0001; *I*² = 88%; permanecendo *I*² > 79% em todas as análises adicionais) [1, 11, 18]. Ao restringir para estudos de alta qualidade (NOS ≥ 6, *N* = 18), a associação tornou-se estatisticamente não significativa (*d* = 0,28; *p* = 0,09; IC 95% = −0,04–0,59) [19].
* **Efeitos não significativos / nulos:**
  * **IL-1β:** Ausência de associação estatisticamente significativa com TDM (*d* = −0,05; IC 95% = −0,57–0,48; *p* = 0,86), com heterogeneidade extensa (*Q* = 197; *p* < 0,0001; *I*² = 93%) e resultado nulo mantido em estudos de alta qualidade sem antidepressivos (*N* = 9; *d* = −0,36; *p* = 0,29) [1, 12, 19]. Na análise de subgrupos, houve associação significativa apenas em estudos com participantes > 40 anos (*p* < 0,0001) e em estudos de baixa qualidade (*p* = 0,004) [13, 14, 20].
* **Causalidade vs. associação:** **Não houve prova causal.** Os autores explicitam que o trabalho avaliou apenas **evidência observacional e associação transversal** baseada em dosagens únicas, o que impede distinguir inflamação aguda de crônica ou estabelecer relação de causa e efeito [1, 7, 21].

---

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**

* A carga global de incapacidade, mortalidade por suicídio e impacto prognóstico em doenças crônicas do TDM (Whiteford et al., 2013) [22].
* A hipótese inflamatória da depressão (Maes, 1995; Smith, 1991) e os efeitos de citocinas (IL-1β e TNF-α) no desenvolvimento de comportamento doentio (*sickness behaviour*) (Dantzer, 2001; Dantzer et al., 2008) [22, 23].
* Metanálises anteriores sobre marcadores inflamatórios na depressão (Howren et al., 2009; Dowlati et al., 2010; Liu et al., 2012; Hiles et al., 2012b; Valkanova et al., 2013), incluindo a ausência de suporte prévio para IL-10, IL-4, IL-8, IL-2 e IFN-γ [22-25].
* Dados pré-clínicos sobre o papel da IL-6 em comportamentos do tipo depressivo em modelos animais (Chourbaji et al., 2006; Sukoff Rizzo et al., 2012) e passagem de IL-6 periférica pela barreira hematoencefálica murina (Banks et al., 1994) [21, 24, 26].
* Associações longitudinais preditivas de IL-6 e PCR com desenvolvimento futuro de transtornos de humor, relação dose-resposta e associação com resposta terapêutica a antidepressivos, cetamina e terapia anti-TNF-α (Gimeno et al., 2009; Khandaker et al., 2014; Kivimaki et al., 2014; Wium-Andersen et al., 2013; Cattaneo et al., 2013; Yang et al., 2014; Kohler et al., 2014) [24, 27].
* Possíveis papéis de variantes genéticas, alterações cerebrais e trauma na infância na ativação imune relacionada à depressão (Bufalino et al., 2013; Savitz et al., 2013; Tursich et al., 2014) [18].

---

**(C) VEREDITO PADRONIZADO**

**Confirmado**

Todos os dados auditados (58 estudos incluídos; IL-6 com *d* = 0,54; PCR com *d* = 0,47 no resumo e texto de resultados; resultado nulo para IL-1β com *d* = −0,05 e *p* = 0,86; e alta heterogeneidade de *I*² = 88% para TNF-α em TDM) constam exatamente como resultados empíricos próprios desta metanálise cumulativa [1, 8-12].

---

## Ref (5) — McClain et al. (2021)
- **UUID:** `50fd7bbc-271b-481c-8833-64ebe9bd5348`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Depressive symptoms and allostatic load have a bidirectional association among Puerto Rican older adults - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 1.4, 5.2 e 6.3 que, na coorte longitudinal BPRHS de 5 anos (N = 620 idosos porto-riquenhos), sintomas depressivos sublimiares (CES-D 8–15) na linha de base previram maior carga alostática em 5 anos (4,8 vs. 4,3, p < 0,05) via subsistema SNS/SAM (1,0 vs. 0,8, p < 0,05; sem diferença em HPA), enquanto alta carga alostática basal previu maiores sintomas depressivos em 5 anos (19,4 vs. 16,9 pontos no CES-D, p < 0,01), com cada visita sintomática adicional somando 0,2 pontos de AL (p = 0,047).
- **Pergunta:** Todos esses números e direções (N = 620; seguimento de 5 anos; CES-D sublimiar 8–15 prevendo AL 4,8 vs. 4,3 e SNS/SAM 1,0 vs. 0,8 vs. HPA nulo; AL basal alta prevendo CES-D 19,4 vs. 16,9; +0,2 pontos de AL por visita sintomática adicional, p = 0,047) constam exatamente como achados empíricos próprios deste estudo?

**(A) O que os autores mediram e testaram empiricamente neste trabalho**

* **Desenho e inferência:** Estudo de coorte longitudinal observacional (Boston Puerto Rican Health Study, BPRHS) com avaliações na linha de base (2004–2007), aos 2 anos e aos **5 anos** de seguimento, analisado por modelos de regressão linear multinível com intercepto e inclinação aleatórios [1-3]. Os dados demonstram **associações longitudinais** bidirecionais ajustadas por múltiplos confundidores, sem prova experimental de causalidade [3-6].
* **Espécie e amostra (N):** Humanos adultos porto-riquenhos residentes na região metropolitana de Boston (45–75 anos) [1, 2]. Da coorte inicial (n = 1.500), a amostra analítica principal com dados completos na linha de base e aos 5 anos foi de **N = 620** (com subamostras de n = 604 para contagem de CES-D nas 3 visitas e n = 543 para contagem de carga alostática nas 3 visitas) [2, 3].
* **Variáveis medidas:**
  * Sintomas depressivos pela escala CES-D de 20 itens (0–60), categorizada na linha de base em baixa (<8), **sublimiar (8–15)** e provável depressão (⩾16), além de escore contínuo aos 5 anos [1, 7].
  * Carga alostática (AL, escore 0–11) composta por 11 biomarcadores de 5 sistemas fisiológicos: eixo HPA (DHEA-S, cortisol urinário), **SNS** (sistema nervoso simpático: epinefrina e norepinefrina urinárias), inflamação (PCR/CRP), metabólico (circunferência da cintura, HbA1c) e cardiovascular (PAS, PAD, HDL-C, colesterol total, além de pontuação por uso de medicamentos), categorizada na linha de base em baixa (0–2), moderada (3–5) e alta (⩾6) [1, 8].
* **Termo ausente:** A sigla **"SAM"** (sistema simpático-adreno-medular) **NÃO CONSTA NA FONTE**; o estudo avalia e reporta exclusivamente o **SNS** [8, 9].
* **Achados significativos (modelos totalmente ajustados):**
  * CES-D basal sublimiar (8–15) associou-se a maior AL aos 5 anos: média **4,8** (IC 95%: 4,5–5,2) vs. **4,3** (IC 95%: 3,9–4,7) no grupo baixo (<8), p < 0,05 [4, 9, 10].
  * Nos subsistemas da AL, CES-D basal sublimiar associou-se a maior escore de **SNS** (**1,0** [IC 95%: 0,8–1,1] vs. **0,8** [IC 95%: 0,7–0,9] no grupo baixo, p < 0,05) e metabólico (**1,2** [IC 95%: 1,0–1,3] vs. **1,0** [IC 95%: 0,8–1,1], p < 0,05) [9].
  * Cada visita adicional com qualquer sintoma depressivo (sublimiar ou provável depressão) associou-se a aumento de **+0,2** (EP = 0,1) ponto na AL até os 5 anos (**p = 0,047**, n = 604) [3, 11].
  * AL basal alta (⩾6) associou-se a maior escore CES-D aos 5 anos: média **19,4** (IC 95%: 17,6–21,2) vs. **16,9** (IC 95%: 15,3–18,5) na AL moderada (3–5), p < 0,01 [4, 12, 13].
  * Cada visita adicional com AL alta associou-se a aumento de **+0,5** ponto no escore CES-D aos 5 anos (p = 0,04, n = 543) [3, 14].
* **Achados não significativos (nulos):**
  * CES-D basal de provável depressão (⩾16) não se associou significativamente à AL aos 5 anos (**4,5** [IC 95%: 4,2–4,9] vs. 4,3) [4, 9], nem o número de visitas com provável depressão (β = 0,1; EP = 0,1; p = 0,39) [11].
  * O subsistema do **eixo HPA** (assim como inflamação e cardiovascular) apresentou resultado **nulo** para todas as categorias basais de CES-D [9].
  * AL basal baixa (<3) não diferiu significativamente da moderada no CES-D aos 5 anos (**18,5** [IC 95%: 16,5–20,6] vs. 16,9) [4, 12].
  * CES-D e AL testados como exposições contínuas não produziram resultados significativos [7, 8].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**

* Dados epidemiológicos globais e dos EUA sobre prevalência de depressão, incapacidade e barreiras de acesso à saúde mental em minorias [15].
* Estudos prévios (transversais ou em outras populações) ligando depressão, AL e doenças crônicas (doença cardiovascular, diabetes tipo 2, câncer, síndrome metabólica e obesidade) [16-19].
* Mecanismos fisiopatológicos propostos na literatura e não medidos diretamente neste estudo: hiperatividade da amígdala, alterações estruturais em amígdala, hipocampo e córtex pré-frontal, resistência a glicocorticoides, citocinas pró-inflamatórias (IL-1, IL-6, TNF) atravessando ou degradando a barreira hematoencefálica e reatividade plaquetária [17, 19, 20].
* Definições prévias e pontos de corte de biomarcadores, da escala CES-D e achados anteriores da própria coorte BPRHS sobre estresse social e prevalência basal [7, 8, 20, 21].

**(C) VEREDITO PADRONIZADO**

* **Parcial**
* **Justificativa:** Todos os números, direções e resultados nulos auditados constam exatamente como achados empíricos deste estudo longitudinal, mas a sigla "SAM" NÃO CONSTA NA FONTE (que utiliza apenas "SNS") e o desenho observacional estabelece associações longitudinais, não causalidade [1, 4, 5, 8, 9, 11, 12].

---

## Ref (6) — Johnson (2024)
- **UUID:** `a5f878ba-fbd6-4a02-900c-e3a9fa1770b5`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Effect of emotions on learning, memory, and disorders associated with the changes in expression levels: A narrative review - PMC
- **Afirmação no relatório:** O relatório atribui à revisão narrativa (6) que: (a) tristeza, ansiedade e desesperança prejudicam a memória de trabalho e o humor negativo reverte o esquecimento induzido pela recuperação (retrieval-induced forgetting) ao inibir a propagação em redes de memória (Seção 2.1); (b) o hemisfério direito associa-se a emoções negativas e o esquerdo a positivas (Seção 4.1); e (c) estudos com gêmeos indicam ~37% de herdabilidade para TDM e ligação ao cromossomo 15q25–q26 (Seção 3.5).
- **Pergunta:** Essas três afirmações (prejuízo da memória de trabalho por tristeza/ansiedade/desesperança e reversão do retrieval-induced forgetting no humor negativo; lateralização hemisfério direito negativo vs. esquerdo positivo; herdabilidade de ~37% para TDM e cromossomo 15q25–q26) constam na fonte? São citações secundárias de outros estudos na revisão narrativa ou achados próprios?

**(A) O que os autores mediram/testaram empiricamente neste trabalho**
* **Desenho do estudo:** Trata-se exclusivamente de uma revisão narrativa (*narrative review*) assinada por uma única autora (Jaivarsini Johnson), sem coleta ou análise de dados primários [1-4].
* **Espécie / Amostra (N):** NÃO CONSTA NA FONTE (nenhum experimento próprio ou amostra empírica foi recrutado ou testado pela autora).
* **Variáveis, números exatos e direção dos efeitos:** NÃO CONSTA NA FONTE (não há medições originais, testes estatísticos próprios, nem demonstração empírica de causalidade ou associação pela autora).

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**
* **Memória de trabalho (tristeza/ansiedade/desesperança) e reversão do *retrieval-induced forgetting*:** Na Discussão, o texto afirma que a memória de trabalho foca principalmente em humor e emoções, relatando experimentos segundo os quais emoções negativas como tristeza, ansiedade e desesperança levam à dificuldade na execução de tarefas complexas e à redução do fluxo de atividades, em contraste com emoções positivas como felicidade e prazer (citando Pekrun, 2011) [3, 5]. Na mesma subseção, afirma que o humor negativo reverte o esquecimento induzido pela recuperação (*retrieval-induced forgetting*) por inibir a propagação das redes de memória envolvidas, enquanto emoções positivas promovem a facilitação induzida pela recuperação (citando Lewandowsky, 2016) [3, 6].
* **Lateralização hemisfério direito (negativo) vs. esquerdo (positivo):** Na Introdução, o texto afirma que o hemisfério direito do cérebro é responsável por regular emoções negativas e o hemisfério esquerdo por regular emoções positivas (parágrafo com referência a Min et al., 2022) [5, 7]. Na Discussão, acrescenta que um amplo espectro de estudos mostra variações na lateralização conforme sexo, humor, sono, consciência da situação e estresse (citando Tyng et al., 2017) [6, 8].
* **Herdabilidade de ~37% para TDM e cromossomo 15q25-q26:** Na Discussão (subseção sobre transtorno depressivo maior), o texto relata uma estimativa aproximada de 37% de herdabilidade baseada em estudos de concordância entre gêmeos monozigóticos e dizigóticos, além de mencionar evidências que ligam o cromossomo 15q25-q26 à depressão recorrente de início precoce, ressalvando que o risco atribuível populacional foi mínimo (citando Kupfer et al., 2012) [9, 10].

**(C) VEREDITO PADRONIZADO**
`Citação secundária`
Todas as três afirmações constam explicitamente no artigo, mas exclusivamente como citações secundárias de estudos anteriores sintetizados em uma revisão narrativa sem achados empíricos próprios [1, 3, 7, 9].

🔎 Deseja auditar diretamente alguma das referências primárias citadas (como Kupfer et al. ou Min et al.) no restante do notebook ou por pesquisa na web?

---

## Ref (7) — Homagain & Ehgoetz Martens (2023)
- **UUID:** `07fd4b1f-d3c7-4322-863e-d930dc625b94`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Emotional states affect steady state walking performance - PMC
- **Afirmação no relatório:** O relatório afirma nas Seções 1.3 e 3.1 que, em experimento controlado de marcha em RV (n = 23 adultos jovens saudáveis), a tristeza aguda teve prazer 1,61 ± 1,37 e alerta 4,96 ± 2,74 (menor que medo 6,7 ± 2,14, p = 0,027), reduziu a velocidade da marcha em estado estacionário (113,91 ± 17,35 cm/s vs. neutro 122,11 ± 17,99 cm/s, p = 0,00493) e encurtou o comprimento do passo (61,68 ± 6,64 cm vs. neutro 64,58 ± 6,40 cm, p = 0,02), com tempo de passo 0,55 ± 0,04 s e apoio 0,68 ± 0,06 s.
- **Pergunta:** Todos esses valores exatos (n = 23; prazer 1,61 ± 1,37; alerta 4,96 ± 2,74 vs. medo 6,7 ± 2,14; velocidade da marcha 113,91 vs. 122,11 cm/s; comprimento do passo 61,68 vs. 64,58 cm; tempo de passo 0,55 s e apoio 0,68 s) constam exatamente como achados empíricos próprios dos autores?

**(A) O que os autores mediram e testaram empiricamente neste trabalho**

* **Desenho e amostra:** Estudo experimental intra-sujeitos com medidas repetidas em adultos jovens saudáveis sem experiência em atuação, recrutados na Universidade de Waterloo [1-3]. Foram recrutados 36 participantes, mas a análise final utilizou um subconjunto de **n = 23** (16 mulheres, 69,5%; 7 homens, 30,5%; idade média de 24 anos, variação de 20 a 32 anos; altura média de 166 cm) que relatou explicitamente ter sentido todas as emoções-alvo [2, 4, 5].
* **Protocolo e variáveis:** Após 3 tentativas basais em condição neutra (6 passagens em tapete de sensores de pressão de 6 m, com 1 m antes e 1 m depois, totalizando 8 m por passagem e 48 m no total), os participantes assistiram a vídeos imersivos 360° em realidade virtual (HTC Vive) em 5 blocos pseudo-randomizados (felicidade, excitação, tristeza, medo e raiva, com emoções positivas sempre antes das negativas) [3, 4, 6, 7]. Avaliaram prazer, alerta e dominância pelo Self-Assessment Manikin (SAM) pré e pós-caminhada, e caminharam sem o visor sobre o tapete Zeno Walkway [3, 8, 9]. Foram analisados 11 parâmetros espaçotemporais da marcha em 4 domínios: ritmo espacial/velocidade (pace), ritmo temporal (rhythm), variabilidade (%CV) e controle postural [9-11].
* **Números exatos verificados nos resultados próprios (Tabelas 1, 3 e 5):**
  * Amostra analisada: **n = 23** [2, 4, 12].
  * Escores SAM na tristeza: prazer **1,61 ± 1,37** e alerta **4,96 ± 2,74** [12].
  * Escore SAM de alerta no medo: **6,7 ± 2,14** (diferença significativa em relação à tristeza, p = 0,027) [12, 13].
  * Velocidade da marcha: **113,91** (DP 17,35) cm/s na tristeza vs. **122,11** (DP 17,99) cm/s na condição neutra (efeito principal p < 0,001; pós-hoc tristeza vs. neutro p = 0,00493) [10, 11, 14].
  * Comprimento do passo: **61,68** (DP 6,64) cm na tristeza vs. **64,58** (DP 6,40) cm na condição neutra (efeito principal p < 0,001; pós-hoc tristeza vs. neutro p = 0,02) [10, 11, 15].
  * Tempo de passo na tristeza: **0,55** (DP 0,04) s (vs. 0,53 ± 0,04 s no neutro; efeito principal p < 0,001) [10, 11, 16].
  * Tempo de apoio (stance time) na tristeza: **0,68** (DP 0,06) s (vs. 0,66 ± 0,06 s no neutro; efeito principal p < 0,001) [10, 11, 17].
* **Direção dos efeitos significativos vs. não significativos:**
  * *Significativos:* No domínio de velocidade/pace, a tristeza reduziu significativamente o comprimento do passo (vs. neutro, raiva e excitação) e a velocidade da marcha (vs. neutro e todas as demais emoções) [14, 15]. No domínio temporal/rhythm, a tristeza apresentou maior tempo de passo, tempo de apoio e tempo de balanço (0,41 ± 0,02 s) em comparação a medo, raiva e excitação, porém **sem diferença significativa em relação à condição neutra** [8, 11, 16-18]. Excitação e medo reduziram o tempo de passo em relação ao neutro, e a excitação reduziu o tempo de apoio em relação ao neutro [8, 16-18].
  * *Não significativos:* Não houve diferença significativa entre emoções no controle postural (largura do passo, p = 0,67) nem em nenhuma medida de variabilidade (%CV do comprimento do passo p = 0,09; tempo de passo p = 0,52; velocidade p = 0,32; largura do passo p = 0,32; tempo de balanço p = 0,56) [11, 19, 20].
* **Causalidade vs. associação:** Trata-se de um desenho experimental intra-sujeitos com manipulação ativa da indução emocional por vídeos em realidade virtual para testar efeitos sobre a marcha [1, 3, 6]. Entretanto, a ordem não foi totalmente randomizada (neutro sempre primeiro; emoções positivas sempre antes das negativas) e 13 dos 36 participantes foram excluídos pós-coleta com base no autorrelato emocional, o que restringe a inferência causal estrita às condições experimentais analisadas [5-7].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**

* Alterações da marcha na depressão maior e em transtornos de humor, incluindo a redução de ~0,23 m/s na velocidade da marcha em pacientes deprimidos (Lemke et al.) e dados de Radovanović et al., Sanders & Gillig, Michalak et al. e Mouchet-Mages & Baylé [21, 22].
* Aumento da variabilidade da marcha associado à ansiedade na doença de Parkinson (Ehgoetz Martens et al.), depressão e variabilidade do tempo de balanço (Dragašević-Mišković et al.) e neurocircuitaria de medo e ansiedade (Shin & Liberzon, Beckers et al.) [1, 20, 21].
* Resultados prévios sobre iniciação da marcha e marcha estacionária com imagens (IAPS), recordação autobiográfica ou música, frequentemente em amostras com atores profissionais (Naugle et al., Stins & Beek, Gélat et al., Fawver et al., Roether et al., Halovic & Kroos, Barliya et al., Park et al.) [23-25].
* O modelo de 5 fatores da marcha (Lord et al.), a validação prévia dos vídeos 360° em realidade virtual (Marín-Morales et al., Higuera-Trujillo et al., Li et al., Kim et al.) e achados sobre dupla tarefa e ruminação em jovens vs. idosos (Hollman et al., Yogev-Seligmann et al., Thomsen, Iqbal & Dar) [9, 20, 26, 27].

**(C) VEREDITO PADRONIZADO**

**Confirmado**: Todos os valores numéricos exatos auditados (n = 23; prazer 1,61 ± 1,37 e alerta 4,96 ± 2,74 na tristeza vs. alerta 6,7 ± 2,14 no medo; velocidade 113,91 vs. 122,11 cm/s; comprimento do passo 61,68 vs. 64,58 cm; tempo de passo 0,55 s e tempo de apoio 0,68 s na tristeza) constam literalmente nas Tabelas 1, 3 e 5 como achados empíricos próprios dos autores, cabendo apenas observar que tempo de passo e tempo de apoio na tristeza não diferiram significativamente da condição neutra [4, 11, 12, 18].

---

## Ref (8) — Chu et al. (2023)
- **UUID:** `a0f2b39f-5007-4e44-b333-a57c81bf16cc`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Excess body weight and specific types of depressive symptoms: Is there a mediating role of systemic low-grade inflammation? - PMC
- **Afirmação no relatório:** O relatório atribui à fonte (8) que: (a) na coorte prospectiva ELSA de 10 anos (N = 4.942), obesidade (IMC ≥ 30) previu sintomas depressivos somáticos (OR = 1,511, p < 0,001), mas não tristeza cognitivo-afetiva (OR = 1,009, p = 0,931), com PCR sérica mediando 14,92% do efeito e 38,26% dos adultos obesos com PCR 3–10 mg/L (Seções 5.1 e 6.3); e (b) padrões alimentares mediterrâneos associam-se a ~33% menor risco de depressão (Seção 4.2 Nota).
- **Pergunta:** Os achados da coorte ELSA (N = 4.942; 10 anos; IMC ≥ 30 prevendo sintomas somáticos OR = 1,511 vs. cognitivo-afetivos OR = 1,009; mediação de 14,92% pela PCR; 38,26% de obesos com PCR 3–10 mg/L) e a afirmação de ~33% menor risco de depressão com dieta mediterrânea constam na fonte? Quais são achados empíricos próprios da coorte e quais são citações secundárias (ou não constam)?

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho

* **Desenho e amostra:** Estudo de coorte prospectivo observacional com dados do *English Longitudinal Study of Ageing* (ELSA), em humanos adultos com idade ≥ 50 anos residentes na Inglaterra (amostra analítica final **N = 4.942**; média de idade 64,00 ± 8,51 anos; 54,84% mulheres) [1-3].
* **Variáveis e linha do tempo (10 anos):** O índice de massa corporal (IMC) e as covariáveis foram medidos na linha de base (onda 4, 2008/09) [1, 2]. A proteína C-reativa (PCR) sérica foi dosada 4 anos depois (onda 6, 2012/13), após exclusão de indivíduos com PCR ≥ 10 mg/L [2, 4]. Os sintomas depressivos foram avaliados 10 anos após a linha de base (onda 9, 2018/19) pela escala CES-D de 8 itens (escore geral ≥ 4 e domínios cognitivo-afetivo e somático pelo tercil superior, CES-D ≥ 2) [1, 2, 5].
* **Prevalência de PCR elevada na obesidade:** Na onda 6, **549 participantes com obesidade (38,26%)** apresentaram níveis de PCR entre 3 e 10 mg/L [3].
* **Efeitos significativos (associações ajustadas no Modelo 4):**
  * **Obesidade (IMC ≥ 30 kg/m² vs. peso normal, N = 2.753):** Associada a maior risco de **sintomas somáticos** elevados (**OR = 1,511**; IC 95%: 1,229 a 1,858; p < 0,001) [6, 7] e a maiores níveis de PCR (B = 0,318; p < 0,001) [8, 9].
  * **Excesso de peso corporal combinado (sobrepeso + obesidade, IMC ≥ 25 kg/m² vs. peso normal, N = 4.942):** Associado a maior risco de **sintomas somáticos** elevados (**OR = 1,231**; IC 95%: 1,029 a 1,473; p = 0,023) [6, 10] e a maiores níveis de PCR (B = 0,201; p < 0,001) [8, 11].
  * **PCR (onda 6) prevendo sintomas (onda 9):** Níveis mais altos de PCR associaram-se a **sintomas somáticos** elevados (**OR = 1,156**; IC 95%: 1,061 a 1,259; p = 0,001) [12, 13].
  * **Mediação pela PCR:** A PCR atuou como mediadora parcial explicando **14,92%** da associação entre **excesso de peso corporal combinado** e sintomas somáticos (efeito indireto β = 0,004; IC 95%: 0,001 a 0,006) [14, 15].
* **Efeitos NÃO significativos (Modelo 4):**
  * **Obesidade (IMC ≥ 30):** Não houve associação significativa com **sintomas cognitivo-afetivos** (**OR = 1,129**; IC 95%: 0,902 a 1,414; p = 0,289) nem com sintomas depressivos gerais (OR = 1,241; IC 95%: 0,969 a 1,589; p = 0,087) [7]. Na análise de mediação principal para obesidade isolada, não houve efeito indireto significativo da PCR sobre os sintomas somáticos (β = 0,004; IC 95%: −0,000 a 0,010) [15, 16].
  * **Excesso de peso corporal combinado (sobrepeso + obesidade):** Não houve associação significativa com **sintomas cognitivo-afetivos** (**OR = 1,009**; IC 95%: 0,831 a 1,223; p = 0,931) nem com sintomas gerais (OR = 1,101; IC 95%: 0,889 a 1,364; p = 0,379) [6, 10].
  * **Sobrepeso isolado (25 ≤ IMC < 30 kg/m²):** Não se associou a nenhum desfecho depressivo (geral OR = 1,011; cognitivo-afetivo OR = 0,932; somático OR = 1,067; todos com p > 0,51) [7].
  * **PCR (onda 6):** Não se associou a sintomas depressivos gerais (OR = 1,047; p = 0,383) nem cognitivo-afetivos (OR = 0,985; p = 0,756) [12, 13].
* **Causalidade vs. associação:** **Não houve prova causal, apenas associação/mediação estatística.** Os autores declaram explicitamente que a inferência causal não é possível devido à natureza observacional do estudo e porque a PCR não atravessa a barreira hematoencefálica [17].

---

### (B) O que é apenas citação secundária ou não consta na fonte

* **Dieta mediterrânea e menor risco de depressão (citação secundária):** Na Discussão (seção de limitações), os autores mencionam que a coorte ELSA **não** possui informações sobre padrões alimentares específicos, como a dieta mediterrânea, citando estudos externos que a associaram a perda de peso (Esposito et al., 2011), redução de marcadores inflamatórios (Luciano et al., 2012) e menor risco de depressão (Lassale et al., 2019) [17].
* **Percentual de "~33% menor risco de depressão" com dieta mediterrânea:** **NÃO CONSTA NA FONTE** (o artigo cita apenas um "menor risco de depressão" segundo Lassale et al., 2019, sem informar nenhuma porcentagem) [17].
* **Atribuição incorreta de valores da própria coorte:** O valor **OR = 1,009** refere-se ao grupo combinado de **excesso de peso corporal** (sobrepeso + obesidade) para sintomas cognitivo-afetivos, e não ao grupo IMC ≥ 30 (cujo OR é **1,129**) [7, 10]. Da mesma forma, a mediação de **14,92%** pela PCR foi estatisticamente significativa para o **excesso de peso corporal combinado**, enquanto para a obesidade isolada não houve efeito indireto significativo na análise principal [14-16].

---

### (C) VEREDITO PADRONIZADO

**`Parcial`**

Os dados da coorte ELSA (N = 4.942, 10 anos, OR = 1,511 para IMC ≥ 30 em sintomas somáticos, 38,26% de obesos com PCR entre 3 e 10 mg/L e mediação de 14,92%) constam empiricamente na fonte, porém a afirmação atribui incorretamente à obesidade isolada (IMC ≥ 30) o OR = 1,009 e a mediação de 14,92% (que pertencem ao excesso de peso combinado), além de o dado de "~33% menor risco" com dieta mediterrânea não constar no texto, havendo apenas citação secundária sem percentual [3, 7, 10, 15, 17].

---

## Ref (9) — Ren & Xiao (2023)
- **UUID:** `b2ecdecb-4e18-4a60-874a-5d3b3bea87d5`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Exercise for Mental Well-Being: Exploring Neurobiological Advances and Intervention Effects in Depression - PMC
- **Afirmação no relatório:** O relatório atribui à fonte (9) que exercício aeróbico (3–5x/semana, ex. ciclismo a 70–80% HRR ou corrida a 40–65% HRR), treino resistido (2–3x/semana) e yoga mindfulness (90 min/semana) reduzem sintomas depressivos e citocinas (TNF-α, IL-6, PCR), ativam PGC-1α/KAT1–4 muscular para converter KYN em KYNA, aumentam irisina/BDNF e osteocalcina não carboxilada (ucOCN) óssea, com controvérsia sobre a origem tecidual da irisina circulante (Seções 4.2, 6.4 e 7.2).
- **Pergunta:** Esses protocolos específicos (3–5x/semana, 70–80% HRR ciclismo, 40–65% HRR corrida, 2–3x/semana resistido, 90 min/semana yoga mindfulness) e mecanismos (PGC-1α/KAT1–4, irisina/BDNF, ucOCN reduzindo IL-6/CRP/TNF-α, controvérsia da origem tecidual da irisina) constam na revisão? Trata-se exclusivamente de citações secundárias de estudos humanos e/ou pré-clínicos?

### (A) O que os autores mediram/testaram empiricamente neste trabalho
* **Desenho do estudo:** Revisão narrativa da literatura baseada exclusivamente em estudos já publicados, sem coleta de dados primários ou experimentação própria [1-3].
* **Espécie/Amostra (N), variáveis e números exatos:** NÃO CONSTA NA FONTE (os autores declaram que aprovações éticas, consentimento informado e disponibilidade de dados não se aplicam ao artigo) [3].
* **Prova causal vs. associação:** Não há teste empírico nem prova causal produzida pelos autores; os próprios autores afirmam que a heterogeneidade dos métodos dos estudos revisados dificulta generalizar os resultados e estabelecer relações causais entre exercício e alívio dos sintomas depressivos [2].

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão
* **Protocolo 3–5x/semana:** Citado de forma secundária no resumo como recomendação geral para exercício aeróbico de intensidade média a alta e, na revisão, por meio de um ensaio clínico randomizado pequeno (N = 23) no qual pacientes que se exercitaram 3 a 5 vezes por semana (30 min por sessão) tiveram maior redução no Inventário de Depressão de Beck do que os que se exercitaram 1 vez por semana [1, 4].
* **Protocolo 70–80% HRR ciclismo:** Citado de forma secundária na Tabela 1 (estudo humano de Dilorenzo et al., 1999: ciclismo a 70–80% HRR, 4 vezes por semana, por 12 semanas, com redução significativa nos escores do Inventário de Depressão de Beck mantida após 1 ano) [5].
* **Protocolo 40–65% HRR corrida:** Citado de forma secundária na Tabela 1 (estudo humano de Olson et al., 2017: corrida a 40–65% HRR, 3 vezes por semana, por 8 semanas, com melhora no controle cognitivo, sintomas depressivos e ruminação) [5].
* **Protocolo 2–3x/semana resistido:** Citado de forma secundária em estudos humanos distintos, incluindo ensaio com idosos divididos em treino resistido 1x, 2x ou 3x por semana (com menor declínio na qualidade de vida nos grupos 2x e 3x em comparação a 1x) e estudos na Tabela 1 com frequência de 2x por semana ou 3x por semana [4, 5].
* **Protocolo 90 min/semana yoga mindfulness:** A duração exata "90 min/semana" NÃO CONSTA NA FONTE; o texto cita de forma secundária o ensaio clínico em humanos com doença de Parkinson de Kwok et al. (2019) sobre *mindfulness yoga*, descrevendo na Tabela 1 a prescrição como 90 min por sessão por 8 semanas, sem informar a frequência semanal [5, 6].
* **Mecanismo PGC-1α/KAT1–4:** Citado de forma secundária a partir de estudo humano (exercício aeróbico aumentando PGC-1α e KAT1–4 no músculo esquelético de indivíduos saudáveis) e pré-clínico em camundongos selvagens (corrida voluntária aumentando PGC-1α e KAT1, 3 e 4 muscular e KYNA plasmático) [7].
* **Mecanismo irisina/BDNF:** Citado de forma secundária em estudos pré-clínicos com camundongos (exercício aumentando FNDC5 e BDNF no músculo esquelético e no hipocampo, e ativação hepática de FNDC5 elevando BDNF hipocampal) e em dado humano observacional (irisina plasmática maior em praticantes regulares de exercício versus sedentários) [7].
* **Mecanismo ucOCN reduzindo IL-6/CRP/TNF-α:** Citado de forma secundária em modelos pré-clínicos/experimentais (aumento de ucOCN inibindo mRNA de IL-6, IL-18 e TNF-α, além de reduzir mRNA e proteína de IL-6 e IL-8 no hipocampo) e em estudo humano com universitários com sintomas depressivos após 8 semanas de exercício aeróbico (aumento de ucOCN com correlação negativa significativa com a redução sérica de TNF-α e CRP) [8].
* **Controvérsia da origem tecidual da irisina:** Consta explicitamente no texto da revisão como síntese da literatura, apontando que existem múltiplas fontes de irisina circulante no sangue e que ainda não foi comprovado se a elevação induzida pelo exercício provém principalmente do músculo esquelético, do tecido adiposo ou de outros tecidos [7].
* **Natureza das fontes:** Todos os protocolos e mecanismos descritos na revisão provêm exclusivamente de citações secundárias de estudos em humanos e/ou modelos pré-clínicos [4, 5, 7-9].

### (C) VEREDITO PADRONIZADO
**`Citação secundária`**
Todos os mecanismos e protocolos listados aparecem exclusivamente como citações secundárias de estudos humanos e pré-clínicos dentro de uma revisão narrativa sem dados empíricos próprios, com a ressalva de que o protocolo de *mindfulness yoga* é registrado como 90 min por sessão, e não 90 min/semana [1, 2, 4, 5, 7, 8].

---

## Ref (11) — Wu et al. (2023)
- **UUID:** `2781e021-37ee-43e7-b336-6cb97564c3b5`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Frontiers | Heart rate variability status at rest in adult depressed patients: a systematic review and meta-analysis
- **Afirmação no relatório:** O relatório atribui à metanálise (11) (43 estudos; N = 2.359 deprimidos vs. 3.547 controles) redução significativa de SDNN (g = −0,87), RMSSD (g = −0,51), PNN50 (g = −0,43), HF (g = −0,51) e LF (g = −0,34), razão LF/HF nula em 31 estudos (g = −0,05, p = 0,682) e viés de publicação em RMSSD (p = 0,009) (Seções 5.1, 7.2 e 9.2).
- **Pergunta:** Todos esses números exatos (43 estudos; 2.359 deprimidos vs. 3.547 controles; Hedges' g para SDNN −0,87, RMSSD −0,51, PNN50 −0,43, HF −0,51, LF −0,34; LF/HF em 31 estudos g = −0,05, p = 0,682; viés de publicação em RMSSD p = 0,009) constam exatamente como resultados próprios desta metanálise?

**(A) O que os autores mediram e testaram empiricamente neste trabalho**

*   **Desenho:** Revisão sistemática e metanálise (seguindo as diretrizes PRISMA) de estudos caso-controle (ensaios controlados) publicados entre 2000 e 2021, com busca realizada até dezembro de 2022 em sete bases de dados (CNKI, WanFang, VIP, PubMed, Web of Science, Science Direct e Cochrane Library) [1-4]. A qualidade foi avaliada pela escala EPHPP e a síntese estatística utilizou modelo de efeitos aleatórios no software Stata 14.0 [1, 5, 6].
*   **Espécie e amostra (N):** Humanos adultos (estudos em animais foram excluídos) [3, 7, 8]. Foram incluídos 43 estudos (22 em chinês e 21 em inglês; 24 com participantes chineses e 19 de outros países), totalizando 2.359 participantes no grupo com depressão e 3.547 no grupo controle saudável [4, 9].
*   **Variáveis:** Índices de variabilidade da frequência cardíaca (HRV) em repouso no domínio do tempo (SDNN, RMSSD, PNN50) e no domínio da frequência (LF, HF, razão LF/HF) [3, 8].
*   **Números exatos e direção dos efeitos significativos (valores menores no grupo deprimido vs. controles):**
    *   **SDNN** (26 estudos): *Hedges' g* = −0,87 (IC 95%: −1,14 a −0,60; Z = −6,254; p < 0,001; heterogeneidade I² = 90,8%, Q25 = 270,84, p < 0,001) [4, 9, 10].
    *   **RMSSD** (28 estudos): *Hedges' g* = −0,51 (IC 95%: −0,69 a −0,33; Z = −5,525; p < 0,001; I² = 82,2%, Q27 = 151,63, p < 0,001) [4, 9, 11].
    *   **PNN50** (13 estudos): *Hedges' g* = −0,43 (IC 95%: −0,59 a −0,27; Z = −5,245; p < 0,001; I² = 61,4%, Q12 = 31,13, p = 0,002) [4, 9, 12].
    *   **LF** (27 estudos): *Hedges' g* = −0,34 (IC 95%: −0,55 a −0,13; Z = −3,104; p = 0,002; I² = 85,7%, Q26 = 181,54, p < 0,001) [4, 9, 13].
    *   **HF** (31 estudos): *Hedges' g* = −0,51 (IC 95%: −0,69 a −0,33; Z = −5,669; p < 0,001; I² = 82,5%, Q30 = 170,96, p < 0,001) [4, 9, 14].
*   **Efeito não significativo:**
    *   **LF/HF** (31 estudos): *Hedges' g* = −0,05 (IC 95%: −0,27 a 0,18; Z = −0,410; p = 0,682; I² = 88,8%, Q30 = 266,69, p < 0,001), sem diferença significativa entre os grupos [4, 9, 15].
*   **Viés de publicação (teste de Egger):** Houve viés de publicação significativo apenas para **RMSSD** (p = 0,009), porém a simulação de 8 estudos pelo método *trim and fill* manteve a direção e a significância do efeito (*Hedges' g* = −0,718; IC 95%: −0,907 a 0,528; p < 0,001) [16]. Não houve viés significativo para SDNN (p = 0,419), PNN50 (p = 0,416), LF (p = 0,511), HF (p = 0,108) e LF/HF (p = 0,263) [16].
*   **Causalidade vs. associação:** Não houve prova causal. Os autores sintetizaram dados observacionais de estudos caso-controle clínicos (sem randomização ou cegamento na maioria dos trabalhos incluídos), estabelecendo apenas diferenças grupais e associação entre depressão e redução de métricas de HRV em repouso [1, 17, 18].

**(B) O que é apenas citação secundária de outros autores na introdução ou discussão**

*   Dados epidemiológicos da depressão (prevalência de 11,7% na China e estimativa da OMS de mais de 300 milhões de afetados no mundo) [17, 19].
*   Relação bidirecional entre depressão e doenças cardiovasculares, risco de insuficiência cardíaca, mortalidade cardiovascular e declaração da American Heart Association de 2014 [19, 20].
*   Mecanismos fisiopatológicos atribuídos à literatura prévia: hiperatividade do eixo hipotálamo-hipófise-adrenal (HPA), elevação de catecolaminas plasmáticas e correlação da redução da HRV com glicemia de jejum, cortisol urinário noturno e citocinas pró-inflamatórias [19, 21].
*   Resultados de metanálises e estudos anteriores sobre HRV na depressão (como Koch et al., Wang et al., Kemp et al., Brown et al., Catrambone, Ngampramuan e Udupa), bem como o debate sobre as limitações fisiológicas da razão LF/HF e propostas alternativas como LF-HF [21-23].

**(C) VEREDITO PADRONIZADO**

`Confirmado`: Todos os valores listados (43 estudos; 2.359 deprimidos vs. 3.547 controles; *Hedges' g* de −0,87 para SDNN, −0,51 para RMSSD, −0,43 para PNN50, −0,51 para HF e −0,34 para LF; LF/HF em 31 estudos com g = −0,05 e p = 0,682; e viés de publicação em RMSSD com p = 0,009) constam exatamente como resultados próprios desta metanálise [4, 9-16].

---

## Ref (12) — Krempel et al. (2023)
- **UUID:** `958720f0-7c43-4ac5-a099-0037b8508b7e`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Heart Rate Variability, Autonomic Reactivity, and Emotion Regulation during Sadness Induction in Somatic Symptom Disorder - PMC
- **Afirmação no relatório:** O relatório atribui ao estudo (12) (N = 84; SSD n = 39 vs. controles n = 39) declínio progressivo de energia subjetiva (p ≤ 0,001), elevação de ruminação (ηp² = 0,23), déficit de aceitação (ηp² = 0,29) e reavaliação (ηp² = 0,07), maior supressão expressiva (ηp² = 0,05), tabagismo (30,2% vs. 9,8%), queda/rebote fásico de lnSDNN nos controles (p = 0,008) vs. resposta embotada e elevação tardia na recuperação em SSD (p < 0,001), 77% com dor predominante e correlação negativa de lnSDNN/lnLF com gravidade somática (ρ = −0,36 a −0,40) (Seções 1.3, 2.1, 3.1, 5.1 e 6.1).
- **Pergunta:** Verifique os números amostrais (por que o relatório cita N = 84 junto com SSD n = 39 vs. controles n = 39, cuja soma é 78?) e confirme se todos os demais dados (queda de energia p ≤ 0,001; ruminação ηp² = 0,23; aceitação ηp² = 0,29; reavaliação ηp² = 0,07; supressão ηp² = 0,05; tabagismo 30,2% vs. 9,8%; lnSDNN controles p = 0,008 vs. SSD p < 0,001; 77% dor; ρ = −0,36 a −0,40) constam exatamente como achados empíricos próprios do artigo.

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho

* **Desenho e amostra:** Estudo caso-controle observacional (comparação entre grupos diagnósticos segundo o DSM-5, pareados por idade e sexo) combinado a um paradigma experimental intra-sujeitos de indução de tristeza por clipes de filme sem áudio (linha de base, indução emocional e recuperação) em adultos humanos (18 a 65 anos) [1-3].
* **Explicação da discrepância amostral (N = 84 vs. 78):** O resumo menciona 44 participantes com Transtorno de Sintomas Somáticos (SSD) e 41 controles sem SSD (non-SSD) [4], mas os conjuntos de dados completos para questionários basais, Escala Visual Analógica (VAS) e HRV basal totalizaram **N = 84** (**SSD n = 43** vs. **non-SSD n = 41**), número usado nas Tabelas 1 e 2 [3, 5, 6]. Para as análises de reatividade e recuperação da variabilidade da frequência cardíaca (HRV) na Tabela 4, os autores excluíram participantes em uso de medicação cardiovascular (**SSD n = 4**; **non-SSD n = 2**), resultando em **SSD n = 39** vs. **non-SSD n = 39** (soma = **78**) [3, 7]. (Para o SAM, havia dados de n = 42 SSD e n = 39 non-SSD, com exclusão de 3 outliers nas escalas SAM/VAS [3, 8]).
* **Características clínicas e tabagismo:** No grupo SSD, **77%** apresentavam predomínio de dor (especificador do DSM-5) e 52,3% tinham comorbidade psiquiátrica [9]. O consumo de tabaco foi significativamente maior no grupo SSD (**30,2%**, n = 13) do que nos controles (**9,8%**, n = 4; \\(\chi^2(1) = 5,45, p = 0,02\\)) [5, 10].
* **Regulação emocional autorrelatada (HFERST, n = 43 vs. 41):** A MANOVA mostrou efeito significativo de grupo (\\(F(8, 76) = 10,21, p < 0,001, \eta_p^2 = 0,52\\)) [6]. Nos testes univariados, o grupo SSD apresentou significativamente maior **ruminação** (\\(p = 0,00, \eta_p^2 = 0,23\\)) e **supressão expressiva** (\\(p = 0,04, \eta_p^2 = 0,05\\)), além de menor **aceitação** (\\(p = 0,00, \eta_p^2 = 0,29\\)) e **reavaliação** (\\(p = 0,01, \eta_p^2 = 0,07\\)) [6]. Não houve diferença significativa em resolução de problemas (\\(p = 0,35\\)), supressão de experiência (\\(p = 0,21\\)), evitação (\\(p = 0,12\\)) ou suporte social (\\(p = 0,24\\)) [6].
* **HRV em repouso e reatividade/recuperação (n = 39 vs. 39):**
  * *Não significativos:* Não houve diferença significativa entre grupos na HRV em repouso basal (lnRMSSD, lnSDNN, lnLF, lnHF; \\(0,09 \le ps \le 0,14\\)) [11, 12], nem efeito de grupo ou interação em lnRMSSD, lnLF e lnHF durante o experimento [7].
  * *Significativos (apenas lnSDNN):* Houve efeito de tempo (\\(p = 0,045\\)) e interação grupo \\(\times\\) tempo (\\(p = 0,04\\)) para lnSDNN [7]. Nos testes *post hoc*, os **controles** reduziram lnSDNN da linha de base à indução (\\(p = 0,03\\)) e apresentaram aumento significativo da indução à recuperação (**\\(p = 0,008\\)**, \\(d = -0,40\\)) [13]. Já o grupo **SSD** não mudou significativamente da linha de base à indução (\\(p = 0,18\\)) nem da indução à recuperação (\\(p = 0,02\\), acima do limiar de Bonferroni \\(\alpha = 0,01\\)), mas apresentou aumento significativo da linha de base à recuperação (**\\(p < 0,001\\)**, \\(d = -0,59\\)) [3, 13].
* **Estados subjetivos (energia na VAS):** Houve efeito de tempo (\\(p < 0,001, \eta_p^2 = 0,07\\)) e de grupo (\\(p = 0,008, \eta_p^2 = 0,09\\)) [8, 14]. O grupo SSD relatou **queda significativa de energia** da linha de base passando pela indução até a recuperação (**\\(ps \le 0,001\\)**), com nível inferior ao dos controles na recuperação (\\(p = 0,001\\)), enquanto os controles não mudaram (\\(ps > 0,11\\)) [14].
* **Correlações e natureza da inferência:** As correlações de Spearman na linha de base no grupo SSD mostraram **associação negativa** (sem prova causal) entre gravidade de sintomas somáticos e HRV: SOMS-7 com lnSDNN (**\\(\rho = -0,36, p = 0,02\\)**) e lnLF (**\\(\rho = -0,39, p = 0,01\\)**), e PHQ-15 com lnSDNN (**\\(\rho = -0,36, p < 0,05\\)**) e lnLF (**\\(\rho = -0,40, p < 0,05\\)**) [15]. Não houve correlações significativas com SSD-12, depressão (PHQ-9) ou ansiedade (GAD-7) [15, 16]. Não há prova causal para a relação entre SSD, regulação emocional e HRV (apenas manipulação experimental da tristeza aguda e associações/diferenças observacionais entre grupos) [2, 16, 17].

---

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão

* Nenhum dos valores numéricos auditados na pergunta é citação secundária; todos provêm dos dados empíricos do próprio artigo [5-7, 9, 13-15].
* São citações secundárias apenas o referencial teórico e achados prévios da literatura, como a prevalência de SSD na Alemanha (8,9%) [18], o Modelo de Integração Neurovisceral [19, 20], revisões/meta-análises anteriores sobre regulação emocional e HRV em transtornos somatoformes/SSD [21-26] e estudos prévios sobre eficácia de intervenções como ENCERT e biofeedback de HRV [27].

---

### (C) VEREDITO PADRONIZADO

**`Confirmado`** — Todos os números amostrais (N = 84 nos questionários/características basais e n = 39 vs. 39 após exclusão de 6 usuários de medicação cardiovascular para HRV), tamanhos de efeito, porcentagens, valores de *p* (ressalvando que em lnSDNN o \\(p = 0,008\\) nos controles refere-se a indução \\(\rightarrow\\) recuperação e o \\(p < 0,001\\) no SSD refere-se a linha de base \\(\rightarrow\\) recuperação) e correlações (\\(\rho = -0,36\\) a \\(-0,40\\)) constam exatamente como achados empíricos próprios do artigo [3, 5-7, 9, 13, 14]

---

## Ref (13) — Dubey & Sawane (2017)
- **UUID:** `781d7896-654b-4cf8-a8ad-cbc587e7be3b`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** http://www.journalsarchive.com/FILES/IJMSPH/03_Cardiac%20autonomic%20dysfunction.pdf
- **Afirmação no relatório:** O relatório afirma na Seção 5.1 e 7.2 que, em estudo caso-controle indiano de TDM (N = 95), pacientes deprimidos apresentaram frequência cardíaca de repouso elevada (79,56 vs. 70,71 bpm, p = 0,00038) e razão LF/HF elevada (3,30 vs. 2,81, p = 0,0063) (13).
- **Pergunta:** Os dados atribuídos a este estudo (N = 95; FC de repouso 79,56 vs. 70,71 bpm, p = 0,00038; razão LF/HF 3,30 vs. 2,81, p = 0,0063) constam exatamente como achados empíricos próprios dos autores?

### (A) O que os autores mediram e testaram empiricamente

* **Desenho e amostra:** Estudo transversal de caso-controle realizado em humanos na Índia, com amostra total de **N = 95** participantes, sendo **60 pacientes** com Transtorno Depressivo Maior (TDM, diagnosticados pelo DSM-IV-TR, com pelo menos dois episódios prévios e em uso de ISRS há no mínimo 1 ano, sem comorbidades cardiovasculares, pulmonares ou endócrinas) e **35 controles saudáveis** [1-5]. Os pacientes foram subdivididos em depressão baixa, moderada e alta por uma escala vernacular de 96 itens baseada no Inventário de Depressão de Beck [4].
* **Variáveis avaliadas:** Idade, altura, peso e sexo (sem diferenças significativas entre grupos, P > 0,05) [5, 6], frequência cardíaca de repouso em decúbito dorsal e parâmetros de Variabilidade da Frequência Cardíaca (VFC) nos domínios do tempo e da frequência, registrados por ECG digital em repouso supino entre 10h e 12h [5, 7-10].
* **Efeitos significativos (Depressão vs. Controle):**
  * **FC de repouso supino (maior na depressão):** **79,56 ± 2,031** vs. **70,71 ± 1,554** (**P = 0,00038**, teste *t* de Student; a unidade "bpm" não aparece impressa na tabela) [5, 11].
  * **Domínio do tempo (todos menores na depressão, Mann-Whitney *U*):** Maximum RR (0,862 vs. 0,992 s; P = 0,0001), Minimum RR (0,680 vs. 0,733 s; P = 0,001), Mean RR (0,777 vs. 0,860 s; P = 0,0013), razão Max/Min RR (1,265 vs. 1,355; P = 0,0011), SDNN (32,143 vs. 43,406 ms; P = 0,0002), pNN50 (7,226 vs. 12,782 %; P = 0,0004) e RMSSD (28,0101 vs. 35,014 ms; P = 0,0096) [5, 9].
  * **Domínio da frequência (menores na depressão, exceto razão LF/HF):** Potência total (1219,57 vs. 2034,7 ms²; P = 0,0002), LF absoluto (97,2407 vs. 181,55 ms²; P = 0,0006), HF absoluto (31,929 vs. 80,076 ms²; P = 0,0001) e **razão LF/HF (maior na depressão):** **3,2977 ± 0,111** vs. **2,8091 ± 0,1237** (**P = 0,0063**) [10].
* **Efeitos não significativos (Depressão vs. Controle):** LF% (9,918 vs. 8,139; P = 0,8026) e HF% (3,1833 vs. 3,306; P = 0,126) [10, 12].
* **Gravidade da depressão (baixa vs. moderada vs. alta, Kruskal-Wallis):** Diferenças significativas com declínio progressivo na razão Max/Min RR (P = 0,0009), SDNN (P = 0,0024), potência total (P = 0,0024), LF absoluto (P = 0,0042), HF absoluto (P = 0,0007) e alteração na razão LF/HF (3,221 vs. 2,915 vs. 3,668; P = 0,0223); sem diferença significativa para Maximum RR (P = 0,0898), Minimum RR (P = 0,7906), Mean RR (P = 0,2671), pNN50% (P = 0,1459), RMSSD (P = 0,1738), LF% (P = 0,4795) e HF% (P = 0,5117) [11, 13-15].
* **Causalidade vs. Associação:** Não houve prova causal ou intervenção experimental; pelo desenho transversal de caso-controle, os autores demonstram apenas **associação** entre depressão (e sua gravidade) e desequilíbrio autonômico cardíaco [4, 16].

### (B) O que é apenas citação secundária de outros autores

* A associação do TDM com maior morbimortalidade cardiovascular e o papel da VFC reduzida como fator prognóstico cardiovascular [17].
* A escassez de dados na população indiana e os resultados conflitantes sobre a correlação entre disfunção autonômica e gravidade da depressão [1, 15, 18].
* O efeito de antidepressivos tricíclicos na redução da VFC em contraste com a ausência de associação na maioria dos estudos com ISRS [3].
* As especificações técnicas de registro e a interpretação fisiológica das bandas espectrais de VFC segundo a Task Force [8, 19], bem como a maior sensibilidade da VFC frente a testes autonômicos tradicionais [6].
* Achados prévios de FC de repouso elevada na depressão e mecanismos pelos quais taquicardia e FC elevada aumentam rigidez arterial, aterosclerose e mortalidade cardiovascular [11].
* A relação entre humor deprimido e redução parassimpática durante estressores, a redução de RMSSD na depressão grave, a comparação de pacientes com depressão grave a corações denervados em transplantados, estudos contraditórios sem diferença de VFC e meta-análise associando VFC reduzida à gravidade da depressão [15, 18, 20].
* A postulação da VFC como marcador psicofisiológico da regulação emocional adaptativa integrando SNC e SNA [16].

### (C) Veredito padronizado

**Confirmado**: Todos os valores auditados constam como achados empíricos próprios dos autores nas Tabelas 1, 2 e 3 (amostra total de 60 casos + 35 controles = 95; FC de repouso 79,56 vs. 70,71 com P = 0,00038, sem a sigla "bpm" impressa na tabela; e razão LF/HF 3,2977 vs. 2,8091, arredondados para 3,30 vs. 2,81, com P = 0,0063) [5, 10].

---

## Ref (14) — Ng et al. (2018)
- **UUID:** `41779eac-dbd7-4757-a71e-646491f5e395`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** IL-1β, IL-6, TNF- α and CRP in Elderly Patients with Depression or Alzheimer’s disease: Systematic Review and Meta-Analysis | Scientific Reports
- **Afirmação no relatório:** O relatório atribui à metanálise em idosos (14) (34 estudos) que IL-6 está elevada na depressão geriátrica (SMD = 0,377), enquanto TNF-α é inconsistente/heterogêneo e IL-1β é nulo (Seção 4.2 e Tabela 7.2).
- **Pergunta:** Os achados atribuídos a esta metanálise (34 estudos em idosos; IL-6 elevada com SMD = 0,377; TNF-α inconsistente/heterogêneo e IL-1β nulo na depressão em idosos) constam exatamente como resultados próprios do artigo?

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho

*   **Desenho:** Revisão sistemática, metanálise (modelo de efeitos aleatórios de DerSimonian-Laird) e metarregressão, conduzida segundo as diretrizes PRISMA com busca nas bases PubMed, PsycINFO e Embase até 16 de março de 2017 [1-3].
*   **Espécie e amostra (N):** Humanos idosos com idade mínima de 60 anos (estudos em animais e em pacientes com menos de 60 anos foram excluídos), totalizando **34 artigos incluídos** que somam **2.609 idosos com depressão**, **1.645 idosos com doença de Alzheimer** e **14.363 controles** [1, 4, 5].
*   **Variáveis avaliadas:** Níveis periféricos (sanguíneos, convertidos para pg/ml) de **IL-1β**, **IL-6**, **TNF-α** e **CRP** entre idosos com depressão ou doença de Alzheimer e controles sem transtorno psiquiátrico, além de variáveis moderadoras na metarregressão (idade média, proporção de mulheres, anos de educação, gravidade da doença/MMSE e comorbidades metabólicas ou vasculares) [4-7].
*   **Resultados na depressão em idosos vs. controles (direção e números exatos):**
    *   **IL-6 (9 estudos):** Significativamente elevada na depressão (SMD agrupado = **0,377**; IC 95%: 0,156–0,598; z = 3,348; **p < 0,001**), com heterogeneidade significativa (I² = 89,44% nos Resultados e 88,75% no Resumo; Q = 75,75; p < 0,001) e sem viés de publicação (p = 0,1909) [1, 8]. Permaneceu estatisticamente significativa após ajuste de Bonferroni (limiar de rejeição p = 0,0125), e a metarregressão identificou a idade média como moderador significativo (β = −0,093; p = 0,0363; SMD ajustado para idade = 0,2895) [3, 8, 9].
    *   **IL-1β (5 estudos):** Significativamente elevada na depressão antes da correção múltipla (SMD agrupado = **0,642**; IC 95%: 0,078–1,206; z = 2,232; **p = 0,026**), com heterogeneidade significativa (I² = 86,28%; Q = 29,16; p < 0,001) [1, 10]. Após o ajuste de Bonferroni (p < 0,0125), deixou de ser estatisticamente significativa segundo o Resumo, os Resultados e a Conclusão, embora a Discussão contenha uma frase contraditória afirmando que apenas a IL-1β permaneceu significativa após Bonferroni [1, 9, 11, 12].
    *   **TNF-α (5 estudos):** Sem diferença estatisticamente significativa entre idosos com e sem depressão (SMD agrupado = **0,112**; IC 95%: −0,123–0,348; z = 0,968; **p = 0,351**), com heterogeneidade significativa entre estudos (I² = 74,68%; Q = 15,80; p = 0,003) [1, 13].
    *   **CRP (9 estudos):** Sem diferença estatisticamente significativa (SMD agrupado = **0,499**; IC 95%: 0,001–0,999; z = 1,961; **p = 0,050**), com heterogeneidade significativa (I² = 98,9%; Q = 698,5; p < 0,001) [1, 14].
*   **Resultados na doença de Alzheimer vs. controles:** Apenas a **IL-1β** (6 estudos na Figura 6; 7 artigos listados na contagem inicial) foi significativamente elevada antes da correção (SMD = 1,37; IC 95%: 0,06–2,68; p = 0,041; I² = 96,01%), perdendo significância após Bonferroni, enquanto **IL-6** (8 estudos; SMD = 0,228; p = 0,138), **TNF-α** (10 estudos; SMD = 0,18; p = 0,451) e **CRP** (11 estudos; SMD = 0,638; p = 0,0712) não apresentaram diferenças significativas [1, 5, 9, 15-18].
*   **Causalidade vs. associação:** Não houve prova causal; os autores declaram explicitamente nas Limitações que a metanálise se baseou em estudos transversais sem medições repetidas, não sendo possível estabelecer se a inflamação periférica causa depressão ou demência ou se processos inflamatórios de doenças cardiovasculares comuns em idosos levam aos sintomas depressivos (ou vice-versa) [19].

---

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão

*   **Mecanismos neurobiológicos e psiconeuroimunológicos:** Ativação do eixo hipotálamo-hipófise-adrenal (HPA) por citocinas pró-inflamatórias (CRH, ACTH e cortisol), aumento do turnover de serotonina e catecolaminas, redução da recaptação sináptica de serotonina pela IL-1β, indução da enzima indoleamina 2,3-dioxigenase (IDO) com redução de triptofano e produção de catabólitos (TRYCATs) pela IL-6, além de alterações na barreira hematoencefálica e proliferação de micróglia e astrócitos no envelhecimento [20-23].
*   **Achados prévios em psiquiatria e demência:** Elevação de citocinas em adultos com depressão, psicose aguda, esquizofrenia, transtorno de pânico, TOC e TEPT; revisão sistemática qualitativa de 6 estudos de Martínez-Cengotitabengoa et al. sobre IL-8, IL-6 e TNF-α em depressão tardia; metanálises prévias sobre IL-6 e CRP em demência por todas as causas (Koyama et al.) e CRP em Alzheimer (Gong et al.); e associações com demência vascular (Ravaglia et al.) ou níveis de CRP na meia-idade (Eriksson et al.) [11, 20, 21, 24].
*   **Mecanismos específicos em Alzheimer e intervenção:** Papel da IL-1β na síntese da proteína precursora amiloide, deposição de placas β-amiloide e fosforilação da proteína tau, bem como redução de IL-6 central e periférica associada à administração de fluoxetina [11, 22].

---

### (C) VEREDITO PADRONIZADO

*   **Veredito:** `Parcial`
*   **Justificativa:** Os 34 estudos em idosos (somando amostras de depressão e Alzheimer), a elevação de IL-6 na depressão (SMD = 0,377; p < 0,001, significativa após Bonferroni) e a ausência de efeito significativo com alta heterogeneidade para TNF-α (SMD = 0,112; p = 0,351; I² = 74,68%) constam como resultados próprios do artigo, porém o achado de IL-1β na depressão não foi nulo, pois mostrou elevação estatisticamente significativa antes do ajuste múltiplo (SMD = 0,642; p = 0,026), perdendo significância apenas após a correção de Bonferroni (limiar p < 0,0125) [1, 8, 10, 13]

---

## Ref (15) — Osimo et al. (2020)
- **UUID:** `173fb8bf-80b4-477e-9700-9bf75a48c5df`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Inflammatory markers in depression: A meta-analysis of mean differences and variability in 5,166 patients and 5,083 controls - PMC
- **Afirmação no relatório:** O relatório atribui à metanálise (15) (N = 10.249; 5.166 pacientes e 5.083 controles) valores elevados de IL-6 (g = 0,61), PCR (g = 0,71; correlação r = 0,855 com PCR no LCR), TNF-α (g = 0,54), IL-12 (g = 1,18), IL-18 (g = 1,97), sIL-2R (g = 0,71), IL-3 (g = 0,60), sIL-1RA (g = 0,53), redução de IL-4 (g = −0,73), redução de CVR para PCR (0,85), IL-12 (0,61) e sIL-2R (0,85), além de prevalência de síndrome metabólica de 29,7% em metanálises de TDM (Seções 4.2 e 5.1).
- **Pergunta:** Todos esses números exatos (N = 5.166 vs. 5.083; Hedges' g para IL-6, PCR, TNF-α, IL-12, IL-18, sIL-2R, IL-3, sIL-1RA, IL-4; CVR de PCR 0,85, IL-12 0,61, sIL-2R 0,85; correlação r = 0,855 com PCR no LCR; e prevalência de 29,7% de síndrome metabólica em TDM) constam na fonte? Quais são resultados próprios desta metanálise e quais são citações secundárias?

**(A) O que os autores mediram/testaram empiricamente neste trabalho:**

*   **Desenho e amostra:** Metanálise multivariada de efeitos aleatórios reunindo 107 estudos caso-controle transversais com medições de marcadores imunes no sangue periférico de seres humanos (N total = 10.249 indivíduos, sendo 5.166 pacientes com depressão diagnosticada por critérios ICD ou DSM e 5.083 controles saudáveis; 306 medidas imunes no total) [1-4].
*   **Variáveis avaliadas:** Diferenças de média (Hedges' *g*) e variabilidade relativa escalonada pela média (razão do coeficiente de variação, CVR) para 20 parâmetros imunes periféricos (IL-1α, IL-1β, IL-2, IL-3, IL-4, IL-5, IL-6, IL-7, IL-8, IL-10, IL-12, IL-13, IL-18, sIL-1RA, sIL-2R, sIL-6R, TNFα, IFNγ, TGFβ e CRP/PCR), além de análises de sensibilidade e metarregressão para idade, IMC, tabagismo, status de medicação, episódio depressivo ativo, duração da doença, tipo de amostra (soro/plasma, fresca/congelada), viés de publicação e qualidade metodológica [3, 5-7].
*   **Resultados de diferenças de média (Hedges' *g*) com elevação significativa em pacientes:**
    *   CRP (PCR): *g* = 0,71 (IC 95%: 0,50 a 0,92; *p* < 0,0001) [5, 8].
    *   IL-6: *g* = 0,61 (IC 95%: 0,39 a 0,82; *p* < 0,0001) [5, 8].
    *   TNFα: *g* = 0,54 (IC 95%: 0,32 a 0,76; *p* < 0,0001) [5, 8].
    *   IL-12: *g* = 1,18 (IC 95%: 0,74 a 1,62; *p* < 0,0001) [5, 8].
    *   IL-18: *g* = 1,97 (IC 95%: 1,00 a 2,95; *p* < 0,0001) [5, 8].
    *   sIL-2R: *g* = 0,71 (IC 95%: 0,44 a 0,98; *p* < 0,0001) [5, 8].
    *   IL-3: *g* = 0,60 (IC 95%: 0,31 a 0,89; *p* < 0,0001) [5, 8].
    *   sIL-1RA: *g* = 0,53 (IC 95%: 0,18 a 0,89; porém perdeu significância estatística ao excluir estudos de baixa qualidade) [8, 9].
    *   Outros marcadores também significativamente elevados na análise principal (sem valor numérico de *g* listado nas tabelas do texto principal, mas reportados na Figura 1): IL-1α, IL-1β, IL-2, IL-7, IL-8, IL-10 e IL-6R (com perda de significância para alguns deles em análises de sensibilidade ou exclusão de baixa qualidade) [7, 9-11].
*   **Resultados de redução significativa e de ausência de diferença na média:**
    *   IL-4: redução significativa em pacientes, com tamanho de efeito *g* = −0,73 [10, 12].
    *   IL-5, IL-13, IFNγ e TGFβ: sem diferença significativa na análise principal [10, 13].
*   **Resultados de variabilidade (CVR):**
    *   Variabilidade significativamente menor em pacientes para CRP (CVR = 0,85; IC 95%: 0,75 a 0,98; *p* = 0,02), IL-12 (CVR = 0,61; IC 95%: 0,46 a 0,80; *p* < 0,01) e sIL-2R (CVR = 0,85; IC 95%: 0,73 a 0,99; *p* = 0,04), além de IL-13 e IFNγ [5, 8, 11]. Na exclusão de estudos de baixa qualidade, os resultados de CVR para CRP e sIL-2R tornaram-se não significativos [9].
    *   Variabilidade significativamente maior em pacientes para IL-2 e TGFβ [11, 14].
    *   Sem diferença significativa na CVR para IL-3 (CVR = 0,76), IL-6 (CVR = 0,92), IL-18 (CVR = 0,86), sIL-1RA (CVR = 1,00), TNFα (CVR = 0,96), IL-1α, IL-1β, IL-4, IL-5, IL-7, IL-8, IL-10 e IL-6R [8, 11].
*   **Causalidade vs. associação:** Não houve prova causal neste estudo; por sintetizar estudos caso-controle transversais, o trabalho estabelece apenas associações estatísticas (diferenças de média e de variabilidade entre grupos) [1, 4, 15].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão:**

*   **Correlação entre PCR plasmática e no líquido cefalorraquidiano (LCR) (*r* = 0,855, *p* < 0,001):** Citação secundária na Discussão atribuída a Felger et al. (2018), não medida nesta metanálise [16].
*   **Evidências longitudinais, genéticas e causais:** Citações secundárias na Introdução e Discussão sobre infecções precoces e doenças autoimunes como risco (Benros et al., 2013) [17], elevação prévia de CRP precedendo o início da depressão em estudos longitudinais (Gimeno et al., 2009; Khandaker et al., 2014; Wium-Andersen et al., 2013; Zalli et al., 2016) [16], randomização mendeliana no UK Biobank sugerindo relação causal para IL-6 e CRP (Khandaker et al., 2019) [16] e ensaios clínicos com anti-inflamatórios (Köhler et al., 2014; Kappelmann et al., 2016; Raison et al., 2013) [17, 18].
*   **Prevalência de 29,7% de síndrome metabólica em TDM:** NÃO CONSTA NA FONTE.

**(C) VEREDITO PADRONIZADO:**

`Parcial`

O tamanho amostral (N = 5.166 pacientes vs. 5.083 controles), todos os valores de Hedges' *g* e os valores de CVR listados são resultados empíricos diretos desta metanálise [5, 8, 12], porém a correlação *r* = 0,855 entre PCR plasmática e no LCR é uma citação secundária (Felger et al., 2018) [16] e a prevalência de 29,7% de síndrome metabólica em TDM NÃO CONSTA NA FONTE.

---

## Ref (17) — Ratcliffe & Fernandez Velasco (2024)
- **UUID:** `16320b5d-80af-43ac-a6b1-9ddd91570031`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** nature of grief: implications for the neurobiology of emotion | Neuroscience of Consciousness | Oxford Academic
- **Afirmação no relatório:** O relatório atribui à fonte (17) que: (a) no luto, há conflito entre conhecimento episódico explícito da perda e conhecimento semântico/expectativas habituais (Seção 1.3/2.1); (b) ocitocina intranasal aumentou a conectividade default-retroesplenial–cingulo-opercular-dACC em adultos recém-enlutados (Seção 4.2); e (c) mindfulness prediz melhora em cuidadores enlutados (Seção 6.4).
- **Pergunta:** Essas afirmações (conflito entre conhecimento episódico vs. semântico/expectativas habituais no luto; ocitocina intranasal aumentando conectividade default-retroesplenial–cingulo-opercular-dACC em recém-enlutados; e mindfulness predizendo melhora em cuidadores enlutados) constam na fonte? São análises teóricas/citações secundárias de outros estudos ou achados empíricos próprios?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**
* **NÃO CONSTA NA FONTE**: O artigo é um ensaio teórico, filosófico e metodológico com revisão narrativa da literatura, não um estudo empírico original [1-3]. Os autores declaram explicitamente que nenhum dado novo foi gerado ou analisado para fundamentar a pesquisa ("No new data were generated or analyzed in support of this research"), não havendo desenho experimental próprio, amostra (N), variáveis medidas, estatísticas próprias ou prova causal/associativa [4].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**
* **Conflito entre conhecimento episódico vs. semântico e expectativas habituais no luto:** Consta como elaboração teórica dos autores (sobre o descompasso entre aceitar a proposição da morte e as expectativas habituais arraigadas, apoiando-se em Read, 2018) e como citação secundária de O’Connor e Seeley (2022), que formulam a atualização do modelo do mundo pelo cérebro como um conflito entre representações no "conhecimento semântico" (crença duradoura na persistência da pessoa falecida) e no "conhecimento episódico" (memória da morte) [5-7].
* **Ocitocina intranasal aumentando conectividade default-retroesplenial–cingulo-opercular-dACC em recém-enlutados:** Consta exclusivamente como citação secundária de Seeley et al. (2023) na revisão de literatura, relatando que maior conectividade funcional em repouso entre as redes default-retroesplenial e cingulo-opercular-dACC associou-se a menos sintomas de luto prolongado, que a administração de ocitocina intranasal aumentou a conectividade funcional nesse circuito e que esse efeito não foi moderado pelos sintomas de luto prolongado (sem menção a tamanho amostral N ou números exatos) [8].
* **Mindfulness predizendo melhora em cuidadores enlutados:** **NÃO CONSTA NA FONTE** no corpo do texto. O estudo de Jain et al. (2019), cujo título na lista de referências contém os termos "Grief, mindfulness and neural predictors of improvement in family dementia caregivers", é citado no texto principal apenas como uma das evidências de ativação do córtex cingulado posterior durante tarefas de eliciação de luto, sem descrição de resultados sobre mindfulness, cuidadores ou melhora clínica [3, 9].

**(C) VEREDITO PADRONIZADO**
* **Parcial** — As afirmações sobre o conflito episódico versus semântico/expectativas habituais e sobre a ocitocina intranasal constam apenas como discussão teórica e citações secundárias de terceiros (sem achados empíricos próprios dos autores), enquanto a afirmação sobre mindfulness predizendo melhora em cuidadores enlutados não consta no conteúdo do texto, aparecendo apenas no título de um item da lista de referências [3, 5, 7, 8]

---

## Ref (19) — Morriss et al. (2022)
- **UUID:** `7ef798a2-1e50-42d9-bb9d-8da6e80f5904`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Uncertainty Makes Me Emotional: Uncertainty as an Elicitor and Modulator of Emotional States - PMC
- **Afirmação no relatório:** O relatório afirma nas Seções 1.2, 2.1 e 3.4 que, em survey transversal (N = 231 adultos), 'sadness/upset' foi eliciada com muito maior frequência por incerteza de desfecho negativo (N = 114), incerteza geral (N = 82) e ambiguidade imprevisível (N = 71) do que por risco previsível (N = 20) ou incerteza de desfecho positivo (N = 8), com intensidade M = 3,53, DP = 1,27, Mdn = 4,00 (escala 1–5) vs. happiness/joyful Mdn = 2,00.
- **Pergunta:** Todos esses números exatos (N = 231; frequências de sadness/upset para incerteza negativa N = 114, geral N = 82, ambiguidade N = 71, risco N = 20, positiva N = 8; e M = 3,53, DP = 1,27, Mdn = 4,00 vs. happiness Mdn = 2,00) constam exatamente como achados empíricos próprios deste estudo?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**

* **Desenho e natureza da evidência:** Estudo observacional transversal por questionário online de autorrelato (*Uncertainty and Emotion Questionnaire*), com medidas repetidas dentro dos sujeitos sobre associações emocionais e modulação imaginada da intensidade emocional [1-4]. Não houve manipulação experimental nem prova causal, apenas associações autorrelatadas e comparações não paramétricas de frequências e intensidades percebidas [2, 3, 5-7].
* **Espécie e amostra:** Humanos adultos (≥ 18 anos), com *N* = 231 participantes (idade *M* = 28,92 anos, *DP* = 12,47; 172 mulheres, 47 homens, 8 outros, 4 não especificados), recrutados via redes sociais [8]. Condições prévias ou atuais de saúde mental (como ansiedade e depressão) não foram coletadas nem controladas [8].
* **Variáveis medidas:**
  * Seleção binária (0/1) de 8 categorias emocionais (*happiness/joyful, sadness/upset, fearful/anxious, disgusted, angry/frustrated, surprised/interested, excited/enthusiastic, confused*) associadas a 5 parâmetros de incerteza: geral, desfechos negativos, desfechos positivos, risco (desfechos previsíveis) e ambiguidade (desfechos imprevisíveis) [5, 9, 10].
  * Impacto modulatório percebido da incerteza cotidiana sobre a intensidade de 6 estados emocionais existentes (*happy/joyful, sad/upset, fearful/anxious, disgusted, angry/frustrated, excited/enthusiastic*) em escala Likert de 5 pontos (1 = mais fraca, 5 = mais forte) [3].
* **Números exatos e direção dos efeitos (significativos vs. não significativos):**
  * **Frequências de *sadness/upset* (Tabela 1):** incerteza para desfechos negativos (*N* = 114), incerteza geral (*N* = 82), ambiguidade (*N* = 71), risco (*N* = 20) e desfechos positivos (*N* = 8) [11].
  * **Diferenças de frequência (testes *Q* de Cochran e *post hoc* de McNemar com correção de Bonferroni-Holm):** Houve efeito global significativo nos 5 parâmetros (todos *p* < 0,001: geral χ²(7) = 573,45, *R* = 0,31; negativa χ²(7) = 713,02, *R* = 0,39; positiva χ²(7) = 542,15, *R* = 0,31; risco χ²(7) = 363,70, *R* = 0,19; ambiguidade χ²(7) = 544,93, *R* = 0,29) [12-16]. *Fearful/anxious* foi significativamente mais frequente que todas as demais emoções na incerteza geral, negativa e ambiguidade (todos *p* < 0,001), empatando com *excited/enthusiastic* no risco (*p* > 0,999), enquanto *excited/enthusiastic* predominou nos desfechos positivos (*p* < 0,001) [12-16]. *Sadness/upset* não diferiu significativamente de *angry/frustrated* em incerteza geral (*p* = 0,609), negativa (*p* > 0,999), positiva (*p* = 0,791) e risco (*p* > 0,999), nem de *surprised/interested* em geral (*p* = 0,124) e ambiguidade (*p* = 0,081), nem de *confused* no risco (*p* > 0,999) ou de *disgusted* em desfechos positivos (*p* = 0,156) [12-16].
  * **Modulação de intensidade (Tabela 2, teste de Friedman e Wilcoxon com Bonferroni-Holm):** Houve diferença global significativa entre as 6 emoções (χ²(5) = 277,44, *p* < 0,001, *W* = 0,24) [17]. *Sadness/upset* apresentou *M* = 3,53, *DP* = 1,27 e *Mdn* = 4,00 (aumento percebido da intensidade), enquanto *happiness/joyful* apresentou *M* = 2,23, *DP* = 1,01 e *Mdn* = 2,00 (redução percebida da intensidade) [12, 17]. *Happiness/joyful* foi significativamente menor que todas as demais emoções (*p* < 0,001); *fearful/anxious* diferiu significativamente de *sadness/upset* (*Z* = −4,69, *p* < 0,001, *r* = −0,22), mas não de *angry/frustrated* (*Z* = −1,90, *p* = 0,058, *r* = −0,09) [17].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**

* **Aversividade da incerteza e sistema de inibição comportamental:** A premissa teórica de que a incerteza é inerentemente aversiva e ativa o sistema de inibição comportamental associado a estresse, medo e ansiedade (Gray, 1990; Hirsh et al., 2012; Brosschot et al., 2016; Carleton, 2016) [18, 19].
* **Avaliações cognitivas (*appraisals*) e modelos dimensionais:** A proposição de que avaliações de incerteza evocam surpresa, tristeza e frustração (Roseman, 1984; Smith e Ellsworth, 1985; Baas et al., 2012), o modelo emocional de quatro dimensões incluindo imprevisibilidade (Fontaine et al., 2007, 2013) e a distinção conceitual entre risco e ambiguidade (Ellsberg, 1961; Angela e Dayan, 2005; Bach et al., 2011; Soltani e Izquierdo, 2019) [18, 20, 21].
* **Modulação afetiva prévia:** Achados anteriores de que a incerteza intensifica estados negativos (Bar-Anan et al., 2009) e atenua ou prolonga estados positivos (van Dijk e Zeelenberg, 2006; Wilson et al., 2005; Kurtz et al., 2007) [18, 22, 23].
* **Implicações clínicas e psicopatologia:** A relação da Intolerância à Incerteza com transtornos de ansiedade, depressão, anedonia e Terapia Cognitivo-Comportamental (Birrell et al., 2011; Einstein, 2014; Shihata et al., 2016; McEvoy et al., 2019; Pulcu e Browning, 2019) [18, 24].

**(C) VEREDITO PADRONIZADO**

`Confirmado`: Todos os valores numéricos auditados (*N* = 231; frequências de *sadness/upset* de *N* = 114, 82, 71, 20 e 8; e *M* = 3,53, *DP* = 1,27, *Mdn* = 4,00 vs. *happiness/joyful* *Mdn* = 2,00) constam exatamente nas Tabelas 1 e 2 e nos resultados como achados empíricos próprios deste levantamento transversal de autorrelato [8, 11, 12, 17].

---
