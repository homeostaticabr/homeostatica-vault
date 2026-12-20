# Ficha de Extração — Pesquisa 17

## 1. Cabeçalho

| Campo | Valor |
|---|---|
| Pesquisa | 17 |
| Título | Custo do Não-Tratamento da Desregulação Emocional no Brasil e Metodologias de ROI para Programas Corporativos de Saúde Mental |
| Arquivo canônico | `Pesquisas Temporárias/Pesquisa 17 — Custo do não-tratamento e ROI.md` |
| Extensão conferida | 16.587 palavras; 452 linhas (`wc -w -l`, arquivo não vazio; confere com o parametrizado) |
| Data da ficha | 26/11/2026 |
| Brief de destino | Brief 05 — Evidência, Métricas e ROI |
| Link do relatório | `https://share.gemini.google/J93yGvSHZUwb` (P17, linha 1) |

## 2. Metadados
**Escopo.** Quatro perspectivas — indivíduo/família, empregador, operadora e sociedade/Estado — e, na segunda metade, métodos de avaliação econômica e ROI corporativo. O corpo cobre absenteísmo (§3), presenteísmo (§4), rotatividade e contencioso (§5), sinistralidade (§6), impacto agregado (§7), métodos (§8), evidência de ROI (§9), calculadora paramétrica com sensibilidade (§10), benchmarks setoriais (§11), guardrails de comunicação (§12), lacunas (§13) e limitações (§14). A ausência de RCT ou avaliação econômica revisada por pares no Brasil é tratada como achado (§9).

**Geografia.** Brasil: INSS/SINTESE, IBGE CEMPRE e PNAD, ANS, TST/CNJ, Novo CAGED/MTE, FIEMG, IESS/CEDEPLAR, FGV EAESP e universidades. A evidência de ROI é internacional (Alemanha, Reino Unido, Canadá, Holanda, EUA, OCDE), com país, ano, moeda e perspectiva declarados e transposição linear vedada. Saúde Humana (CNAE Q) tem 31.338 benefícios válidos (14,28%), 13,3% de B91, custo de R$ 2.340/vida e a melhor evidência brasileira de presenteísmo (WLQ de 10,17% em enfermagem).

**Período.** Séries de 2021–2025 divulgadas em 2026; salários de 2024 (CEMPRE) e rendimento de 3T2026 (PNAD); projeções 2026–2027; FIEMG com microdados de 2019; estudos de 2013, 2012–2017 e 2019–2020. Cada valor traz seu ano de origem (§14, limitação 1).

**Método.** Síntese hierarquizada de registros administrativos, estudos observacionais, revisões e meta-análises, modelagem de equilíbrio geral e simulação paramétrica. Legenda do protocolo preservada: (a) dado oficial, (b) estimativa de terceiros, (c) cálculo próprio, (d) hipótese; o relatório não tem legenda nativa, logo não há conversão. A calculadora combina (a) salários/encargos, (b) coeficientes importados e (c) saídas financeiras.

**Limitações declaradas.** Seis em §14: assincronia pré-pandemia; subregistro das bases (87,01% sem CNAE); ausência de RCT econômico no Brasil; caráter ilustrativo da modelagem; heterogeneidade de fontes de mercado; suspensão das sanções de riscos psicossociais da NR-1 na ADPF 1.316 (nov/2026).

**Link.** `https://share.gemini.google/J93yGvSHZUwb`; links das fontes no campo 11.
## 3. Decisões que informa
1. **Arquitetura da calculadora de ROI.** O §10 especifica três blocos (absenteísmo pago, presenteísmo ajustado, rotatividade evitável), fórmulas, parâmetros e saídas de ROI, BCR, payback e break-even por vida. A decisão informada é sobre o cálculo — identidade do WPAI, ε = 0,80 e φ_CFO —, não sobre preço ou promessa.

2. **Custo por perspectiva com fronteira de pagador.** §2 a §7 repartem fluxos entre empregador, INSS, operadora, família e sociedade. Salários após o 16º dia, economias para o SUS e cuidado familiar são transferências, não caixa corporativo (§10, itens 1 e 5).

3. **Faixas em vez de múltiplo único.** Conservador/Base/Otimista (adoção 15%/30%/50%), break-even de R$ 26,64 / 117,77 / 348,71 por vida, amplitude -1,5:1 a 11,0:1 e IC -0,34 a 4,17. A decisão informada é comunicar faixas com premissas, não adotar "4:1".

4. **Recorte setorial e hierárquico.** Custo por vida de R$ 1.682 (Varejo) a R$ 5.935 (Financeiro) e de R$ 1.368 (operacional) a R$ 17.593 (executivo): salário, dias, B91 e reposição seguem o recorte do contratante (§11).

5. **Governança de claim.** §12 distingue custo observado, benchmark, economia projetada e resultado comprovado, e registra riscos do CONAR art. 27 §7º, CDC por vulnerabilidade, boa-fé objetiva (art. 422) e churn de renovação.
## 4. Números indispensáveis

As tabelas do relatório não são numeradas; nesta ficha adota-se numeração sequencial global (T1 = primeira tabela de §2, T2 = segunda de §2, T3 = de §3, e assim por diante), com o título da tabela indicado em cada locator.

