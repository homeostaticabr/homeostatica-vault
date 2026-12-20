# Ficha de Extração — Pesquisa 11

## Campo 1 — Cabeçalho

- **Pesquisa:** 11
- **Título:** Modelos de Parceria e Distribuição Indireta para Plataformas de Regulação Emocional no Brasil
- **Arquivo canônico:** `Pesquisas Temporárias/Pesquisa 11 — Parcerias e distribuição indireta.md`
- **Extensão:** 15.228 palavras no arquivo (11.746 fora de tabelas; 3.480 em tabelas), 486 linhas
- **Data da ficha:** 26/11/2026
- **Data limite da evidência no relatório:** 26/11/2026 (declarada em P11 §16)
- **Brief de destino:** Brief 03 — Canais, Comunidades e Parcerias

## Campo 2 — Metadados

**Escopo.** Oito arquétipos de parceria — agregadores, hubs de multibenefícios, operadoras, corretoras, associações, plataformas de terapia/EAP, HR techs, marketplaces/SVA e setor público (P11 §2) — com modelo de monetização, quem fatura, quem controla o cliente, requisitos, due diligence, integração, cláusulas e benchmarks. Fora do escopo: concorrência B2C (P8), compra do RH (P6), CAC de mídia paga (P9), afiliados (P10), mérito jurídico, tabela de preços, ROI, evidência clínica e TAM (P11 §16.5).

**Geografia e período.** Brasil; referências de EUA/Europa explicitamente como "referência de mecanismo sujeita a validação local" (P11 §9; §16.2); México na base da TotalPass (§3.1). Evidências até 26/11/2026; casos de 2021 a 2026; custos e simulações calibrados para 2026.

**Método e limitações.** Documental, sem coleta primária: páginas oficiais, documentação de APIs, manuais de fornecedores, editais no PNCP, reguladores (ANS, ANVISA, CFP, CADE, ANPD, SUSEP), imprensa, relatos públicos, estudos revisados por pares e estimativas de terceiros. A Seção 10 usa modelo paramétrico normalizado por ticket anual direto de referência _P_ (R$ 240 e R$ 360). Cinco lacunas declaradas em P11 §16: "não público", "não encontrado", volumes e tempos não auditados, viés de seleção e natureza paramétrica.

**Link:** https://share.gemini.google/CXDomZFCGYn7

## Campo 3 — Decisões que informa

1. **Papel do B2B2C no crescimento.** O relatório fornece a base para decidir se o indireto é complementar ou substituto da venda direta: 39 milhões de vidas coletivas contra 8,3 milhões individuais (P11 §14), e a caracterização do B2B2C como "motor complementar com lógica econômica inversa", não canal gratuito de substituição (§14).
2. **Economia das parcerias.** Permite decidir entre caixa anual antecipado e faturamento mensal por uso: 96,5% de _P_ retidos no direto contra 10,4% em agregadores, 12,0% em operadoras e 38,5% em multibenefícios (P11 §10/T1), com custos fixos de Ano 1 de R$ 5.780 a R$ 346.160 (§6/T1).
3. **Critérios de aceitação.** Parâmetros observáveis (P11 §14): comissões de 10%–20% só sobre faturas liquidadas, _clawback_ em 30–90 dias, proteção de conta de 60–90 dias úteis, mínimo que assegure payback em menos de 6–9 meses e _white label_ restrito a Web/PWA com SSO gerenciado.
4. **Sequência de entrada.** Volumes de equilíbrio de 435–688 usuários em corretoras, 5.000–9.584 em agregadores e 8.663–14.991 em operadoras (P11 §10/T1), insumo para ordenar arquétipos no estágio inicial (§14).
5. **Concentração e mudança unilateral.** Limiar de 25%–30% da receita por intermediário, _revenue share_ de 50% da Claro Store condicionado a mídia interna e TCCs do CADE restritos a academias físicas, sem evidência de extensão a apps (P11 §11; §8).

## Campo 4 — Números indispensáveis

Legenda do próprio relatório, preservada (P11 §6 do protocolo): **(a)** dado oficial verificado; **(b)** estimativa de terceiros; **(c)** cálculo próprio; **(d)** hipótese. Confiança conforme P11 §6 do protocolo e coluna de confiança das tabelas do relatório.

