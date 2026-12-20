---
tipo: auditoria_pos_extracao
emocao: Ansiedade
slug: Ansiedade
fontes_auditadas: 7
auditado_em: 07/12/2026 11:18
---

# Ansiedade — Auditoria Cirúrgica de Fontes-Chave

## Ref (14) — Ariño-Braña et al. (2025)
- **UUID:** `0e3737db-3b76-497a-8bd2-b676367dc960`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Influence of the HPA Axis on Anxiety-Related Processes: An RDoC Overview Considering Their Neural Correlates - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 6.2 que, em ScanSTRESS fMRI (N = 74), maior reatividade de cortisol mediou menor empatia pela dor alheia via conectividade ínsula–paracentral (14), e na Seção 6.4 que neurofeedback EEG de sessão única (↑SMR/↓theta) reduziu cortisol salivar e ansiedade em homens saudáveis (14).
- **Pergunta:** O relatório atribui à fonte: (1) que no paradigma ScanSTRESS fMRI (N = 74), maior reatividade de cortisol mediou menor empatia pela dor alheia via conectividade ínsula–paracentral; e (2) que neurofeedback EEG de sessão única (↑SMR/↓theta) reduziu cortisol salivar e ansiedade em homens saudáveis. Essas duas informações constam no artigo como citações secundárias de outros estudos (ou achado próprio), e a direção/mediação descrita (cortisol -> conectividade ínsula-paracentral -> menor empatia; redução tanto de cortisol quanto de ansiedade) confere integralmente com o texto da fonte?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**

* **Desenho e natureza do trabalho:** Trata-se de uma revisão narrativa/visão geral da literatura utilizando a estrutura *Research Domain Criteria* (RDoC), sem coleta de dados empíricos próprios ou testes experimentais em amostra original [1, 2]. A declaração de disponibilidade de dados afirma explicitamente que nenhum conjunto de dados foi gerado ou analisado durante o estudo [2].
* **Espécie / Amostra (N):** NÃO CONSTA NA FONTE (não há amostra empírica própria; o único procedimento analítico próprio descrito é a geração de mapas de ativação meta-analíticos no Neurosynth para a Figura 1, com limiar \\(p_{\text{FDR}} < 0,01\\), utilizando palavras-chave dos seis domínios RDoC) [2, 3].
* **Variáveis, números exatos e direção dos efeitos:** NÃO CONSTA NA FONTE (os autores não testaram variáveis empíricas nem reportam estatísticas originais de tamanho de efeito ou valores de \\(p\\) próprios, limitando-se a sintetizar estudos prévios) [1, 2].
* **Causalidade vs. associação:** Não há prova causal empírica própria neste trabalho, pois o artigo é uma revisão da literatura [1, 2].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**