| ID | Afirmação | Valor | Unidade | Recorte | Tipo | Confiança | Locator | Caveat |
|---|---|---|---|---|---|---|---|---|
| P17-N01 | Concessões por transtornos mentais em 2025 | 559.983 (+197,7% vs. 188.138 em 2021); 12,80% do RGPS | concessões | Cap. V CID-10, RGPS, benefícios >15 dias | a | alta | P17 §1, achado 1; §3/T3 (linha MPS/SINTESE) | Contagens, não CPFs únicos; 87,01% sem CNAE; exclui atestados ≤15d, estatutários e informais |
| P17-N02 | Concessões temporárias e custo previdenciário em 2025 | 546.254 (+15,66% vs. 472.328 em 2024); ~R$ 3,5 bi | concessões / R$ | B31+B91, RGPS | a/c | alta (contagem) / média (custo) | P17 §3/T3 (linha MPS Temporários); §1, achado 1 | Custo estimado pela média de 2024 (~R$ 2.140/mês × 3 meses); base aberta preliminar 534.904; reconciliação 546.316 (62 registros) |
| P17-N03 | Presenteísmo supera absenteísmo na depressão no Brasil | 4,25×; US$ 63,32 bi vs. US$ 14,89 bi/ano (2,82% vs. 0,66% do PIB) | razão / US$ bi | Brasil, ocupados com depressão, WHO-HPQ, dados 2013 PPP | b | média | P17 §4/T4 (linha WHO-HPQ); §1, achado 1; §7 | Autorrelato online, só depressão; Abordagem do Capital Humano tende a superestimar; faixa do Reino Unido é 3,4× (£24 bi vs. £7 bi) |
| P17-N04 | Custo anual do não-tratamento na empresa modelo | R$ 1.253.145/ano = R$ 2.506/vida/ano; R$ 235.256 absenteísmo + R$ 575.488 presenteísmo + R$ 442.401 rotatividade | R$/ano; R$/vida/ano | 500 vidas, salário CEMPRE 2024 R$ 3.932,45, Lucro Real | c | média | P17 §10, parágrafo 1 de "Análise de Sensibilidade"; abertura do relatório | Simulação, não custo observado; coeficientes de redução são hipóteses importadas; o resumo arredonda para "R$ 1,25 milhão" |
| P17-N05 | Custo direto de um dia útil perdido | R$ 313,67 (Lucro Real) / R$ 249,46 (Simples Nacional); 227 dias úteis | R$/dia | Encargos CLT de 18,11 salários/ano (LR) e 14,40 (SN); salário R$ 3.932,45 | c | média | P17 §3, "Custo por Dia Perdido, Substituição e Limitações", parágrafo 1; §10/T8 | Sem multa rescisória de 40% do FGTS nem benefícios voluntários; varia de R$ 168,80 (micro) a R$ 672,46 (financeiro) |
| P17-N06 | Taxa oficial de rotatividade | 33,64% (26,59 mi admissões; 25,32 mi desligamentos; estoque de 48,47 mi) | % a.a. | Novo CAGED/MTE 2025, CLT, 12 meses | a | alta | P17 §5, "Rotatividade (Turnover)", parágrafo 1; §10/T8 (T_base) | "56%" citado na imprensa é crescimento pré-pandemia, não taxa; varejo 15%–38% |
| P17-N07 | Condenação por dano moral em Burnout | mediana R$ 25.000,00; média R$ 37.485,00; máximo R$ 330.489,26 | R$ | 360 condenações de 1.817 decisões, MDN/jul 2026, TRTs/TST | b | média | P17 §5, "Custos Jurídicos Trabalhistas", parágrafo 2; §2/T1 (linha Empregador) | Valores nominais sem atualização; 82,2% entre R$ 10 mil e <R$ 100 mil; só 32,4% dos pedidos procedentes em 108 acórdãos do Jota |
| P17-N08 | Peso do plano de saúde na folha e sinistralidade | 15,8% da folha; R$ 709,50/empregado/mês; sinistralidade 81,7% em 2025 | % / R$/mês / % | Mercer Marsh 32ª (n = 1.007 empresas); ANS 2025 | a/b | alta/média | P17 §6, parágrafo 1; §1, achado 3 | 81,7% recuou de 89,0% (2022) por repasse de reajuste; abaixo de 30 vidas não há captura individual de sinistralidade |
| P17-N09 | Expansão da demanda assistencial em saúde mental | 34,9 mi consultas psicológicas em 2022 (+60,8%); R$ 269 mi em psicoterapia (+49,4%) | consultas / R$ | Saúde suplementar, D-TISS/ANS, IESS 2024 | a | alta | P17 §6/T5 (linhas "Consultas psicológicas" e "Despesas com procedimentos em psicoterapia"); §1, achado 3 | Efeito da RN 539/2022, que extinguiu o limite de 18–40 sessões; microdados de 2018–2022 divulgados em 2024 |
| P17-N10 | Multiplicador de custo por comorbidade comportamental | 2,8× a 6,2× em despesas médicas totais | multiplicador | Milliman 2020, EUA, condição comportamental + doença crônica | b | média | P17 §6, "Relação entre saúde mental e custo total de saúde", parágrafo 1; §1, achado 3 | Explicitamente externo ao Brasil; nenhum estudo atuarial público brasileiro quantificou o efeito; coorte canadense (+71,7%) é número distinto |
| P17-N11 | Retorno médio na meta-análise ocupacional | ROI 1,92 (IC 95%: -0,34 a 4,17; p = 0,096); absenteísmo -0,18 dia (IC -2,80 a 2,43) | razão / dias | 23 estudos (12 de ROI, 11 de absenteísmo), 8 setores, OCDE | b | média | P17 §9/T7 (linha "Meta-análise SJWEH (2025)"); §8, item 3 | IC cruza zero; só o subgrupo saúde mental/estresse foi significante; 50% dos primários com baixo risco de viés (JBI) |
| P17-N12 | Múltiplo promocional mais citado e sua dispersão | £4,70:£1; faixa -1,5:1 a 11,0:1 | razão £:£ | Deloitte UK 2024, 26 estudos desde 2011 | b | média/baixa | P17 §9/T7 (linha "Deloitte UK (2024)"); §1, achado 4 | Extraiu apenas ROIs reportados como significantes (viés de seleção/publicação); agrega observacionais e experimentais |
| P17-N13 | Probabilidade de retorno positivo no RCT alemão autoguiado | 78% a €99/participante; 14% de probabilidade negativa a €299 | probabilidade / € | _JMIR_ 2024, N = 396, Alemanha, 6 meses | b | média | P17 §9/T7 (linha "Intervenções Digitais e Autosserviço"); §1, achado 4 | Lista de espera como controle, 76,3% feminino, presenteísmo via Osterhaus (superestima), 96% winsorizado; 80% a €20k/QALY é perspectiva social |
| P17-N14 | Teto de custo por vida para break-even | R$ 26,64 (u = 15%) / R$ 117,77 (u = 30%) / R$ 348,71 (u = 50%); R$ 230,69–272,69 em Tecnologia/Financeiro no base | R$/vida/ano | Empresa modelo 500 vidas, CEMPRE 2024, Lucro Real | c | média | P17 §10/T9 (linha "TCO Máximo de _Break-Even_ por Vida/Ano"); §1, achado 5 | Testes A e B usam TCO hipotético de R$ 100 e R$ 200/vida, não preço comercial; BCR apenas com hard savings: 0,14x/0,53x/1,47x |
| P17-N15 | Impacto macroeconômico modelado pela FIEMG | -2,8% do PIB potencial (R$ 179,15 bi) no choque direto; -4,7% (-R$ 282 bi) no efeito sistêmico; 800.719 empregos (615 mil–978 mil) | % PIB / R$ bi / empregos | EGC de 67 setores, base 2015, PNS/SCN/GBD 2019 | b | média | P17 §7, "Impacto agregado no PIB, emprego e arrecadação", parágrafo 1; §2/T1 (linha Sociedade) | Microdados pré-pandêmicos; VBP de -R$ 397,2 bi tem faixa R$ 302,5–489,1 bi; os R$ 468 bi/ano da imprensa são aplicação linear de 4% do PIB |