| # | Afirmação | Valor | Unidade | Recorte | Tipo | Confiança | Locator | Caveat |
|---|---|---|---|---|---|---|---|---|
| N01 | Beneficiários de planos médico-hospitalares; 42% nas dez maiores operadoras | 53,16 | milhões de beneficiários | Brasil, saúde suplementar, jul/2026 (ANS) | (a) | alta | P11 §3.2 | Não é base endereçável de autosserviço; 42% é concentração, não cobertura |
| N02 | Vidas em contratos coletivos empresariais vs. planos individuais | 39 / 8,3 | milhões de vidas | Brasil, ANS set/2026 | (a) | alta | P11 §14, "Papel Estrutural do B2B2C" | O resumo exprime o mesmo corte como "73% dos 53,16 mi" (P11 §1); 39 mi é arredondamento |
| N03 | Wellhub: assinantes globais; >50 mil clientes corporativos; >110 mil academias; 18 países | >5 | milhões de assinantes | Global, ago/2026, informado pela companhia via _Exame Insight_ | (b) | média | P11 §3.1 | Autodeclarado, sem auditoria; "~45 mil estabelecimentos no Brasil" vem de _Seu Dinheiro_/jul/2026 |
| N04 | TotalPass: clientes em Brasil e México; 39 mil unidades no Brasil (+34% A/A), 11 mil no México | 2,5 | milhões de clientes | Brasil+México, set/2026, XP Investimentos | (b) | média | P11 §3.1; §12 | Relatório de analista sobre dado da empresa; página oficial cita ">40 mil unidades em >2.000 cidades" |
| N05 | _Revenue share_ inicial da Claro Store SVA | 50 / 50 | % da receita | Claro Store, mar/2026 | (b) | alta | P11 §4/T1, linha "Marketplaces"; §16, item 1 | Caso público divulgado por _Mobile Time_; condicionado a reinvestimento em mídia interna; não é tabela tarifária oficial |
| N06 | LGV Saúde: comissão recorrente sobre vidas ativas; proteção de conta; mínimo por cliente | 10–15%; 90; 30 | %; dias úteis; vidas | Programa de corretores LGV Saúde, 2026 | (a) | alta | P11 §4/T1, linha "Corretoras"; §3.3 | Caso público específico, não padrão de mercado; _clawback_ segue SUSEP Art. 21 |
| N07 | Custo total estimado DD + compliance no Ano 1: operadoras e associações | 140.240–346.160 / 5.780–17.020 | R$ | Brasil 2026, modelo paramétrico | (c) | média | P11 §6/T1, linhas "Operadoras" e "Associações" | Estimativa analítica com cotações públicas e ~R$ 180/h internos; ativos reaproveitáveis; resumo arredonda para R$ 140 mil–346 mil |
| N08 | Esforço de build: cupom / API Wellhub / white label nativo | 16–40 / 160–320 / 480–960 (R$ 2.500–6.200 / 24.900–49.800 / 74.700–149.500) | horas (R$) | Brasil 2026, taxa técnica R$ 156/h | (c) | média | P11 §7/T1 | Cálculo paramétrico; white label nativo exige conta Apple do parceiro (Guideline 4.2.6) e ~R$ 112.100/ano de manutenção |
| N09 | SSO: desenvolvimento in-house vs. gateway gerenciado | 12–16 vs. 2–4 | semanas | Benchmarks internacionais de engenharia SaaS, 2026 | (b) | média | P11 §7, parágrafo "Single Sign-On" | Fonte internacional (Scalekit/Casdoor), não validada no Brasil; in-house exige 2–4 h/semana permanentes |
| N10 | Baumel et al. (JMIR 2019), 93 apps: abertura mediana, D15 e D30 | 4,0 / 3,9 / 3,3 | % de usuários | 93 apps Android, ≥10 mil instalações, fora de ensaios clínicos | (b) | alta | P11 §9, "Engajamento recorrente" | 2019; apps de respiração ficaram em 0,0% no D30; não é categoria específica de regulação emocional |
| N11 | Utilização anual em EAPs e gradientes RAND | 3–5,5%; <1%; 20 / 40 / 73 | % da base elegível | EUA, literatura independente EAP/RAND/JAMA | (b) | média | P11 §9, "Ativação e utilização" | Referência internacional de mecanismo; JAMA BJ's: 35,2% em 18 meses; não há estudo brasileiro equivalente (P11 §16, item 2) |
| N12 | RevenueCat 2025: conversão _trial-to-paid_ e retenção anual vs. mensal | 39,9%; 36,0–53,7%; 17,0% (6,7–12,2%) | % | Categoria _Health & Fitness_, internacional, 2025 | (b) | média | P11 §9, "Churn e renovação" | Quartil superior anual 60–75%; o resumo afirma "6,7% a 22,5% nos mensais", valor ausente no corpo (ver campo 9) |
| N13 | Receita líquida no Ano 1 como % de _P_: direto / corretoras / operadoras / agregadores | 96,5 / 60,2 / 12,0 / 10,4 | % de _P_ | Simulação paramétrica, _P_ = R$ 240 | (d) | baixa | P11 §10/T1 | Hipótese analítica, não preço comercial; tributação ilustrativa de 12% (Simples Nacional) |
| N14 | Breakeven de usuários no Ano 1 (_P_ = R$ 240 / R$ 360): corretoras / agregadores / operadoras | 688/435; 9.584/5.000; 14.991/8.663 | usuários ativos | Simulação paramétrica | (d) | baixa | P11 §10/T1 | Resumo arredonda para "9.500 a 15.000 usuários" (P11 §1); não é meta comercial |
| N15 | Payback do contrato em escala (_P_ = R$ 240): agregadores 8.000 u. / 1.500 u.; canal direto | 15,9 / 78,2 / 1,0 | meses | Simulação paramétrica | (d) | baixa | P11 §10/T1, linha "Agregadores"; P11 §10, "Payback por Usuário versus Payback por Contrato" | 78,2 meses consta só no parágrafo; margem unitária R$ 12,00 abaixo do custo fixo R$ 14,38 por usuário |