* **Item (1) — Paradigma ScanSTRESS fMRI e empatia pela dor (Tang et al., 2024 ):** Consta exclusivamente como citação secundária na seção *Sensorimotor Systems* e na Tabela 1 [4-7]. O texto relata que Tang et al. (2024) avaliaram 74 participantes saudáveis (idade média = 20,08 anos; 44,59% mulheres) submetidos ao paradigma ScanSTRESS durante fMRI, tarefa de empatia após o fMRI e cinco coletas de cortisol salivar [4]. Quanto à direção e à mediação, os achados relatados conferem com a afirmação auditada: a resposta de cortisol ao estresse correlacionou-se negativamente com a empatia pela dor e com a conectividade baseada em tarefa entre as redes de saliência e sensoriomotora (que se correlacionou positivamente com a empatia pela dor) [4, 6], e a conectividade baseada em tarefa entre a ínsula e o lóbulo paracentral mediou o efeito da resposta de cortisol induzida por estresse sobre a empatia pela dor [5]. A fonte não apresenta números exatos de coeficientes estatísticos (\\(r\\), \\(\beta\\) ou valores de \\(p\\)) para essas associações e mediação [4-6].
* **Item (2) — Neurofeedback EEG de sessão única (Gadea et al., 2020 ):** Consta exclusivamente como citação secundária na seção *Sensorimotor Systems*, na Tabela 1 e nas Referências-Chave [7-11]. O texto relata que Gadea et al. (2020) avaliaram 32 homens saudáveis (idade média = 21,81 anos) em uma única sessão de treinamento de neurofeedback EEG (↑SMR/↓theta), divididos em grupo real (\\(N = 16\\)) e grupo simulado/*sham* (\\(N = 16\\)), com análise pré-pós de potência de bandas de frequência e cortisol salivar [8]. A direção descrita confere com o texto da fonte: tanto os níveis de cortisol salivar quanto os níveis de ansiedade diminuíram após o neurofeedback real, enquanto a banda SMR aumentou significativamente, sem alterações na banda theta [8-10].

**(C) VEREDITO PADRONIZADO**

`Citação secundária`

Ambos os achados constam no artigo apenas como citações secundárias de estudos prévios (Tang et al., 2024 e Gadea et al., 2020) dentro de uma revisão da literatura sem dados empíricos próprios, conferindo integralmente a direção e a mediação descritas quanto à conectividade ínsula–lóbulo paracentral, empatia pela dor, cortisol salivar e ansiedade [2, 4-6, 8-10].

🔍 Caso queira auditar os tamanhos de efeito exatos ou os testes estatísticos originais de Tang et al. (2024) e Gadea et al. (2020), posso pesquisar esses dois artigos primários na web para você decidir se deseja importá-los ao notebook.

---

## Ref (16) — Vaccarino et al. (2025)
- **UUID:** `ec41a843-5aba-4e90-88dc-9a672f9625c4`
- **Categoria de risco:** `lastro_epistemico`
- **Fonte no manifesto:** Mental health disorders and their impact on cardiovascular health disparities.pdf
- **Afirmação no relatório:** O relatório afirma na Seção 3.5 que dados de coorte sueca pareada por irmãos (HR = 2.1 para DCV incidente no ano 1 pós-diagnóstico de ansiedade) provam que a comorbidade ansiedade–DCV não é explicada por genética ou ambiente familiar compartilhado (16), e na Seção 5.1 que transtornos mentais não mostram associação com carga de placa de cálcio coronariano ou defeitos de perfusão miocárdica (16).
- **Pergunta:** O relatório afirma que dados de coorte sueca pareada por irmãos (HR = 2.1 para DCV incidente no 1º ano pós-diagnóstico de ansiedade) provam que a comorbidade ansiedade–DCV não é explicada por genética ou ambiente familiar compartilhado, e que transtornos mentais não mostram associação com cálcio coronariano ou defeitos de perfusão miocárdica. Essas informações constam no artigo como citações secundárias? O HR = 2.1 refere-se especificamente ao diagnóstico de ansiedade (ou a outro grupo diagnóstico, como transtornos relacionados ao estresse/psiquiátricos em geral), e o artigo sustenta que isso 'prova' ausência de explicação por fatores familiares/genéticos?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**
* **Desenho e amostra (\\(N\\)):** Este artigo é uma revisão narrativa (*Series paper*) publicada no *The Lancet Regional Health - Europe* [1-3]. Os autores não realizaram coleta de dados primários, não possuem amostra empírica própria e não conduziram testes estatísticos ou provas causais originais [1, 3].
* **Método aplicado:** Foi realizada apenas uma busca bibliográfica nas bases MEDLINE e Google Scholar (de 1º de janeiro de 2012 a 1º de julho de 2024), complementada por revisão de listas de referências e buscas no Google, selecionando estudos empíricos, revisões sistemáticas e metanálises em inglês com populações adultas [3].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**
* **Coorte pareada por irmãos e HR = 2,1:** Consta como citação secundária (referência 20: Shen et al., 2023) [4, 5]. O texto relata que uma coorte pareada por irmãos (ajustada para sexo, ano de nascimento, escolaridade, renda familiar individualizada e histórico de doenças somáticas, além do controle por desenho para confundimento familiar) encontrou **HR = 2,1 especificamente para transtorno de ansiedade** (*anxiety disorder*) para DCV incidente no primeiro ano após o diagnóstico [4]. O mesmo parágrafo lista outros HRs específicos desse estudo: 3,6 para esquizofrenia, 2,0 para outros transtornos psicóticos não afetivos, 1,6 para transtorno bipolar, 1,6 para transtornos de humor não psicóticos (como depressão maior) e 1,7 para TEPT [4].
* **Identificação como "coorte sueca":** NÃO CONSTA NA FONTE que o estudo do HR = 2,1 seja uma coorte sueca. O texto principal não menciona o país da referência 20, e o título dessa referência indica tratar-se de um estudo longitudinal pareado realizado em **três países** (*across three countries*) [4, 5].
* **Ausência de explicação por fatores familiares/genéticos ("prova"):** Consta como citação secundária na discussão fisiopatológica (referência 20) [6]. O artigo afirma que esse grande estudo controlado por irmãos **"refutou"** (*has disproved*) a ideia de que a comorbidade entre **transtornos mentais** (*mental health disorders*, de forma ampla) e DCV possa ser atribuída, mesmo que parcialmente, a fatores ambientais e genéticos não mensurados compartilhados nas famílias, concluindo que uma via causal ligando transtornos mentais à DCV é **provável** (*is likely*), e não usando o termo "prova" exclusivamente para ansiedade [6].
* **Cálcio coronariano e defeitos de perfusão miocárdica:** Consta como citação secundária na seção de fatores biológicos (referências 51, 53 e 54) [7-9]. O texto relata que, embora poucos estudos estejam disponíveis, nenhuma associação foi relatada entre transtornos mentais ou escalas de sintomas psicossociais e cálcio arterial coronariano (referências 53 e 54) ou defeitos de perfusão miocárdica (referência 51) [7-9].

**(C) VEREDITO PADRONIZADO**
`Parcial`
Tanto o HR = 2,1 específico para transtorno de ansiedade quanto a ausência de associação com cálcio coronariano e defeitos de perfusão miocárdica constam no artigo como citações secundárias, mas a fonte não identifica a coorte do HR = 2,1 como sueca (a referência 20 abrange três países) e afirma que o estudo *refutou* o confundimento familiar/genético para transtornos mentais em geral, considerando uma via causal *provável* [4, 6, 7]

---

## Ref (18) — Hu et al. (2022)
- **UUID:** `5a51cbc9-3b22-49fc-aacf-7111dc63244d`
- **Categoria de risco:** `translacao_preclinica`
- **Fonte no manifesto:** New Insights into the Pivotal Role of the Amygdala in Inflammation-Related Depression and Anxiety Disorder - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 4.1 que estressores sistêmicos (inflamação, infecção) ativam preferencialmente a CeA enquanto estressores psicológicos ativam preferencialmente a amígdala medial (MeA) (18), e na Seção 4.2 que microglia ativada por estresse dispara o inflamassoma NLRP3 e TNF-α degrada junções oclusivas da barreira hematoencefálica (occludin, claudin-5) recrutando monócitos via CCL2 (18), sem ressalva de espécie.
- **Pergunta:** O relatório apresenta sem ressalva de espécie que estressores sistêmicos ativam preferencialmente a CeA e estressores psicológicos a MeA, e que microglia ativa NLRP3 enquanto TNF-α degrada junções da BHE (occludin, claudin-5) recrutando monócitos via CCL2. Na fonte, essas afirmações são citações secundárias baseadas em modelos animais (roedores) ou há evidência empírica direta em humanos para esses mecanismos específicos?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**
* **Desenho do estudo:** Revisão narrativa da literatura (*review*), sem coleta de dados ou experimentos originais realizados neste artigo [1-3].
* **Espécie/amostra (N), variáveis, números exatos e direção dos efeitos:** NÃO CONSTA NA FONTE (a declaração de disponibilidade de dados indica "Not applicable" e os autores apenas sintetizam estudos prévios próprios e de terceiros) [3-5].
* **Prova causal vs. associação:** NÃO CONSTA NA FONTE para este trabalho em si; na conclusão, os autores afirmam que a relação causal entre a inflamação na amígdala e o desenvolvimento de transtornos psiquiátricos na literatura revisada ainda é vaga [6].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**
* **Ativação preferencial de CeA (estressores sistêmicos) e MeA (estressores psicológicos):** Citação secundária na revisão baseada exclusivamente em modelos animais (ratos/roedores, por meio de estímulos inflamatórios, hemorragia, estresse por restrição e estudos de lesão) [7, 8]. Não há evidência empírica direta em humanos na fonte para essa dissociação [7].
* **Microglia ativa NLRP3:** Citação secundária parcial na revisão e na Tabela 1 indicando que o estresse por restrição (e submersão/odor de predador) suprarregula NLRP3, caspase-1 clivada e IL-1β na amígdala/BLA de ratos e camundongos [9, 10]. A atribuição específica da ativação de NLRP3 à microglia NÃO CONSTA NA FONTE, assim como não há evidência direta em humanos para esse mecanismo [9, 10].
* **TNF-α degrada junções da BHE (*occludin*, *claudin-5*):** Citação secundária parcial na revisão baseada em estudos com camundongos idosos, nos quais a inflamação periférica induzida por **LPS** (e não especificamente por TNF-α) degrada as proteínas de junção estreita *occludin* e *claudin-5* (grafada como *caludin-5* no texto), aumentando a permeabilidade da BHE [11]. A atribuição específica dessa degradação ao TNF-α NÃO CONSTA NA FONTE, e não há evidência direta em humanos na fonte [11].
* **Recrutamento de monócitos via CCL2:** NÃO CONSTA NA FONTE. A revisão cita secundariamente apenas que quimiocinas auxiliam no recrutamento de células imunes periféricas (macrófagos, linfócitos e células *natural killer*) para o sítio inflamatório central [11], além de citar a quimiocina CXCL12 na amígdala em modelo murino [12].
* **Escopo da evidência em humanos na fonte:** Restringe-se a citações secundárias sobre marcadores inflamatórios periféricos, sintomas psiquiátricos com imunoterapia por IFN-α, ativação microglial em regiões corticais (córtex cerebral, pré-frontal, cingulado anterior e ínsula, não na amígdala) na depressão grave e estudos de neuroimagem (fMRI/PET) mostrando hiperatividade da amígdala ou alteração de conectividade (dmPFC/sACC-amígdala) em pacientes ou voluntários após desafio com endotoxina ou vacina contra febre tifoide [9, 13-17].

**(C) VEREDITO PADRONIZADO**
* **`Parcial`**: As afirmações sobre ativação diferencial de CeA/MeA, suprarregulação de NLRP3 e degradação de *occludin*/*claudin-5* na BHE são apenas citações secundárias baseadas em modelos animais (roedores), sem evidência empírica direta em humanos na fonte, enquanto a atribuição específica ao TNF-α, a ativação de NLRP3 pela microglia e o recrutamento de monócitos via CCL2 não constam na fonte [7, 9-11].