## 5. Tabelas que importam

Valores preservados; toda condensação declarada; nenhuma linha suprimida.

**T1 — Mapa de custos por perspectiva (P17 §2/T1).** Omitida a coluna "Lacunas Críticas", recuperada no campo 8; nenhuma linha omitida.

| Perspectiva | Categorias principais | Evidência brasileira (valor, ano, natureza) | Benchmark internacional |
|---|---|---|---|
| Indivíduo e Família | Perda de renda, desembolso privado, cuidado informal, endividamento | Perda de 9% (faixas médias) a 35,7%–69,2% acima do teto de R$ 8.475,55; 53% pagam até R$ 300/mês (Serasa/Opinion Box 2024); 77% dos psicotrópicos fora do SUS (2026); R$ 340,74/sessão (CFP/DIEESE, jul/2026); 50% da renda mensal em cuidado de jovens (CISM/FAPESP 2026); 55% com dificuldades financeiras (Serasa 2024) | Gap de emprego de -26 p.p. e +35% de risco educacional (OCDE, 31 países, 2021); causalidade bidirecional pobreza-depressão (Ridley et al., _Science_, 2020) |
| Empregador | Absenteísmo, substituição, presenteísmo, rotatividade, plano de saúde, FAP/RAT, ações trabalhistas | R$ 313,67/dia (LR, 227d; Varejo R$ 223,17 a Financeiro R$ 672,46); presenteísmo 10,17% no WLQ (Sousa 2023); R$ 77 bi/ano (R$ 71 bi turnover + R$ 6,3 bi presenteísmo; Flash/FGV 2025); mediana R$ 25.000 em dano moral (MDN 2026); multas NR-28 de R$ 670 a R$ 6.708 | Reino Unido: £51 bi/ano (£24 bi presenteísmo, £20 bi turnover, £7 bi absenteísmo); multiplicador salarial em equipe 1,28 mediano / 1,61 médio (Nicholson 2006); reposição de 21%–23,5% a 213% em executivos (CAP/WCEG) |
| Operadora de Plano de Saúde | Consultas, psicoterapia ilimitada, internações, pronto-socorro, comorbidades | 53,1 mi de beneficiários (set/2026); sinistralidade 81,7% (2025); 34,9 mi consultas em 2022 (+60,8%); R$ 269 mi em psicoterapia; 267 mil internações (+26,0%); inflação médica 9,7%–11,1% (Aon/WTW) | Comorbidade comportamental + crônica: 2,8× a 6,2× em custos médicos (Milliman 2020, EUA); coorte Canadá $ 38.250 vs. $ 22.280 em 3 anos |
| Sociedade e Estado | PIB, emprego, arrecadação, INSS, SUS, carga DALY/YLD | -2,8% do PIB (R$ 179,15 bi) e -4,7% (-R$ 282 bi), -800.719 empregos (FIEMG 2026, dados 2019); 559.983 concessões em 2025, ~R$ 3,5 bi; estoque de R$ 7,4 bi/ano (2019–2020); SUS 1,2%–1,7% do gasto federal; 24,9% dos YLDs; 13.835 suicídios em 2020 | 12 bi dias/ano e US$ 1 tri/ano (OMS/OIT); US$ 5 tri/ano (Arias et al., 2022); UE-28 >4% do PIB (OCDE 2021) |

**T2 — Instrumentos de presenteísmo (P17 §4/T4).** Omitida a coluna de valoração e limitações, retomada no campo 6; nenhuma linha omitida.