## Campo 5 — Tabelas que importam

Cinco tabelas do corpo, valores inalterados; toda omissão está indicada.

**Tabela 1 — Mapa de arquétipos (P11 §2/T1).** Oito linhas; omitida "Quem Atende (Base)", descritiva e sem efeito na leitura econômica.

| Tipo | Exemplos | Quem Paga | Quem Controla o Cliente Final | Papel na Cadeia |
|---|---|---|---|---|
| 1. Agregadores e hubs | Wellhub, TotalPass; Flash, Caju, Swile, Pluxee, Alelo | Híbrido: empresa paga anuidade/PEPM e colaborador copaga; ou empresa paga 100% pós-pago (Flash/Caju) | Parceiro (contrato B2B, faturamento, elegibilidade, vitrine) | Agregador/empacotador ou revendedor com faturamento único |
| 2. Operadoras | Hapvida/GNDI, Unimed, Bradesco, Amil, SulAmérica, Porto, Alice, Sami; Odontoprev | Operadora (prêmio/Promoprev) ou beneficiário com desconto | Operadora (carteira regulada ANS) | Pagador institucional ou clube de descontos |
| 3. Corretoras | Marsh, Aon, WTW, Lockton, Alper, MDS, Pipo, Axenya, EQ | Empresa cliente paga direto; Homeostatica paga comissão | Compartilhado | Prescritor, _referral_ e _co-sell_ B2B |
| 4. Associações | OAB/CAASP, APM, ANAFITRA, ASSETJ, Força Invicta, SINAINFO | Associado com desconto; excepcionalmente entidade | Homeostatica (cadastro e cobrança diretos) | Endossante institucional e vitrine de convênios |
| 5. Terapia / EAP | Conexa, Vittude, Telavita, OrienteMe, Starbem, Optum, Clude | Parceiro (licença atacadista/API) | Parceiro | Integrador clínico/EAP (_stepped care_) |
| 6. HR techs | Gupy, Convenia, Sólides, Feedz, Factorial, TWO RH | Empresa cliente (add-on ou contrato direto) | Compartilhado | Marketplace de add-ons, integrador NR-1 ou _referral_ |
| 7. Marketplaces / SVA | Allya, Clube Certo, Livelo, Esfera, Meli+, Claro, Vivo, TIM | Consumidor ou operadora | Variável: Homeostatica (clubes) vs. parceiro (SVA) | Canal por volume, tráfego ou faturação na conta |
| 8. Setor público | PF, ANAC, IFSULDEMINAS, prefeituras, estatais | Órgão público (empenho orçamentário) | Órgão contratante | Comprador regulado (Lei 14.133 / LC 182 / Lei 13.303) |

**Tabela 2 — Custo de DD e compliance, Ano 1 (P11 §6/T1).** Integral: oito linhas, cinco colunas; sustenta a economia das parcerias.

| Tipo de canal | Compliance externo estimado (Ano 1) | Esforço interno DD (h / custo) | Custo total DD + compliance | Prazo até aprovação |
|---|---|---|---|---|
| Operadoras de Saúde / Odonto | R$ 110.000–290.000 | ~240 h (R$ 43.200) | R$ 140.240–346.160 | 6 a 18 meses |
| Terapia / EAP (White Label) | R$ 75.000–195.000 | ~160 h (R$ 28.800) | R$ 95.160–232.440 | 3 a 9 meses |
| Setor Público (Pregão / CPSI) | R$ 25.000–110.000 | ~200 h (R$ 36.000) | R$ 50.200–156.800 | 4 a 12 meses |
| HR Techs / Clima | R$ 26.000–90.000 | ~80 h (R$ 14.400) | R$ 36.080–108.720 | 1,5 a 4 meses |
| Agregadores (Wellhub / TotalPass) | R$ 26.000–85.000 | ~80 h (R$ 14.400) | R$ 36.080–103.720 | 2 a 6 meses |
| Marketplaces / Fidelidade / Telco SVA | R$ 20.000–75.000 | ~70 h (R$ 12.600) | R$ 28.820–91.380 | 1 a 4 meses |
| Corretoras / Consultorias | R$ 14.000–51.000 | ~60 h (R$ 10.800) | R$ 21.560–65.040 | 1 a 4 meses |
| Associações / Sindicatos | R$ 2.000–10.000 | ~30 h (R$ 5.400) | R$ 5.780–17.020 | 0,5 a 3 meses |

**Tabela 3 — Integração técnica (P11 §7/T1).** Sete linhas; omitidas "Requisitos de Dados" e "Dependência de Roadmap", qualitativas e cobertas nos campos 6 e 7.