---

## Ref (23) — Zhang et al. (2022)
- **UUID:** `d3a984da-6b20-4153-b05a-edcdb374232f`
- **Categoria de risco:** `causalidade_simples`
- **Fonte no manifesto:** Structural and functional deficits and couplings in the cortico-striato-thalamo-cerebellar circuitry in social anxiety disorder - PMC
- **Afirmação no relatório:** O relatório afirma na Seção 1.4 que maior duração do TAS se correlaciona com redução progressiva de substância cinzenta no putâmen bilateral (23), e na Seção 3.1 que a evitação social e de olhar no TAS é impulsionada ('driven by') por desequilíbrio motivacional de aproximação–evitação no estriado dorsal/putâmen (23).
- **Pergunta:** O relatório afirma que maior duração do TAS se correlaciona com redução 'progressiva' de substância cinzenta no putâmen bilateral e que a evitação social/de olhar é 'impulsionada' ('driven by') por desequilíbrio aproximação–evitação no estriado dorsal/putâmen. O estudo de Zhang et al. (2022) tem desenho longitudinal/intervencionista que permita inferir progressão temporal ou causalidade, ou é um estudo transversal caso-controle? Além disso, o estudo mediu empiricamente evitação social/de olhar ou desequilíbrio aproximação–evitação, ou trata-se apenas de interpretação/citação secundária na discussão?

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho

* **Desenho e prova causal vs. associação:** O estudo de Zhang et al. (2022) tem desenho **transversal caso-controle** (*cross-sectional*), e não longitudinal ou intervencionista [1, 2]. Os resultados demonstram apenas **associações, correlações e mediação estatística/teórica**, sem prova causal ou de progressão temporal [1-4]. Os próprios autores ressaltam que dados transversais não permitem discernimento temporal e que desenhos longitudinais ou intervencionistas são necessários para estabelecer causalidade [1, 2].
* **Espécie e amostra (N):** Humanos adultos (18 a 60 anos, destros), sem comorbidades psiquiátricas de eixo I ou transtornos de personalidade antissocial/borderline [5]. Na análise estrutural (VBM), foram incluídos **102 participantes**: **49 pacientes com TAS** (30 homens/19 mulheres; idade 24,6 ± 5,3 anos; duração da doença 7,2 ± 4,1 anos, variação de 1 a 20 anos) e **53 controles saudáveis (HCs)** (31 homens/22 mulheres; idade 23,4 ± 3,3 anos) [6, 7]. Na análise funcional (rs-FC), foram incluídos **98 participantes** (46 TAS e 52 HCs), após exclusão de 3 pacientes e 1 HC por movimento excessivo da cabeça [6, 8].
* **Variáveis medidas:** Volume de substância cinzenta (GMV) via ressonância magnética estrutural (sMRI 3.0 T com VBM-DARTEL) [9-11]; conectividade funcional em estado de repouso (rs-FC) baseada em sementes com alteração de GMV [8, 9]; duração da doença (estimada retrospectivamente por relato de pacientes, familiares e prontuários) [12]; e gravidade pela escala *Liebowitz Social Anxiety Scale* (LSAS), composta por escore total (LSAST), fator de medo (LSASF) e fator de evitação social (LSASA) [7, 12].
* **Medição empírica de evitação social, evitação de olhar e desequilíbrio aproximação-evitação:** A **evitação social** foi medida apenas via subescala LSASA (escore maior no TAS: 32,2 ± 13,0 vs. 8,3 ± 6,0 nos HCs, *P* < 0,001) [7, 12]. A medição empírica de **evitação de olhar** (*gaze avoidance*) e de **desequilíbrio aproximação-evitação** (*approach-avoidance imbalance*) **NÃO CONSTA NA FONTE** [3-8, 10-21].
* **Efeitos significativos (GMV e rs-FC):** Pacientes com TAS apresentaram **menor GMV** no **putâmen esquerdo** (820 voxels, *T* = −4,722), **putâmen direito** (828 voxels, *T* = −5,197), **tálamo direito** (299 voxels, *T* = −4,975) e **para-hipocampo esquerdo** (153 voxels, *T* = −4,667) [15, 17]. Na rs-FC, o putâmen esquerdo mostrou maior conectividade com MTG/STG esquerdo (*T* = 4,810) e menor com cerebelo esquerdo (*T* = −4,999); o putâmen direito mostrou maior conectividade com STG/MTG esquerdo (*T* = 4,593) e menor com cerebelo direito (*T* = −4,465) [17, 19]. O tálamo direito apresentou maior rs-FC com MTG esquerdo (*T* = 4,433), MTG/STG direito (*T* = 5,027) e ITG/giro fusiforme direito (*T* = 4,291), e menor rs-FC com lobo límbico/ACC esquerdo (*T* = −5,227), SMA/SFG esquerdo (*T* = −4,997), tálamo esquerdo (*T* = −5,195) e cerebelo (*T* = −4,392) [17-19].
* **Correlações parciais significativas (controlando sexo, idade, TIV e FD médio):** No grupo TAS, o menor GMV no putâmen bilateral correlacionou-se inversamente com a duração do TAS (esquerdo: *r* = −0,34, *P* = 0,021; direito: *r* = −0,407, *P* = 0,005) [3]. A menor rs-FC do tálamo direito com o lobo límbico/ACC (*r* = 0,355, *P* = 0,020) e com o cerebelo (*r* = 0,321, *P* = 0,036) correlacionou-se positivamente com a duração do TAS [3].
* **Mediações estatísticas significativas:** A rs-FC mediou parcialmente a associação entre GMV e diagnóstico de TAS nos pares putâmen esquerdo e cerebelo esquerdo (efeito indireto = −8,872; IC 95% [−23,424, −1,976]), putâmen direito e cerebelo direito (efeito indireto = −5,733; IC 95% [−14,858, −0,548]), tálamo direito e SMA (efeito indireto = −8,162; IC 95% [−21,246, −2,366]) e tálamo direito e MTG direito (efeito indireto = −7,664; IC 95% [−18,595, −2,286]), todos com *P* < 0,05 [4]. Um modelo reverso (X = FC, M = GMV, Y = diagnóstico) também foi significativo, confirmando que a direção causal não é determinada [1].
* **Efeitos NÃO significativos:** Nenhuma região cerebral teve maior GMV no grupo TAS em comparação aos HCs [15, 17]. A semente do para-hipocampo esquerdo não apresentou diferenças significativas de rs-FC entre grupos [19]. **Não houve associação significativa** entre as alterações estruturais ou funcionais encontradas e os escores da LSAS (incluindo o fator de evitação social LSASA) [3, 22].