| Instrumento / estudo | País, ano, população | Janela e escopo | Estimativa de perda |
|---|---|---|---|
| WPAI — Jain et al. (2022) | EUA, N = 39.331 (8.853 com depressão) | 7 dias; 4 escores 0–100% | Presenteísmo 20,1% vs. 9,1%; absenteísmo 4,8% vs. 1,8%; perda laboral total 22,1% vs. 9,9% |
| WLQ — Sousa et al. (2023) | Brasil, Cuiabá/MT, n = 291 enfermagem | 14 dias; 25 itens, 4 domínios | TMC associados a 10,17% de comprometimento; OR = 4,27 (IC 2,43–7,67) no SPS-6 |
| WHO-HPQ — Evans-Lacko & Knapp (2016) | Brasil, n ≈ 1.000, dados 2013 | 28 dias; desempenho absoluto e relativo | US$ 5.788 PPP/pessoa/ano; agregado US$ 63,32 bi (2,82% do PIB), 4,25× o absenteísmo |
| Flash / FGV EAESP — _Engaja S/A_ (2025) | Brasil, n = 5.397, estratificada pela RAIS 2023 | Autorrelato de horas diárias perdidas | R$ 6,3 bi/ano de presenteísmo dentro de R$ 77 bi; 1 em 5 com ansiedade, insônia ou fadiga diária |
| Dissertação UFTM | Brasil, n = 106 gestores | Observacional transversal | 51,9% de prevalência; 45,2% dos presenteístas com queda de desempenho |
| Ansiedade pura e Burnout isolados | Brasil / internacional | WPAI, WLQ ou HPQ | No Brasil: não encontrado; internacional: efeito total 0,57 em docentes e 9,9 dias presenteístas com cuidado interrompido |

**T3 — Evidência de ROI por intervenção (P17 §9/T7).** Omitidas as colunas de desenho e de horizonte/custo, recuperadas nos campos 4 e 7; 8 linhas mantidas.

| Tipo de intervenção | Estudo-chave | Retorno / custo-efetividade | Qualidade da evidência |
|---|---|---|---|
| 1. Programas abrangentes | Deloitte UK (2024) | £4,70:£1; -1,5:1 a 11,0:1; Triagem 5,9–6,3:1; Treinamento 5,0–6,0:1; Grupo 5,9–7,3:1; Universal 5,2–5,5:1; Individual 4,0–4,1:1 | Moderada a baixa; só ROIs significantes |
| 1. Programascorporativos longitudinal | Deloitte Canadá (2019) | CA$ 1,62:1 geral; CA$ 2,18:1 com ≥3 anos; raramente positivo antes de 3 anos | Moderada; 7 empregadores, sem controle |
| 1. Saúde ocupacional (meta-análise) | SJWEH (2025) | Absenteísmo -0,18 dia (IC -2,80 a 2,43); ROI 1,92 (IC -0,34 a 4,17) | Alta na síntese; moderada nos primários |
| 2. EAPs e acesso à terapia | Attridge / WOS nº 6 (2024) | US$ 5,11:1 modelado; break-even com 1% de utilização | Baixa a moderada; sem grupo controle, regressão à média |
| 2. Terapia ambulatorial e híbrida | Evernorth (2023), PHTI (2025), Deloitte UK | Deloitte 3,3–3,8:1; Evernorth US$ 915–2.565/15m e US$ 1.134–3.321/27m; PHTI +US$ 0,10 PMPM não-usuários e -US$ 0,68 com stepped care | Moderada |
| 3. Digitais e autosserviço | RCT iSMI (JMIR 2024), PHTI 2025, revisões 2024/2025 | 78% de ROI+ a €99, 14% negativo a €299; revisões 0,61–1,45; PHTI autoguiado -US$ 0,30 PMPM | Alta com ressalvas; 6 meses, Osterhaus, preço-elástico |
| 4. Mindfulness, apps isolados, bem-estar genérico | van Dongen 2016, Song & Baicker 2019, Jones 2019, Fleming 2024 | van Dongen nem custo-efetivo nem custo-benefício; BJ's/Illinois efeito nulo (IC descartou 84% das estimativas prévias); Fleming sem ganho | Muito alta nos RCTs; baixa-moderada em Fleming |
| 5. Gestão focada de estresse, insônia, burnout | Ebert 2018, Thiart 2016 (Alemanha) | Ebert €181 líquidos/participante (IC -6.043 a 1.042; ROI líquido 61%; razão 2,74); Thiart ROI 208% (razão 2,05; IC -0,88 a 5,29), €540 em presenteísmo vs. €78 em absenteísmo | Alta; ICs amplos cruzando zero, 6 meses |

**T4 — Sensibilidade da calculadora (P17 §10/T9).** Reproduzida integralmente: 12 linhas, nenhuma omitida.

| Parâmetro / saída (500 vidas, R$ 3.932,45, LR) | Conservador | Base | Otimista |
|---|---|---|---|
| Taxa de adoção sustentada (u) | 15% | 30% | 50% |
| Redução relativa (r_abs / r_pres / r_turn) | 10% / 15% / 5% | 15% / 25% / 12% | 25% / 35% / 20% |
| Fator de realização financeira (φ_CFO) | 50% | 75% | 100% |
| Economia em absenteísmo (E_abs) | R$ 3.529 | R$ 10.587 | R$ 29.407 |
| Economia em turnover evitável (E_turn) | R$ 3.318 | R$ 15.926 | R$ 44.240 |
| Subtotal _Hard Savings_ | R$ 6.847 | R$ 26.513 | R$ 73.647 |
| Economia em presenteísmo ajustado (E_pres) | R$ 6.474 | R$ 32.371 | R$ 100.710 |
| Economia bruta anual total (E_total) | R$ 13.321 | R$ 58.884 | R$ 174.357 |
| TCO máximo de break-even por vida/ano | R$ 26,64 | R$ 117,77 | R$ 348,71 |
| Teste A (TCO hipotético R$ 100/vida; R$ 50.000/ano): BCR / ROI / Payback | 0,27x / -73,4% / 45,0m | 1,18x / +17,8% / 10,2m | 3,49x / +248,7% / 3,4m |
| Teste A (apenas hard savings, φ_CFO = 0%): BCR hard-only | 0,14x | 0,53x | 1,47x |
| Teste B (TCO hipotético R$ 200/vida; R$ 100.000/ano): BCR / ROI / Payback | 0,13x / -86,7% / 90,1m | 0,59x / -41,1% / 20,4m | 1,74x / +74,4% / 6,9m |

**T5 — Custos paramétricos por setor (P17 §11/T10).** Omitida a coluna de dinâmica setorial, retomada no campo 7; 7 linhas mantidas.