| Modelo de integração | Build (h) | Custo de build (R$ 2026) | Go-live | Manutenção anual |
|---|---|---|---|---|
| Cupom / Link rastreável / Voucher | 16–40 | 2.500–6.200 | 1–2 semanas | ~R$ 7.500/ano |
| Deep Link + Elegibilidade (CSV/e-mail) | 40–80 | 6.200–12.500 | 2–4 semanas | ~R$ 14.900/ano |
| SSO SAML/OIDC (gateway gerenciado) | 40–100 | 6.200–15.600 (+ licença) | 2–4 semanas | ~R$ 14.900/ano (+ conexões) |
| API REST + Webhooks + Eventos (Wellhub) | 160–320 | 24.900–49.800 | 6–12 semanas | ~R$ 37.400/ano |
| White Label Web/PWA multi-tenant | 240–480 | 37.400–74.700 | 8–16 semanas | ~R$ 56.100/ano |
| SSO SAML/OIDC + SCIM (in-house) | 480–960 | 74.700–149.500 | 12–16 semanas | ~R$ 29.900/ano |
| White Label App Nativo (iOS+Android) | 480–960 | 74.700–149.500 | 16–26 semanas | ~R$ 112.100/ano |

**Tabela 4 — Economia unitária, CAC e payback (P11 §10/T1).** Dez linhas; omitidas "Custo Fixo Alocado" e "CAC baixa escala", retomadas no campo 7.

| Canal (cenário hipotético) | Rec. líq. Ano 1 (% de P) | Rec. líq. unit. (240 / 360) | CAC efetivo escala (P=240) | Breakeven Ano 1 (240 / 360) | Payback escala (240 / 360) |
|---|---|---|---|---|---|
| Direto anual (sem mídia paga) | 96,5% | R$ 231,60 / 347,40 | R$ 8,40 (gateway) | — | 1,0 m / 1,0 m |
| Associações / Clubes (25% desconto) | 72,4% | R$ 173,70 / 260,55 | R$ 41,30 (1.000 u.) | 249 / 162 | 4,0 m / 2,9 m |
| Setor Público (30% deságio) | 70,0% | R$ 168,00 / 252,00 | R$ 29,00 (5.000 u.) | 1.100 / 705 | 4,6 m / 3,7 m |
| Corretoras (12,5% rec.) | 60,2% | R$ 144,38 / 216,56 | R$ 45,62 (3.000 u.) | 688 / 435 | 4,3 m / 3,2 m |
| HR Techs / Clima (25%) | 48,1% | R$ 115,50 / 173,25 | R$ 71,83 (3.000 u.) | 1.155 / 728 | 6,1 m / 4,4 m |
| Multibenefícios Revenda (Flash/Caju) | 38,5% | R$ 92,40 / 138,60 | R$ 58,60 (5.000 u.) | 1.412 / 880 | 4,9 m / 3,6 m |
| Terapia / EAP (White Label/API) | 25,0% | R$ 60,00 / 90,00 | R$ 19,00 (10.000 u.) | 4.440 / 2.746 | 6,8 m / 4,8 m |
| Telco SVA / Claro Store (50/50) | 22,9% | R$ 55,00 / 82,50 | R$ 70,83 (6.000 u.) | 2.610 / 1.568 | 7,2 m / 5,1 m |
| Operadoras (PMPM / Promoprev) | 12,0% | R$ 28,80 / 43,20 | R$ 5,20 (50k eleg.) | 14.991 / 8.663 | 5,6 m / 4,1 m |
| Agregadores (bundle) | 10,4% | R$ 25,00 / 37,50 | R$ 14,38 (8.000 u.) | 9.584 / 5.000 | 15,9 m / 9,0 m |

**Tabela 5 — Poder de barganha (P11 §11/T1).** Nove linhas; omitidas "Controle da Comunicação" e "Controle dos Dados", detalhadas em P11 §8 e no campo 6.

| Tipo de parceiro | Controle do cliente | Controle do preço | Risco de canibalização | Verticalização / mudança unilateral |
|---|---|---|---|---|
| Agregadores | Parceiro | Parceiro | Muito Alto (R$ 0/mês) | Muito Alto (Wellz); Crítico (Silver/Vittude) |
| Multibenefícios | Parceiro | Negociado | Médio | Médio-Alto; Alto (centraliza distrato) |
| Operadoras | Operadora | Operadora | Médio | Alto (programas próprios); Crítico (Sami/Zenklub) |
| Corretoras | Compartilhado | Homeostatica | Baixo | Baixo; Baixo-Médio |
| Associações | Homeostatica | Homeostatica | Médio | Muito Baixo; Baixo |
| Terapia / EAP | Parceiro | Parceiro | Baixo-Médio | Muito Alto (IA própria); Crítico |
| HR Techs | Compartilhado | Homeostatica / Negociado | Baixo | Médio; Médio |
| Marketplaces / SVA | Parceiro / Homeostatica | Parceiro (ver nota) | Alto | Médio; Alto (Claro reduz rev-share) |
| Setor Público | Órgão Público | Edital / Leilão | Muito Baixo | Baixo; Alto na renovação |

Nota: na linha "Marketplaces / SVA", o original diz "Parceiro (Claro Store: Homeostatica define preço)"; usar sempre P11 §11/T1.

## Campo 6 — Definições e critérios

**Indicação vs. revenda.** Na indicação a Homeostatica retém contrato e cobrança; na revenda/bundle/white label o parceiro captura fatura, preço e acesso (P11 §2). Daí anuidade antecipada contra fluxo pós-pago, com janelas de 35–60+ dias (§4).