---

### (B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão

* **Desequilíbrio aproximação-evitação no putâmen (estriado dorsal):** Na Discussão, os autores citam trabalhos prévios sobre o papel do putâmen em aprendizagem social, controle motor/cognitivo e processamento de recompensas (Pennartz et al., 2009; Lago et al., 2017) e sobre a ausência de preponderância no putâmen para recompensas sociais em relação a punições sociais no TAS (Cremers et al., 2014) [23, 24]. A partir dessas referências secundárias, os autores apenas **especulam** que alterações estruturais no putâmen poderiam estar envolvidas no desequilíbrio do sistema neural de motivação aproximação-evitação subjacente ao TAS [23].
* **Evitação de olhar (*gaze avoidance*):** Na Discussão sobre o circuito cortico-tálamo-cerebelar (especificamente ao comentar a redução de conectividade no circuito SMA-tálamo-cerebelar, e não no putâmen), os autores citam Conty et al. (2012) sobre integração precoce de olhar, gestos e emoções no sistema motor (SMA e córtex pré-motor) e Weeks et al. (2013) para afirmar que a evitação de olhar diante de estímulos emocionais é uma característica importante no TAS [25, 26].
* **Evitação social como consequência da disfunção do circuito CSTCere:** Na Discussão, os autores inferem de forma interpretativa que a disfunção do circuito cortico-striato-tálamo-cerebelar (CSTCere) pode contribuir para medo excessivo e evitação de interações sociais, sem haver correlação empírica significativa com a LSASA nos dados do estudo [3, 27].
* **Interpretação de progressão temporal:** A leitura de que maior duração do TAS leva a dano mais grave nos núcleos subcorticais é uma interpretação dos autores na Discussão para uma correlação transversal, não uma evidência longitudinal [1, 22].