| Setor (CNAE 2.0) | Salário médio (CEMPRE 2024) | Custo/dia LR / SN | Benefícios Cap. V 2021–2025 | % B91 | Custo anual/vida (LR) |
|---|---|---|---|---|---|
| Financeiro e Seguros (K) | R$ 8.430,55 | R$ 672,46 / R$ 534,80 | 23.266 (10,60%) | 26,7% (6.209) | R$ 5.935 |
| Tecnologia / Info & Com (J) | R$ 6.937,59 | R$ 553,38 / R$ 440,09 | 5.941 (2,71%) | 12,1% (718) | R$ 5.058 |
| Educação (P) | R$ 4.562,62 | R$ 363,94 / R$ 289,43 | 5.938 (2,71%) | 1,7% (98) | R$ 2.867 |
| Indústria de Transformação (C) | R$ 4.110,68 | R$ 327,89 / R$ 260,77 | 30.699 (13,99%) | 3,2% (974) | R$ 2.509 |
| Saúde Humana e Serv. Sociais (Q) | R$ 3.671,61 | R$ 292,87 / R$ 232,91 | 31.338 (14,28%) | 13,3% (4.176) | R$ 2.340 |
| Comércio / Varejo (G) | R$ 2.797,83 | R$ 223,17 / R$ 177,48 | 37.682 (17,17%) | 5,9% (2.237) | R$ 1.682 |
| Serviços (I, N, S, L, M) | R$ 2.080,17 a R$ 4.309,75 | R$ 165,92 a R$ 343,77 (LR) | N: 15.539 (7,08%); S: 8.673 (3,95%) | N: 6,2%; S: 5,5% | Variável por subseção |

## 6. Definições e critérios
**Perspectiva** delimita fluxos: após o 16º dia o salário é custo do INSS, não da empresa (§10, item 1); externalidades do SUS e da família não entram no DRE. **Adoção efetiva sustentada (u)** é dose mínima sustentada, não cadastro/login, e é a variável mais sensível da calculadora.

**Absenteísmo** tem três faixas: até 15 dias pagos pelo empregador; 16 a 90 e acima de 90 dias com INSS. No B91 o empregador mantém FGTS de 8%, estabilidade de 12 meses e sofre o FAP (0,5–2,0 sobre o RAT): na folha de R$ 2 milhões/mês com RAT de 3%, o gasto anual vai de R$ 390 mil a R$ 1,56 milhão.

**Presenteísmo** é invisível no ponto e preditor de afastamento (OR = 4,85). A identidade WPAI `Perda total = A + (1 − A) × P` impede somar A e P: em Jain et al. a soma ingênua dá 24,9% contra 22,1% ajustado. O ε = 0,80 (Custo de Fricção) afasta a premissa 1:1 da HCA; φ_CFO (0/50/75/100%) desconta o _soft saving_. No teste A o BCR cai de 1,18x para 0,53x sem presenteísmo realizado.

**Hard savings** (absenteísmo pago e reposição) e **soft savings** não são intercambiáveis. HCA/FCA, QALY/DALY, ACE/ACU/ACB/ACM, desconto de 5% (0–10%) e limiar de R$ 40.000/QALY são definidos em §8 e não se confundem com retorno social. A legenda (a)–(d) segue o protocolo; a confiança segue seu §6. T-01 é visão do fundador em `00_Protocolo.md` §9, não dado desta fonte, e não entra nesta ficha.
## 7. O que o resumo executivo não conta
1. **Contagens não são pessoas.** O §1 diz "quase triplicaram" (197,7%), mas 559.983 são concessões, não CPFs, e 87,01% não informam CNAE. O §3/T3 reconcilia 546.254, 546.316 e 534.904. Somar séries sobrepostas inflaria o agregado.

2. **As travas da calculadora ficaram fora do resumo.** O termo `(1 − A_base/D)`, o ε = 0,80 e o φ_CFO impedem transformar 22,1% de perda em 24,9% e _soft saving_ em caixa. É o ponto central da atenção especial do brief.

3. **O "4:1 da OMS" é retorno social.** Chisholm et al. dão BCR de 2,3–3,0 (ganhos econômicos) e 3,3–5,7 (com valor intrínseco) em 15 anos; os R$ 468 bilhões da imprensa são 4% do PIB aplicado linearmente. O CONAR art. 27 §7º veda a distorção.

4. **ICs cruzam zero e RCTs genéricos são nulos.** SJWEH 1,92 (IC -0,34 a 4,17), Ebert €181 (IC -6.043 a 1.042), Thiart 2,05 (IC -0,88 a 5,29); BJ's/Illinois tiveram efeito nulo. "Defensável sob focalização" é condição, não veredito.

5. **Sensibilidade ao preço por vida.** 78% de ROI positivo a €99 cai para 14% de probabilidade negativa a €299; PHTI: +US$ 0,10 PMPM se cobrado de não-usuários, -US$ 0,68 com _stepped care_ e -US$ 0,30 no autoguiado. Nos testes A e B o ROI vai de +248,7% a -86,7%.

6. **Seis itens fora do Ano 1.** Salário após o 16º dia, sinistralidade, FAP, litígios, externalidades e intangíveis ficam de fora; sinistralidade e FAP maturam em 18–36 meses. Prometer efeito no Ano 1 agrava o risco de churn (§12).

7. **Turnover: 56% é crescimento, não taxa.** A taxa oficial é 33,64%; a Robert Half (2024) aponta oportunidades externas (71%), falta de crescimento (40%) e remuneração (24%). Saúde mental é cofator, o que limita f_SM.

8. **Divergência e assimetria.** SUS: 1,7% versus 1,2%. Maior custo unitário em Financeiro/Tecnologia, maior volume em Varejo/Saúde/Indústria; dados robustos em Saúde, Serviço Público e Financeiro, escassos em PMEs e Varejo. A âncora WLQ de 10,17% é regional (n = 291) e transversal.
## 8. Lacunas e "não encontrado"
O relatório usa "não encontrado" em §2 a §6, §9 e §13; nenhuma lacuna foi preenchida.