**Parâmetros.** _P_ é o ticket anual direto de referência (R$ 240 e R$ 360), "hipóteses analíticas, não preços comerciais" (P11 §10). α = multiplicador atacadista; τ = percentual retido; M = meses pagos no Ano 1 (12 no anual, 5–11 nos mensais); F = custos fixos; t_imp = 12%; S_var = suporte por usuário.

**Três retornos e escala.** "Breakeven" cobre custos fixos; "payback por usuário" é imediato no anual; "payback do contrato" amortiza o custo fixo pela margem da base em escala mais 30–60 dias (P11 §10). O CAC efetivo usa volumes distintos por canal (1.000 u. em associações, 500 em corretoras, 10 mil em operadoras); compará-los sem a referência invalida a leitura (§10/T1).

**"Não público" / "não encontrado".** O primeiro é dado não divulgado (repasses de Wellhub apps, TotalPass, Flash, Caju, operadoras, EAP), não é comissão zero; o segundo é ausência de volumes mínimos, tempos auditados e estudos brasileiros por canal (P11 §5/T1; §6; §9; §16).

**PQF / SaMD.** No Manual da Unimed Noroeste/RS, o PQF pondera qualidade 30%, técnico-legal 25%, pontualidade 20%, segurança 15% e ocorrências 10%; nota ≤69% dispara auditoria; SLAs de 99,5% a 99,9% e _Super-Caps_ de 2x–3x o valor anual (P11 §8). A RDC 657/2022 exclui software de bem-estar, mas prevalecem finalidade e função efetivas, não o rótulo; reivindicação diagnóstica pode enquadrar como SaMD (§5). A Res. CFP 09/2024 impede participação isolada em editais de telepsicologia (§5). Inclusão automática amplia cobertura em 13–40 p.p., mas cria coortes passivas; 67% preferem escolher (Mercer 2025, §9).

## Campo 7 — O que o resumo executivo não conta

1. **Alegações vs. benchmarks.** O resumo traz só os números baixos (3%–5,5% em EAPs, 3,3% no D30, 36%–53,7% anuais). O corpo registra Wellhub 11% no Wellz, Caju 90% ativos o ano, Meditopia 42% de engajamento e 87% de ativação isolada, Sami 85% de MAU contra ~7% em operadoras — "material comercial — não tratar como evidência independente" (P11 §9). Importa: a negociação citará os números altos, sem auditoria.

2. **Adesão é cláusula.** O resumo mostra só a utilização passiva; o corpo dá o gradiente RAND (20% sem incentivos, 40% com incentivos, 73% sob penalidades) e o ensaio BJ's/_JAMA_ (35,2% em 18 meses) (P11 §9). Importa: promoção e incentivo são negociáveis, não cena fixa.

3. **Atraso de caixa.** Eventos até dia 5 e NF até dia 10 deslocam o depósito Wellhub para o dia 25 do mês seguinte; a _Events API_ limita a 10 req/s e 1.000 eventos por array, e um evento malformado invalida o lote (P11 §4/T1; §7). Na Flash, o boleto é emitido até o 3º dia útil e pago 34 dias depois, com repasse em 45–60 dias (§4/T1). Importa: volatilidade nasce de regras operacionais, não só do percentual.

4. **White label nativo.** O resumo cita a Diretriz 4.2.6; o corpo explica conta Apple própria com D-U-N-S e US$ 99/ano e revisões separadas, enquanto Web/PWA reduz cerca de metade do build e da manutenção (P11 §7). Importa para build versus buy.

5. **Concentração e custo humano.** O corpo fixa 25%–30% da receita por intermediário, aumentos de 33% ao assinante do Wellhub com repasse estagnado e os 50% da Claro Store condicionados a mídia (P11 §11); a Gupy informa IGP-M (§8). Calcula R$ 11.150/mês de salário P50 ao executivo de canais, ou R$ 18.732/mês e ~R$ 225 mil/ano (§10). Importa para guardrails e tempo dos fundadores.

6. **Exposição e nicho.** O resumo omite o maior custo médio de violação de dados do setor de saúde em 2025 — R$ 11,43 milhões por incidente contra R$ 7,19 milhões na média (IBM 2025) — e os R$ 98 milhões em sanções da ANPD (P11 §11). Omite que, no piloto de 2020 do _Gympass Wellness_, trocar receita mensal por pagamento por dia de uso resultou em adesão de 4 entre 8 apps (P11 §4/T1; §12). O corpo é mais forte: não há estudo brasileiro comparando canais e as janelas de homologação são hipóteses (P11 §9; §6; §16.2–3).

## Campo 8 — Lacunas e "não encontrado"