---

### (C) VEREDITO PADRONIZADO

**`Parcial`**

**Justificativa:** O estudo confirma apenas uma correlação transversal inversa entre a duração do TAS e menor volume de substância cinzenta no putâmen bilateral, mas seu desenho transversal caso-controle não permite inferir redução "progressiva" ou causalidade, além de não ter medido empiricamente a evitação de olhar nem o desequilíbrio aproximação-evitação (que aparecem apenas como citações secundárias e interpretações na discussão, sem correlação significativa sequer com o escore de evitação social LSASA).

---


## Rodada de Ampliação (`translacao_preclinica`)

## Ref (7) — Lei et al. (2025)
- **UUID:** `731e7445-7c01-41be-9d17-f3e960f87373`
- **Categoria de risco:** `translacao_preclinica`
- **Fonte no manifesto:** Chronic Stress-Associated Depressive Disorders: The Impact of HPA Axis Dysregulation and Neuroinflammation on the Hippocampus—A Mini Review - PMC
- **Afirmação no relatório:** O relatório cita (7) na Seção 4.2 (junto com 8 e 18) para afirmar que microglia ativada por estresse dispara NLRP3/NF-κB/MAPK, TNF-α degrada junções da BHE (occludin, claudin-5) e recruta monócitos via CCL2 microglial, e na Seção 4.1 para atrofia/neurogênese hipocampal.
- **Pergunta:** O relatório cita esta fonte (7) para afirmar que microglia ativada por estresse dispara o inflamassoma NLRP3, que TNF-α degrada junções da barreira hematoencefálica (occludin, claudin-5) e recruta monócitos via CCL2 microglial, além de perda de neurogênese/espinhas hipocampais. Essas afirmações específicas (em especial TNF-α degradando occludin/claudin-5 e recrutamento de monócitos via CCL2 microglial) constam na fonte? Se sim, são citações secundárias de modelos animais (roedores) ou há evidência empírica direta em humanos na fonte?

**(A) O que os autores mediram/testaram empiricamente neste trabalho**

* **Desenho do estudo:** Trata-se exclusivamente de uma minirrevisão narrativa (*Mini Review*) publicada em 2025, não havendo coleta de dados primários, experimentos próprios ou testes estatísticos realizados pelos autores [1, 2].
* **Amostra (N), espécie, variáveis e efeitos empíricos próprios:** **NÃO CONSTA NA FONTE** (os autores apenas sumarizam achados pré-existentes da literatura sobre eixo HPA, neuroinflamação, estresse oxidativo e alterações hipocampais) [2, 3].
* **Prova causal vs. associação:** Não há prova causal empírica gerada por este artigo; o texto apenas sintetiza associações e mecanismos causais propostos em estudos citados de terceiros [2-4].

**(B) O que é apenas citação secundária de outros autores**

* **Ativação de microglia e inflamassoma NLRP3 por estresse:** O texto relata, por citação secundária, que o estresse psicossocial ativa o inflamassoma NLRP3 (notadamente via DAMPs endógenos), induzindo mediadores pró-inflamatórios associados a maior gravidade da depressão, com base em estudos em roedores (ratos e camundongos) [5, 6]. O aumento de glicocorticoides também é citado como gatilho para ativação microglial e liberação de prostaglandinas e leucotrienos [5]. Estudos humanos citados para ativação microglial referem-se apenas a cérebros *post-mortem* (córtex frontal, cíngulo anterior e tálamo) e neuroimagem PET com superexpressão de TSPO, sem mensuração direta de NLRP3 em humanos [5, 6].
* **TNF-α degradando junções da barreira hematoencefálica (occludin, claudin-5):** O texto afirma genericamente que o TNF-α pode reduzir a expressão de proteínas de junções estreitas (*tight junction protein expression*), aumentando a permeabilidade da barreira hematoencefálica (BHE) e gerando lacunas maiores entre células endoteliais [7]. Contudo, a menção específica às proteínas **occludin** e **claudin-5** **NÃO CONSTA NA FONTE**. As referências associadas a esse trecho são outras revisões e um modelo *in vitro* em células endoteliais murinas (`bEnd.3`) [6-8].
* **Recrutamento de monócitos via CCL2 microglial:** O texto cita secundariamente que o TNF liberado por **células hepáticas inflamadas** (e não diretamente por estresse psicossocial isolado) induz a produção de CCL2 pela microglia, levando ao recrutamento de monócitos para o cérebro e eventual lesão cerebral [5]. A referência citada é um estudo pré-clínico de inflamação em órgão periférico [6].
* **Perda de neurogênese e de espinhas hipocampais:** São citados secundariamente estudos em roedores demonstrando retração dendrítica apical em CA3 (20% a 30%), redução de densidade de espinhas dendríticas em CA1 e CA3 (15% a 25% mediada por CRH/CRFR1) e queda de 50% nos níveis de BDNF no giro denteado com supressão da neurogênese [9-11]. Em humanos, a fonte cita apenas estudos *post-mortem* de atrofia neuronal hipocampal, cultura de células progenitoras hipocampais humanas tratadas com IL-1β e redução volumétrica do hipocampo por ressonância magnética em 1.000 pacientes com depressão unipolar [7, 9, 11, 12].
* **Evidência empírica direta em humanos para NLRP3, degradação de occludin/claudin-5 e recrutamento de monócitos via CCL2:** **NÃO CONSTA NA FONTE**.