- **RCT ou avaliação econômica revisada por pares no Brasil** medindo ROI corporativo (§9; §13/T12); relatos comerciais de R$ 5 milhões em 4 anos e FAP de 6,7x–7x são não auditados.
- **Atestados ≤15 dias em base nacional, duração média oficial de 2025 por CID e custo do estoque do INSS em 2025** (§2, §3, §7): envio ao eSocial é opcional e o CID depende de autorização do trabalhador.
- **Presenteísmo multissetorial com WPAI/WLQ/HPQ e isolamento de ansiedade pura ou Burnout** (§4/T4); a faixa de 10%–20% recomendada é hipótese de modelagem, não dado observado.
- **Custo nacional de reposição por hierarquia e períodos de fricção setoriais** (§5, §8): as faixas vêm de Gallup/SHRM e CAP/WCEG.
- **Honorários, perícias, acordos e interdições por riscos psicossociais** em estatísticas públicas (§5); a CSJT 247/2019 fixa apenas teto de gratuidade.
- **Microdados da POF 2024–2025, custo direto por gravidade nos últimos cinco anos, penalidade salarial e cuidado informal a adultos** (§2); a referência de +81,5% é de 2012/2013.
- **Sinistralidade aberta por CID-F, multiplicador de comorbidade no Brasil e custo unitário de 2024–2025 de internação psiquiátrica** (§6): bases são proprietárias e os painéis da ANS são agregados.
- **Custo em reais de reputação de empregador no Brasil** (§5); benchmarks de +10% e 43%–50% são norte-americanos. **Erro médico** como rubrica com valor: não encontrado — há apenas "erros complexos" qualitativos em §11.
## 9. Números frágeis
1. **~R$ 3,5 bilhões (INSS 2025) — P17 §3/T3.** Contagem oficial, custo estimado pela média de 2024 (~R$ 2.140 × 3 meses), sem duração oficial por CID em 2025.

2. **R$ 1.253.145 e R$ 2.506/vida — P17 §10.** Cálculo próprio sobre r_abs/r_pres/r_turn importados e não validados localmente (§14, item 3); o resumo arredonda para "R$ 1,25 milhão".

3. **£4,70:£1 (Deloitte UK) — P17 §9/T7.** Média de 26 estudos, de -1,5:1 a 11,0:1, só resultados significantes; sem país, ano e viés, vira promoção vedada pelo CONAR.

4. **78% a €99 e 14% negativo a €299 — P17 §9/T7.** Seis meses, lista de espera, 76,3% feminino, Osterhaus, 96% winsorizado; probabilidade sensível ao preço.

5. **1,2% versus 1,7% do SUS — P17 §7; §2/T1.** Duas fontes e anos para o mesmo conceito; conflito registrado, nenhuma versão escolhida em silêncio.
## 10. Citações-âncora

1. "Todos os números abaixo correspondem a estudos internacionais e **não representam ROI empírico brasileiro**." (P17 §9, parágrafo de abertura da tabela; citação exata)

2. "**Não foram encontrados** estudos econômicos ou RCTs revisados por pares realizados no Brasil avaliando o ROI de programas corporativos de saúde mental ou de plataformas digitais de regulação emocional." (P17 §9, "Casos brasileiros"; citação exata)

3. "Sob as premissas basais declaradas, o **custo anual do não-tratamento** atinge **R$ 1.253.145/ano (R$ 2.506/vida/ano)** — composto por R$ 235.256 em absenteísmo pago pelo empregador (R$ 471/vida), R$ 575.488 em presenteísmo ajustado (R$ 1.151/vida) e R$ 442.401 em rotatividade atribuível (R$ 885/vida)." (P17 §10, parágrafo 1 de "Análise de Sensibilidade"; citação exata)

## 11. Índice de fontes usadas

Apenas as fontes que sustentam os números dos campos 4, 5, 7 e 9. Os IDs são os rótulos das fontes em P17 §15/T13; os links são os ali registrados.