1. **Repasses "não público".** Wellhub apps, TotalPass, Flash, Caju, operadoras, EAP white label, Livelo, Esfera, Meli+ e HR techs não publicam tabelas. Abertos no Brasil: Claro 50%/50%, LGV 10%–15%, corretagem 3%–10% vitalício e 40%–300% de agenciamento, e contratos no PNCP (P11 §16.1).
2. **Benchmarks brasileiros por canal ("não encontrado").** Nenhum estudo auditado compara ativação, retenção ou churn entre agregadores, operadoras ou clubes e o B2C direto; as referências são EUA/Europa (P11 §9; §16.2).
3. **Volumes e tempos ("não encontrado").** Nenhuma plataforma publica mínimo de usuários ou faturamento, nem tempo médio auditado por etapa; o §5/T1 registra "volume mínimo não encontrado" em quatro arquétipos (P11 §16.3).
4. **DD sem medição primária.** As oito janelas (1–4, 2–4, 3–8, 2–8, 3–10, 1–3, 4–16 e 1–3 semanas) são estimativas calibradas por Vibee Unimed, CPSI, pentest (3–4 semanas) e ISO 27001 (6–9 meses) (P11 §6).
5. **Viés e escopo.** Dados de fornecedores são promocionais; Reclame Aqui e fóruns concentram academias físicas, não amostra probabilística de apps (P11 §16.4). Fora do escopo: P8, P6, P9, P10, mérito legal, preços, ROI, evidência clínica e TAM (§16.5).
6. **CADE e divergência resumo × corpo.** Sem evidência de que os TCCs do Wellhub (set/2022, 20% das academias; mar/2025, ~3,5 mil liberadas; dez/2025, novo TCC) alcancem apps digitais (P11 §8). O "22,5%" do resumo (§1) não aparece no corpo (§9), que dá 17,0% e 6,7%–12,2% (campo 9).

## Campo 9 — Números frágeis

1. **22,5% de retenção mensal (P11 §1).** Só no resumo; o corpo (§9) dá 17,0% de média e 6,7%–12,2% no preço alto. Divergência interna: usar o valor do corpo, não criar faixa 6,7%–22,5%.
2. **9.500–15.000 usuários de breakeven (P11 §1).** Arredondamento de 9.584 (agregadores) e 14.991 (operadoras) sob _P_ = R$ 240 (P11 §10/T1); usar os valores exatos como hipótese (d).
3. **>5 milhões de assinantes do Wellhub (P11 §3.1).** Autodeclarado via _Exame Insight_ (ago/2026), sem auditoria; "~45 mil no Brasil" vem de fonte diversa. Conferir antes de usar como base.
4. **2,5 milhões de clientes da TotalPass (P11 §3.1; §12).** Estimativa da XP (3T26) sobre dado da empresa; página oficial cita >40 mil unidades contra 39 mil do analista.
5. **R$ 140 mil–346 mil de custo com operadoras (P11 §1).** Arredondamento de R$ 140.240–346.160 (P11 §6/T1) e estimativa paramétrica a R$ 180/h — não é orçamento contratado.

## Campo 10 — Citações-âncora

1. "Sempre que não há dado oficial ou contratual aberto, a tabela abaixo registra explicitamente **\"não público\"** e documenta apenas condições específicas verificadas — ressaltando que a condição de um parceiro individual não constitui padrão uniforme de mercado." (P11 §4, citação exata)
2. "Em contraste com esses benchmarks independentes, **alegações autodeclaradas de fornecedores e parceiros (material comercial — não tratar como evidência independente)** exibem números substancialmente mais altos sem metodologia auditada" (P11 §9, citação exata)
3. "Entretanto, não há evidência pública de que essas restrições do CADE estendam-se automaticamente a **aplicativos digitais**." (P11 §8, citação exata)

## Campo 11 — Índice de fontes usadas

Apenas fontes que sustentam números dos campos 4 e 5 ou definições do campo 6. A bibliografia completa está em P11 §17.