**(C) Veredito padronizado**

`Parcial` — A fonte é uma minirrevisão sem dados empíricos próprios que menciona por citação secundária a ativação de NLRP3 por estresse (em roedores), a redução genérica de proteínas de junções estreitas por TNF-α (sem citar occludin ou claudin-5), o recrutamento de monócitos via CCL2 microglial induzido especificamente por TNF de células hepáticas inflamadas (modelo periférico) e a perda de espinhas e neurogênese hipocampais (predominantemente em roedores), sem apresentar evidência empírica direta em humanos para esses mecanismos específicos [1, 5, 7, 9, 10].

---

## Ref (8) — Girotti et al. (2024)
- **UUID:** `f943a579-e813-4529-90c5-e7b0c820179c`
- **Categoria de risco:** `translacao_preclinica`
- **Fonte no manifesto:** Effects of chronic stress on cognitive function – From neurobiology to intervention - PMC
- **Afirmação no relatório:** O relatório cita (8) na Seção 4.2 (junto com 7 e 18) para ativação de NLRP3, degradação de occludin/claudin-5 na BHE por TNF-α e recrutamento de monócitos via CCL2 microglial, e na Seção 4.1 para perda de espinhas CA1/CA3 (15-25%) via CRH-CRFR1/F-actina e retração dendrítica no OFC/mPFC.
- **Pergunta:** O relatório cita esta fonte (8) para degradação de junções da BHE (occludin, claudin-5) por TNF-α, recrutamento de monócitos via CCL2 microglial e perda de espinhas CA1/CA3 via CRH-CRFR1/F-actina. Essas afirmações constam na fonte como citações secundárias de modelos animais (roedores) ou há evidência empírica direta em humanos para esses mecanismos celulares/moleculares específicos?

### (A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho

* **Desenho, espécie/amostra (N), variáveis e resultados:** **NÃO CONSTA NA FONTE** coleta ou testagem empírica própria. O artigo de Girotti, Bulin e Carreno (2024) é exclusivamente uma **revisão narrativa de literatura** (*"In this review, we will present an overview..."*), conforme explicitado no resumo e na declaração de contribuição dos autores (*"Writing – review & editing, Writing – original draft, Conceptualization"*) [1-4].
* **Causalidade vs. associação:** Não há geração de dados experimentais inéditos nem prova causal ou correlacional conduzida diretamente pelos autores neste manuscrito [3, 4].

---

### (B) O que é citação secundária de outros autores na revisão

* **Degradação de junções da BHE (occludin, claudin-5) por TNF-α:** **NÃO CONSTA NA FONTE**.
* **Recrutamento de monócitos via CCL2 microglial:** **NÃO CONSTA NA FONTE**. O texto apenas menciona, como citações secundárias em roedores, que o estresse crônico intermitente por frio sensibiliza a atividade neuroimune no córtex pré-frontal e hipotálamo e aumenta a neuroinflamação induzida por micróglia no hipocampo [5].
* **Perda de espinhas CA1/CA3 via CRH-CRFR1/F-actina:** Consta **apenas como citação secundária de modelos animais (roedores)**, sem evidência empírica direta em humanos [6, 7].
  * Na seção 2.2, os autores citam estudos prévios indicando que o aumento de CRH após estresse crônico prejudica a cognição principalmente via receptores **CRFR1**, produzindo alterações de plasticidade cortical e hipocampal, **despolarização de actina em espinhas** (*"spine actin depolarization"*, sem usar a sigla literal "F-actina") e **perda seletiva de espinhas** (*"selective loss of spines"*) [6].
  * Na seção 2.3, os autores citam estudos em **roedores** demonstrando redução na densidade de espinhas apicais nas sub-regiões hipocampais **CA1 e CA3** após pelo menos 3 semanas de estresse por contenção diária, além de retração dendrítica apical em **CA3** [7].
  * **Evidência em humanos citada na fonte:** Para humanos, a revisão cita apenas estudos sobre prejuízos de memória declarativa verbal, variações no volume hipocampal e cortical (como na síndrome de Cushing ou após altas doses de glicocorticoides) e interação entre polimorfismos do gene **CRHR1** e estresse precoce na memória de trabalho, sem mensuração direta desses mecanismos celulares ou moleculares [8, 9].