| ID / fonte (P17 §15) | Link | Sustenta |
|---|---|---|
| MPS / CGEP / SINTESE — Informe jul/2025 | `https://www.gov.br/previdencia/pt-br/assuntos/previdencia-social/informes-de-previdencia-social/2025/informe-julho-2025.pdf` | N01; T1; T3 |
| g1 / MPS — 546 mil afastamentos em 2025 | `https://g1.globo.com/trabalho-e-carreira/noticia/2026/01/26/brasil-tem-mais-de-546-mil-afastamentos-por-saude-mental-em-2025-e-bate-recorde-pela-segunda-vez-em-10-anos.ghtml` | N02; fragilidade 1 |
| Cajuína / Dados Abertos INSS | `https://cajuina.org/principais/data-cajuina/brasil-534-mil-afastamentos-saude-mental-2025/` | divergência 534.904 (campo 7) |
| SmartLab MPT / OIT | `https://smartlab.mpt.mp.br/sst/localidade/0?dimensao=perfilSaudeMentalAfastamentos` | T5 (B91 por setor) |
| da Silva et al. (_Braz J Psychiatry_) | `https://www.scielo.br/j/rbp/a/6ngVdMFyCY5Qsmx8zjcZ8FL/?lang=en&ilang=pt_BR` | T1 (estoque R$ 7,4 bi) |
| Santos et al. (_JBES_) | `https://www.jbes.com.br/index.php/jbes/article/view/67` | T1 (servidores federais) |
| IBGE — CEMPRE 2024 | `https://biblioteca.ibge.gov.br/visualizacao/livros/liv102287.pdf` | N04, N05, N14, N15; T5 |
| IBGE — PNAD Contínua 3T2026 | `https://agenciagov.ebc.com.br/noticias/202611/pnad-desocupacao-cai-em-oito-estados-e-fica-estavel-em-18-no-terceiro-trimestre` | T1 (R$ 3.790; 37,5% informais) |
| Novo CAGED / MTE (Contee) | `https://contee.org.br/desemprego-drama-superado/` | N06 |
| FIEMG — Custos Econômicos dos Transtornos Mentais | `https://www.fiemg.com.br/wp-content/uploads/2026/01/janeiro-branco-saude-mental-trabalho-fiemg.pdf` | N15 |
| Evans-Lacko & Knapp (2016) | `https://pmc.ncbi.nlm.nih.gov/articles/PMC5101346/` | N03; T2 |
| Sousa et al. (_Rev Esc Enferm USP_, 2023) | `https://www.scielo.br/j/reeusp/a/7ZHTDfbjcf7TZTqxvwTs95G/?lang=pt` | T2; T5 (Saúde); campo 7, item 9 |
| Jain et al. (PMC9367058, 2022) | `https://pmc.ncbi.nlm.nih.gov/articles/PMC9367058/` | T2; identidade WPAI (campo 6) |
| Flash / FGV EAESP — _Engaja S/A_ (2025) | `https://portal.fgv.br/noticias/engajamento-no-trabalho-cai-ao-menor-nivel-da-serie-historica-e-gera-perda-anual-de-r-77` | T1; T2; campo 7, item 7 |
| Ziebold et al. / CISM-FAPESP (_Value in Health_, 2026) | `https://ods.fapesp.br/apoio-a-filhos-com-transtornos-mentais-tem-custo-equivalente-a-50-da-renda-mensal-da-familia/13229` | T1 (cuidado informal) |
| Serasa / Opinion Box (2024) | `https://www.serasa.com.br/imprensa/gastos-com-saude-mental/` | T1; campo 8 |
| CFP / Fenapsi / DIEESE (jul/2026) | `https://contaja.com.br/blog/quanto-ganha-um-psicologo/` | T1 (R$ 340,74/sessão) |
| Ciência & Saúde Coletiva — RENAME/psicotrópicos (2026) | `https://www.scielosp.org/article/ssm/content/raw/?resource_ssm_path=/media/assets/csc/v31n1/en_1413-8123-csc-31-01-e14222025.pdf` | T1 (77% fora do SUS) |
| Ciência & Saúde Coletiva — financiamento SUS (2026) | `https://www.scielosp.org/article/csc/2026.v31n3/e00582024/` | fragilidade 5 (1,7%) |
| IESS — Estudo Especial D-TISS (2024) | `https://www.iess.org.br/sites/default/files/2024-01/Estudo%20Especial%20Sa%C3%BAde%20Mental.pdf` | N09; T1 |
| IESS / CEDEPLAR-UFMG (2026) | `https://www.iess.org.br/sites/default/files/2026-10/TD_IESS_FINAL_.pdf` | 66% com coparticipação (campo 8) |
| Mercer Marsh / Aon / WTW / ANS | `https://noticiasrh.com.br/materia/plano-saude-segundo-maior-custo` | N08 |
| Evernorth / Milliman | `https://www.evernorth.com/sites/default/files/2023-02/Evernorth%20Behavioral%20Health%20Analysis%20-%20Jan%202023.pdf` | N10; T3 |
| TST / CSJT — Relatório Geral 2025 | `https://www.csjt.jus.br/web/csjt/-/abril-verde-saude-fisica-e-saude-mental-sao-indissociaveis-no-ambiente-de-trabalho` | T1 (ações trabalhistas, prazos) |
| MDN Advogados (jul/2026) | `https://mdn.adv.br/valor-da-indenizacao-por-sindrome-de-burnout/` | N07 |
| MTE — NR-28 e STF — ADPF 1.316 | `https://www.gov.br/trabalho-e-emprego/pt-br/acesso-a-informacao/participacao-social/conselhos-e-orgaos-colegiados/comissao-tripartite-partitaria-permanente/arquivos/normas-regulamentadoras/nr-28-atualizada-2022-1.pdf` | T1 (multas); campo 7, item 6 |
| Ministério da Saúde / CONITEC / REBRATS | `https://rebrats.saude.gov.br/images/Documentos/2025/Diretriz_de_Avaliacao_Economica_3a_ed_2025.pdf` | campo 6 (R$ 40.000/QALY; desconto 5%) |
| OMS / Banco Mundial / OIT — Chisholm et al. | `https://www.emro.who.int/images/stories/mnh/documents/out_of_the_shadows_en.pdf` | campo 7, item 3 (BCR social) |
| Deloitte UK (2024) e Deloitte Canadá (2019) | `https://healthyworkcompany.com/wp-content/uploads/2024/08/deloitte-uk-mental-health-report-2024-final-new.pdf` | N12; T3 |
| Meta-análise OHI (_SJWEH_, 2025) | `https://www.sjweh.fi/Occupational-health-interventions-impact-on-absenteeism-and-economic-returns-A-systematic,236335,0,2.html` | N11; T3 |
| RCT iSMI (_JMIR_, 2024) e Ebert et al. (2018) | `https://www.jmir.org/2024/1/e48481` | N13; T3 |
| Peterson Health Technology Institute (2025) | `https://www.phti.org/wp-content/uploads/2025/09/PHTI-Virtual-Solutions-Depression-Anxiety-Assessment-Report-V1.2.pdf` | T3; campo 7, item 5 |
| Song & Baicker, Jones et al., van Dongen, Fleming | `https://pubmed.ncbi.nlm.nih.gov/31564754/` | T3 (RCTs nulos) |
| Boushey & Glynn (CAP/WCEG) e Nicholson et al. (2006) | `https://pubmed.ncbi.nlm.nih.gov/16200550/` | T1 (reposição); campo 6 (multiplicador) |
| CONAR — Código de Autorregulamentação Publicitária | `https://www.migalhas.com.br/arquivo_artigo/art20130201-20.pdf` | campo 7, item 3 (art. 27, §7º) |