| ID | Fonte (data/natureza) | Link | Números / usos sustentados |
|---|---|---|---|
| F01 | ANS via Exame Insight, 22/11/2026 (dado oficial em imprensa) | https://exame.com/insight/o-consumidor-quer-saude-mas-quem-esta-disposto-a-pagar-por-ela/p | N01, N02 |
| F02 | Exame Insight, 31/08/2026 (notícia; dado informado pela empresa) | https://exame.com/insight/exclusivo-wellhub-mira-ate-us-500-milhoes-em-eventual-ipo-nos-eua/p | N03 |
| F03 | XP Investimentos, 3T26/nov/2026 (análise financeira) e página oficial TotalPass | https://conteudos.xpi.com.br/acoes/relatorios/smart-fit-smft3-resultados-fortes-no-3t/ · https://totalpass.com/br/planos/ | N04 |
| F04 | Mobile Time, 30/03/2026 (notícia) | https://www.mobiletime.com.br/noticias/30/03/2026/claro-store-self-service/ | N05 |
| F05 | LGV Saúde, programa de corretores, 2026 (página oficial) | https://www.lgvsaude.com.br/parceiros/corretores | N06 |
| F06 | Wellhub Developers — Partner App APIs 1.0, 2025–2026 (documentação oficial) | https://developers.wellhub.com/product/partner-app-apis/1.0/getting-started · https://developers.wellhub.com/product/partner-app-apis/1.0/events-api | N08; regras dia 5/dia 10/dia 25 e limites de lote (campo 7) |
| F07 | Flash Benefícios — Central de Ajuda, 21/10/2026 (página oficial) | https://faq.flashapp.com.br/kb/guide/pt-BR/como-funcionam-as-parcerias-flash-UorW3OcNrP/Steps/5181863 | Tabela 1; regras de cobrança (campo 7) |
| F08 | Robert Half Guia Salarial 2026/2027 + Coalize/InfinitePay (encargos CLT) | https://www.roberthalf.com/br/pt/sobre-robert-half/imprensa/guiasalarial2027roberthalf · https://www.coalize.com.br/lps/calculadora-custo-funcionario-clt | N07, N08; R$ 11.150/mês e R$ 18.732/mês (campo 7) |
| F09 | Evernow, Dattos, TheBigInsights, Sentinel, Rio Rubio/NextGuard (cotações públicas, 2026) | https://evernow.com.br/guias/quanto-custa-pentest/ · https://www.dattos.com.br/blog/iso-27001/ · https://sentinel.angelspok.com/alternativa-consultoria-lgpd.html | N07; composição do custo de compliance |
| F10 | Scalekit / Casdoor, 2026 (benchmark internacional de engenharia) | https://www.scalekit.com/blog/build-vs-buy-how-to-approach-sso-for-your-saas-app · https://www.casdoor.com/blog/sso-for-saas | N09 |
| F11 | Baumel et al., _JMIR_, 2019 (estudo revisado por pares) | https://www.jmir.org/2019/9/e14567/ | N10 |
| F12 | Attridge/EASNA, RAND/PMC e JAMA BJ's (estudos independentes) | https://www.researchgate.net/publication/302208234_Employee_Assistance_Programs_Evidence_and_Current_Trends · https://pmc.ncbi.nlm.nih.gov/articles/PMC5158287/ · https://workintelhub.com/blogs/employee-wellness-program-statistics | N11 |
| F13 | RevenueCat, _State of Subscription Apps 2025_ | https://www.revenuecat.com/state-of-subscription-apps-2025 | N12 |
| F14 | Wellhub / Vittude / Caju / Meditopia / Sami (materiais comerciais e centrais de ajuda) | https://wellhub.com/pt-br/blog/press-releases/vitalk-agora-e-gympass/ · https://meajuda.vittude.com/pt-BR/articles/5625119-como-agendar-minhas-consultas-utilizando-o-beneficio-do-wellhub · https://www.caju.com.br/plataforma/saude-e-bem-estar · https://exame.com/insight/com-monashees-e-valor-sami-sai-da-uti-e-prepara-terreno-para-novos-investidores/p | Campo 7, item 1; claims autodeclarados |
| F15 | CADE, comunicado oficial, 22/12/2025 | https://www.gov.br/cade/pt-br/assuntos/noticias/cade-homologa-novo-tcc-com-wellhub-gympass | Campo 8, item 7; citação-âncora 3 |
| F16 | Unimed Noroeste/RS — Manual de Fornecedores, out/2026 (documento oficial) | https://unimednoroesters.com.br/wp-content/uploads/2026/10/Manual-de-Fornecedores.pdf | Campo 6 (PQF ≤69%); SLA e ponderação |
| F17 | ANVISA — Q&A RDC 657/2022 e CFP/CRP-12 Res. 09/2024 | https://www.gov.br/anvisa/pt-br/assuntos/noticias-anvisa/2022/software-como-dispositivo-medico-perguntas-e-respostas/perguntas-respostas-rdc-657-de-2022-v1-01-09-2022.pdf/@@display-file/file · https://transparencia.cfp.org.br/crp12/pergunta-frequente/atendimentopsicologicoonline/ | Campo 6 (SaMD e CFP) |
| F18 | GoodBarber / Appy Pie — Apple Guideline 4.2.6 (guias técnicos) | https://www.goodbarber.com/blog/how-to-create-an-apple-developer-account-individual-or-organization-d-u-n-s-and-the-99-fee-a1680/ · https://www.appypie.com/blog/why-app-builders-cant-publish-your-app | Campo 7, item 4; N08 |
| F19 | IBM 2025 via NextGuard/Rio Rubio (estudo de terceiros em imprensa) | https://riorubiocorretora.com.br/seguro-cyber/ · https://www.nextguardinsurance.com/guias-cyber-portuguese-brasil | Campo 7, item 7 (R$ 11,43 mi; R$ 7,19 mi) |
| F20 | PNCP — editais IFSULDEMINAS, PF 90033/2024, CPSI (contratos públicos) | https://pncp.gov.br/pncp-api/v1/orgaos/10648539000105/compras/2025/344/arquivos/13 · https://www.gov.br/pf/pt-br/assuntos/licitacoes/2024/diretoria-de-administracao-e-logistica-policial-dlog/pregao-eletronico/pregao-eletronico-no-90033-2024-uasg-200334/edital-e-anexos-pe-90033-2024-uasg-200334.pdf | Tabela 4 (setor público); campo 6 |

## Campo 12 — Bloco para o livro-razão

Propostas `P{NN}-N{YY}`. **Não gravadas no `Livro-Razao.md`** (gravação serial posterior, protocolo §7). `Status` = `reservado`; dono a definir no Brief 03. O relatório já usa a legenda (a)–(d), sem conversão.