---

### (C) VEREDITO PADRONIZADO

**`Parcial`**

**Justificativa:** A fonte não menciona degradação da BHE (occludin, claudin-5) por TNF-α nem recrutamento de monócitos via CCL2 microglial, trazendo apenas como citações secundárias de modelos animais (roedores) a perda de espinhas em CA1/CA3 e a despolarização de actina mediada por CRH-CRFR1, sem evidência empírica direta em humanos para esses mecanismos celulares e moleculares [5-8].

---

## Ref (13) — Gong (2025)
- **UUID:** `639c3994-8eed-49da-84f9-16a08417ec89`
- **Categoria de risco:** `translacao_preclinica`
- **Fonte no manifesto:** Frontiers | Research progress on the neural circuits mechanisms of anxiety
- **Afirmação no relatório:** O relatório afirma na Seção 5.1 (sem ressalva de espécie) que projeções BNST–parabraquial desaceleram a frequência respiratória durante a ansiedade sustentada (em contraste com a hiperventilação do medo) (13).
- **Pergunta:** O relatório afirma na Seção 5.1 (sem ressalva de espécie) que projeções BNST–núcleo parabraquial desaceleram a frequência respiratória durante a ansiedade sustentada (em contraste com a hiperventilação do medo). Na fonte (13), essa afirmação é uma citação secundária baseada em modelos animais (ex.: optogenética em roedores) ou há evidência empírica direta em humanos demonstrando que projeções BNST–parabraquial desaceleram a frequência respiratória na ansiedade?

**(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho**
* **Desenho:** Artigo de revisão narrativa (*review article*) que sintetiza estudos prévios sobre circuitos neurais da ansiedade, sem coleta ou testagem empírica própria pelo autor [1-3].
* **Espécie/amostra (N):** NÃO CONSTA NA FONTE (não há amostra empírica própria testada neste trabalho) [1, 3].
* **Variáveis medidas:** NÃO CONSTA NA FONTE [1, 3].
* **Números exatos e direção dos efeitos (significativos vs. não significativos):** NÃO CONSTA NA FONTE [1, 3].
* **Prova causal vs. associação/correlação:** NÃO CONSTA NA FONTE (o trabalho não realiza experimentos causais nem análises estatísticas próprias) [1, 3].

**(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão**
* Na Seção 2 (*The role of BNST in anxiety regulation*), a afirmação de que projeções entre o núcleo leito da estria terminal (BNST) e o núcleo parabraquial (PB) regulam padrões respiratórios e reduzem a frequência respiratória, em contraste com a resposta hiperventilatória observada no medo, é uma citação secundária atribuída a Kim et al. (2013) [4, 5].
* O texto da fonte restringe explicitamente esse achado a camundongos (*"in mice"*), acrescentando que a ativação da via BNST–PB em ambientes ansiogênicos exacerba a ansiedade (citando Kim et al., 2013) [4, 6].
* Não há na fonte citação de evidência empírica direta em humanos demonstrando que projeções BNST–PB desaceleram a frequência respiratória na ansiedade: os estudos humanos envolvendo o BNST citados na revisão tratam de reatividade fásica e hiperativação em neuroimagem funcional (fMRI) diante de ameaças (Clauss et al., 2019; Figel et al., 2019; Wang et al., 2021) ou de estimulação cerebral profunda (DBS) do BNST (Dijk et al., 2013) [4, 7].
* O detalhamento metodológico de Kim et al. (2013) (como o uso específico de optogenética nessa via BNST–PB) não é especificado na passagem sobre respiração, embora o texto cite estudos optogenéticos prévios de Kim et al. (2013) em outras sub-regiões do BNST [4, 8, 9].

**(C) VEREDITO PADRONIZADO**
**Citação secundária** — Na fonte auditada, a redução da frequência respiratória pelas projeções BNST–núcleo parabraquial (em contraste com a hiperventilação do medo) é apresentada exclusivamente como citação secundária de estudo em camundongos (Kim et al., 2013), sem qualquer evidência empírica direta em humanos [4, 5].

---