## 12. Bloco para o livro-razão

| ID | Métrica | Valor canônico | Faixa | Recorte | Base/ano | Tipo | Confiança | Ficha e locator | Arquivo dono | Status | Última revisão |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P17-N01 | Concessões Cap. V em 2025 | 559.983 | 188.138 (2021); 12,80% do RGPS | RGPS, >15 dias | 2025 | a | alta | P17 §1, achado 1; §3/T3 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N02 | Concessões temporárias / custo INSS 2025 | 546.254 / ~R$ 3,5 bi | 534.904 preliminar; 546.316 reconciliada; +15,66% vs. 2024 | B31+B91, RGPS | 2025 | a/c | alta/média | P17 §3/T3; §1, achado 1 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N03 | Presenteísmo ÷ absenteísmo (depressão, Brasil) | 4,25× | 3,4× (UK); US$ 63,32 bi vs. US$ 14,89 bi | WHO-HPQ, dados 2013 PPP | 2013 | b | média | P17 §4/T4; §1, achado 1 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N04 | Custo anual do não-tratamento (empresa modelo) | R$ 2.506/vida/ano | R$ 1.253.145/ano; 235.256 / 575.488 / 442.401 | 500 vidas, CEMPRE 2024, LR | 2026 | c | média | P17 §10, sensibilidade, parágrafo 1 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N05 | Custo de dia útil perdido | R$ 313,67 (LR) / R$ 249,46 (SN) | R$ 168,80–672,46 (LR) | 227 dias; R$ 3.932,45/mês | 2024/2026 | c | média | P17 §3, "Custo por Dia Perdido"; §10/T8 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N06 | Taxa de rotatividade formal | 33,64% | varejo 15%–38% | Novo CAGED, 12 meses | 2025 | a | alta | P17 §5, "Rotatividade"; §10/T8 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N07 | Dano moral por Burnout | R$ 25.000 (mediana) | R$ 37.485 média; até R$ 330.489,26 | 360 condenações, MDN | 2026 | b | média | P17 §5, "Custos Jurídicos"; §2/T1 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N08 | Plano de saúde: peso na folha e sinistralidade | 15,8% / R$ 709,50/mês / 81,7% | 89,0% (2022) a 81,7% (2025) | Mercer Marsh n=1.007; ANS | 2025 | a/b | alta/média | P17 §6, parágrafo 1 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N09 | Consultas psicológicas em 2022 | 34,9 milhões | +60,8% vs. 2019; R$ 269 mi (+49,4%) | Saúde suplementar, D-TISS | 2022 | a | alta | P17 §6/T5 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N10 | Multiplicador de comorbidade comportamental | 2,8×–6,2× | Canadá +71,7% | Milliman 2020, EUA | 2020 | b | média | P17 §6, "Relação entre saúde mental e custo total" | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N11 | ROI ocupacional (meta-análise) | 1,92 | IC 95% -0,34 a 4,17; absenteísmo -0,18 dia | SJWEH, 23 estudos, OCDE | 2025 | b | média | P17 §9/T7; §8, item 3 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N12 | ROI programas abrangentes (Deloitte UK) | £4,70:£1 | -1,5:1 a 11,0:1 | 26 estudos, Reino Unido | 2024 | b | média/baixa | P17 §9/T7; §1, achado 4 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N13 | ROI digital autoguiado (RCT alemão) | 78% a €99 | 14% negativo a €299; €20k/QALY (sociedade) | JMIR 2024, N=396, 6 meses | 2024 | b | média | P17 §9/T7; §1, achado 4 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N14 | Teto de break-even por vida/ano | R$ 117,77 (base) | R$ 26,64 a R$ 348,71; R$ 230,69–272,69 (Tec/Fin) | 500 vidas, CEMPRE 2024, LR | 2026 | c | média | P17 §10/T9; §1, achado 5 | a definir no Brief 05 | reservado | 26/11/2026 |
| P17-N15 | Impacto macroeconômico FIEMG | -2,8% do PIB (R$ 179,15 bi) | -4,7% (-R$ 282 bi); 800.719 empregos (615–978 mil) | EGC 67 setores, dados 2019 | 2026 | b | média | P17 §7, "Impacto agregado"; §2/T1 | a definir no Brief 05 | reservado | 26/11/2026 |

Nota: sem legenda nativa; todas em (a)–(d). `P17-N02` é (a)+(c); `P17-N04`, `P17-N05` e `P17-N14` são cálculos (c); `P17-N10`, `P17-N12` e `P17-N13` são externos ao Brasil. Divergências: 546.254/546.316/534.904 e 1,2%/1,7%. Carga proposta, todas `reservado` até o Brief 05.

## 13. Autoavaliação
- **Extensão:** 1.925 palavras de texto corrido (campos 2, 3, 4, 5, 6 a 13), excluídas as tabelas; faixa de 1.500 a 2.200. Relatório de origem: 16.587 palavras e 452 linhas (`wc -w -l`).
- **Números:** 15 no campo 4 (P17-N01 a P17-N15), com afirmação, valor, unidade, recorte, tipo, confiança, locator e caveat; intervalos preservados.
- **Tabelas:** 5 no campo 5 (T1 a T5), com procedência e colunas omitidas declaradas; nenhuma linha suprimida.
- **Campos 7 e 9:** 8 itens que o resumo não conta; 5 números frágeis com motivo e locator.
- **Segunda leitura:** 10 números sorteados conferidos (559.983; 546.254; R$ 313,67; 33,64%; R$ 25.000; R$ 709,50; 34,9 milhões/R$ 269 milhões; 2,8×–6,2×; 1,92/IC; 78%/R$ 26,64) mais 5 de checagem ampliada: 0 erros; ficha não refeita.
- **Conformidade:** sem recomendação, nova pesquisa, cruzamento, número inventado ou arquivo do vault alterado; T-01 não atribuída ao relatório.