| ID | Métrica | Valor canônico | Faixa | Recorte | Base/ano | Tipo | Confiança | Ficha e locator | Arquivo dono | Status | Última revisão |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P11-N01 | Beneficiários plano médico-hospitalar | 53,16 mi | 42% nas 10 maiores | Brasil, suplementar | ANS jul/2026 | a | alta | P11 §3.2 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N02 | Vidas coletivas vs. individuais | 39 mi / 8,3 mi | resumo: 73% dos 53,16 mi | Brasil | ANS set/2026 | a | alta | P11 §14; §1 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N03 | Assinantes Wellhub (globais) | >5 mi | >50 mil clientes; 18 países | Global, autodeclarado | Exame/ago 2026 | b | média | P11 §3.1 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N04 | Clientes TotalPass | 2,5 mi | +66% A/A; 39 mil unidades BR | BR+México | XP/set 2026 | b | média | P11 §3.1; §12 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N05 | Revenue share Claro Store | 50%/50% | condicionado a mídia interna | SVA telecom | mar/2026 | b | alta | P11 §4/T1; §16.1 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N06 | Comissão corretora LGV Saúde | 10–15% | 90 dias úteis; mín. 30 vidas | Programa público BR | 2026 | a | alta | P11 §4/T1; §3.3 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N07 | Custo DD+compliance Ano 1 | R$ 140.240–346.160 | R$ 5.780–17.020 (associações) | Operadoras vs. associações | 2026 | c | média | P11 §6/T1 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N08 | Build de integração | 16–960 h | R$ 2.500–149.500 | Cupom a white label nativo | 2026 | c | média | P11 §7/T1 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N09 | SSO in-house vs. gateway | 12–16 vs. 2–4 semanas | ~US$ 3 mil/ano (10 conexões) | Internacional | 2026 | b | média | P11 §7 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N10 | Abertura/retenção de apps (Baumel) | 4,0% / 3,9% / 3,3% | 0,0% D30 (respiração) | 93 apps Android | JMIR 2019 | b | alta | P11 §9 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N11 | Utilização anual em EAP | 3–5,5% | <1% embutido; RAND 20/40/73% | EUA | 2019–2026 | b | média | P11 §9 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N12 | Trial-to-paid Health & Fitness | 39,9% | anuais 36–53,7%; mensais 17,0% | Internacional | RevenueCat 2025 | b | média | P11 §9 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N13 | Receita líquida como % de P | 10,4%–96,5% | corretoras 60,2%; operadoras 12,0% | Simulação P=R$240 | 2026 | d | baixa | P11 §10/T1 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N14 | Breakeven usuários Ano 1 | 688–14.991 | P=360: 435–8.663 | Simulação | 2026 | d | baixa | P11 §10/T1 | a definir no Brief 03 | reservado | 26/11/2026 |
| P11-N15 | Payback contrato em escala | 15,9 meses | 78,2 meses (1.500 u.); direto 1,0 m | Agregadores, P=R$240 | 2026 | d | baixa | P11 §10/T1; §10 | a definir no Brief 03 | reservado | 26/11/2026 |

**Notas de conflito para o log do livro-razão:** (i) P11-N02 registra as duas expressões do mesmo corte ANS — "39 mi / 8,3 mi" no corpo (§14) e "73% dos 53,16 mi" no resumo (§1) — sem criar segundo ID; (ii) P11-N12 registra divergência resumo × corpo: 22,5% (P11 §1) contra 17,0% e 6,7%–12,2% (P11 §9), com resolução proposta de adotar o valor do corpo e manter 22,5% apenas como registro frágil; (iii) P11-N14 registra o arredondamento do resumo (9.500–15.000) contra os valores exatos da Tabela 4 (9.584–14.991), sem segundo canônico.

## Campo 13 — Autoavaliação

- **Extensão:** 2.199 palavras fora de tabelas (contagem conservadora).
- **Números:** 15 (N01–N15), todos com valor, unidade, recorte, tipo, confiança, locator e caveat; tipos (a) 3, (b) 6, (c) 2, (d) 4.
- **Tabelas:** 5, com locator, procedência e omissões indicadas; a Tabela 5 traz nota de fidelidade da célula "Marketplaces / SVA".
- **Campo 7:** 6 itens ausentes do resumo, cada um com a razão da importância para a decisão.
- **Frágeis:** 5 (campo 9): divergência interna, arredondamento, fonte autodeclarada, estimativa de analista e hipótese paramétrica.
- **Segunda leitura:** 10 sorteados conferidos contra o relatório — 53,16, 8,3 mi, >5 mi, 2,5 mi, R$ 140.240, R$ 24.900, 4,0%, 39,9%, 96,5%, 688/435. **10/10 corretos, sem erro**; checagem ampliada sobre 60,2%, 12,0%, 10,4%, 15,9 m, 78,2 meses e 10%–15%, todos conferidos. Única divergência: 22,5% (campos 7, 8, 9, 12). Sem refação.
- **Restrições:** sem recomendação, número inventado, T-01 atribuída ao relatório ou alteração no vault além desta ficha.
