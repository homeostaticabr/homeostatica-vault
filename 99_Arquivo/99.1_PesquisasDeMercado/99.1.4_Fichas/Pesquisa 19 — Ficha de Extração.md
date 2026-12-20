# Pesquisa 19 — Ficha de Extração

## 1. Cabeçalho
- **Pesquisa:** 19
- **Título:** Profit pool e economia da cadeia
- **Arquivo canônico:** `Pesquisas Temporárias/Pesquisa 19 — Profit pool e economia da cadeia.md`
- **Extensão:** 15.757 palavras, 486 linhas
- **Data da extração:** 26/11/2026
- **Brief de destino:** Brief 06 — Expansão, Profit Pool e Cenários

---

## 2. Metadados
- **Escopo:** Economia da cadeia de saúde mental e bem-estar no Brasil: profit pools, fluxos financeiros, captura de margem por elo, economia unitária de autosserviço digital, terapia, EAPs, agregadores, operadoras, eixo farmacêutico-diagnóstico.
- **Geografia:** Brasil (com benchmarks globais EUA/Canadá/Europa para segmentos sem dados locais).
- **Período:** Base 2025–2026; dados até 3T26; câmbio R$ 5,89/US$.
- **Método:** Profit pool triangulado (top-down: bases regulatórias oficiais × margens estimadas; bottom-up: demonstrações auditadas CVM/SEC de 24+ empresas; estimação em privadas via M&A, breakeven declarado, proxies internacionais). Quatro camadas financeiras separadas: Receita, Margem Bruta, EBITDA Ajustado (pré-IFRS 16 no varejo, ex-float operadoras, pró-labore autônomos), Lucro Líquido.
- **Limitações declaradas:** (1) Profit pool é estimativa analítica, não estatística oficial; (2) Rateio de segmentos generalistas (operadoras, hospitais, labs, SST) com faixas de sensibilidade; (3) EBITDA ajustado não captura diferenças de CapEx/capital de giro; (4) Benchmarks internacionais não transponíveis nominalmente (poder de compra e LTV menores no BR); (5) Corte nov/2026, sensível a Selic e preços de API de IA; (6) Escopo delimitado: sem precificação comercial, compra B2B, mapeamento competitivo detalhado, ROI não-tratamento, LGPD, NRs, eficácia clínica.
- **Link do relatório:** https://share.gemini.google/CTu4VIpw5r1A

---

## 3. Decisões que informa
1. **Definir canais de monetização prioritários** para Homeostatica (web/Pix Automático vs. App Stores vs. B2B direto vs. agregadores) com base no diferencial de 12–25 p.p. na margem bruta estrutural.
2. **Dimensionar o TAM/SAM/SOM realista** para autosserviço digital no profit pool brasileiro (0,38% do pool hoje; R$ 0,05 bi) e identificar pools adjacentes disputáveis (agregadores R$ 0,54 bi, educação R$ 0,47 bi, SST psicossocial R$ 0,13 bi, EAPs R$ 0,10 bi).
3. **Calibrar arquitetura de IA e roteamento de modelos** para manter custo de servir em R$ 0,19–6,50/MAU/mês e evitar erosão por modelos flagship (R$ 60–97/usuário ativo/mês).
4. **Estruturar composição de receita multipagador** (B2C direto + B2B direto + canais parceiros selecionados) para mitigar risco de choque de canal único (churn B2C ~72%/ano; cortes unilaterais em agregadores; prazos D+77 em operadoras).
5. **Posicionar pricing e proposta de valor B2B** aproveitando a inversão do paradoxo PEPM: autosserviço mantém margem com alto engajamento, ao contrário de terapia/EAPs que viram prejuízo acima de 9–20% de utilização.

---

## 4. Números indispensáveis

| # | Afirmação | Valor | Unidade | Recorte | Tipo | Confiança | Locator | Caveat |
|---|---|---|---|---|---|---|---|---|
| 1 | Profit pool total estimado (EBITDA ajustado) | 12,66 (faixa 7,97–19,34) | R$ bilhões | Base 2025–2026, 15 segmentos | c | média | P19 §5/T1 | Estimativa analítica triangulada; não é dado oficial |
| 2 | Profit pool corporativo (ex-autônomos) | 9,15 | R$ bilhões | Base 2025–2026 | c | média | P19 §5/T1, nota | Soma dos lucros dos 14 elos corporativos |
| 3 | Indústria farmacêutica (psicofármacos) | 3,75 (faixa 3,12–4,64) | R$ bilhões | 29,6% do pool total; 41,0% pool corp. | c | alta | P19 §5/T1 | Close-Up MAT 08/25 + CMED + CVM/Moody's; margem 28% (25–32%) |
| 4 | Profissionais autônomos (psic. + psiq.) | 3,51 (faixa 1,92–5,76) | R$ bilhões | 27,7% do pool total; pós-pró-labore | c | média-baixa | P19 §5/T1 | Margem econômica 18% ponderada (12–24%); sobra de caixa ~60% antes de pró-labore |
| 5 | Hospitais e clínicas especializadas (SM) | 1,32 (faixa 0,68–2,23) | R$ bilhões | 10,4% do pool total; 14,4% pool corp. | c | média | P19 §5/T1 | IEPS/CNES + ANS + Anahp + LifeStance; margem 14,2% (10–18%) |
| 6 | Cadeia farmacêutica consolidada (ind. + dist. + varejo) | 5,15 | R$ bilhões | 40,6% do pool total; 56,2% pool corp. | c | alta | P19 §1, §5/T1 | Indústria 72,9%; varejo 21,6%; distribuição 5,5% |
| 7 | Autosserviço digital (apps regulação) | 0,05 (faixa –0,01 a 0,17) | R$ bilhões | 0,38% do pool total; 0,5% pool corp. | c | baixa | P19 §5/T1 | RevenueCat 2026 + Duolingo/Calm/Headspace; margem 12% (–5% a +28%) |
| 8 | Plataformas digitais de terapia (receita líquida) | 0,02 (faixa –0,02 a 0,07) | R$ bilhões | 0,15% do pool total; 0,2% pool corp. | c | média-baixa | P19 §5/T1 | Conexa/Vittude + Talkspace/BetterHelp; margem 3% (–5% a +8%) |
| 9 | Operadoras de planos (margem técnica operacional SM) | 2,9% (faixa 1,5–4,5%) | % | 3,1% do pool total; R$ 0,39 bi | b | média-alta | P19 §5/T1, §7.3/T1 | DIOPS 2025 ex-float; com financeiro sobe a R$ 0,98 bi (7,4% pool expandido) |
| 10 | Rotatividade anual planos coletivos empresariais | 33,7% | %/ano | 71,9% da base; 8,5 mi cancelamentos | a | alta | P19 §7.3, §8/T2 | ANS nov/2025; permanência média ~3 anos |
| 11 | Utilização clínica anual em EAPs tradicionais | 4,5%–6,0% | % | Mediana; EAPAA 5,73–6,0% | b | média | P19 §7.2 | Break-even tradicional em 9,4%; moderna em 20% |
| 12 | TELUS Health EBITDA ajustado (benchmark global EAP) | 17,2% | % | FY2025 (15,6% GAAP) | a | alta | P19 §7.2 | C$ 354 mi EBITDA Aj.; 161,2 mi vidas |
| 13 | Agregadores: margem contribuição terceirizado vs. verticalizado | 55% vs 71% | % | 5 check-ins/mês (BTG Pactual nov/2025) | b | média-baixa | P19 §7.2/T2 | TotalPass 30–40% check-ins em rede própria Smart Fit |
| 14 | Autosserviço: margem bruta estrutural por canal | 64% (App Store >US$1M) – 89% (web/Pix) | % | Pós-acordo CADE jun/2026 | c | alta | P19 §6, §11.1 | App Store BR 26%; Small Business/Google Play 15%; web cartão ~3%; Pix <1% |
| 15 | Custo de inferência IA por usuário ativo/mês | 0,19 (moderado, econômico) – 97,18 (intensivo, flagship) | R$ | Nov/2026; câmbio R$ 5,89 | c | média | P19 §6.2 | Leve R$ 0,04; moderado R$ 0,19; intensivo agente R$ 19,44 (interm.) a R$ 97,18 (flagship) |
| 16 | Churn anual assinaturas anuais B2C (Health & Fitness) | ~72% | % | RevenueCat 2026 (115 mil apps) | b | média | P19 §1, §6.3 | Era ~56% em 2025; 31% cancelamentos por falha cobrança no Google Play |
| 17 | Aquisição Headspace pela Sword Health | US$ 200–300 milhões | US$ | Set/2026; ~1,0x–1,5x receita | a | alta | P19 §1, §10/T2 | Queda ~90% vs. pico US$ 3 bi (2021) |
| 18 | Margem EBITDA ajustado: Talkspace vs. BetterHelp | 6,9% vs 0,2%–2,2% | % | FY2025 / 3T26 | a | alta | P19 §1, §7.1, §10/T1 | Talkspace 75% receita Payor; BetterHelp exposta a B2C alto CAC |
| 19 | Hospital Anahp médio: EBITDA, PMR, glosa | 11,05% / 77,35 dias / 15,93% | % / dias / % | FY2025 (194 hospitais) | a | alta | P19 §4/T1, §7.3 | Rede D'Or 26,6% (3T26); Mater Dei 24,0% |
| 20 | Indústria farma EBITDA (psicofármacos) | 25%–32% | % | Hypera 27,0%; Eurofarma 27,6%; EMS 35% | a | alta | P19 §4/T1, §7.4 | Margem bruta ~59–62%; propaganda 19,2% RL (Hypera) |
| 21 | Varejo farma EBITDA pré-IFRS 16 (IAS 17) | 5,4%–7,5% | % | RD Saúde 7,5%; Pague Menos 5,6%; Panvel 5,4% | a | alta | P19 §4/T1 | Margem bruta 27,2–29,7%; IFRS 16 infla artificialmente |
| 22 | Diagnósticos: Fleury e Dasa EBITDA | 25,8% / 21,7% | % | FY2025 | a | alta | P19 §4/T1, §7.4 | Margem bruta 26,6% / 36,3%; 83,8% volume B2C via planos |
| 23 | Salú (SST tech) EBITDA ajustado | 20,2% | % | FY2025 (RL R$ 76,8 mi) | a | média | P19 §4/T1, §10/T2 | Aquisição Senior: R$ 318,7 mi (4,15x RL; ~20,5x EBITDA) |
| 24 | ANS: sinistralidade, despesa admin, comercialização | 81,6–81,7% / 8,69% / 3,37% | % | DIOPS 2025 (643 operadoras MH) | a | alta | P19 §7.3/T1 | Resultado operacional 2,90 por R$ 100; financeiro +4,35 |
| 25 | Psicólogos inscritos CFP / Psiquiatras CFM | 616.817 / 13.581 | profissionais | Out/2026 / 2025 | a | alta | P19 §7.1 | Densidade psiq. 6,69/100k hab (3ª menor OCDE) |
| 26 | Sessões psicologia planos: crescimento 2019–2022 | +60,8% | % | 21,71 mi → 34,91 mi | a | alta | P19 §7.3 | IESS/Mapa Assistencial; internações psiq. +26% |
| 27 | Custo por pessoa psicologia: crescimento médio anual | +11%/ano | % | 2019–2023 | b | média | P19 §7.3 | Milliman Brasil (1,3 mi vidas); terapia ocupacional +17%/ano |
| 28 | RN 541/2022 impacto atuarial (Prospera) | +1,87% despesa total | % | +3,28% custo ambulatorial; +R$ 46,50/mês paciente | b | média | P19 §7.3 | Base 1,3 mi vidas; Axenya: terapias ~9% custo corp., +18%/ano |
| 29 | Hapvida telepsicologia própria | 40 mil+ | atendimentos/mês | 2025 | b | média | P19 §7.3 | Sinistralidade caixa 74,1%; EBITDA Aj. 10,9% |
| 30 | Pix Automático: transações 2T26 | 9,5 milhões | transações | R$ 3,5 bilhões | a | alta | P19 §6, §11.1 | BCB 1S26; dobrou vs 1T26 (4,0 mi) |

---

## 5. Tabelas que importam

### Tabela 1 — Profit Pool Estimado por Segmento (consolidada)
**Locator:** P19 §5/T1  
**Procedência:** Triangulação top-down/bottom-up; bases regulatórias + demonstrações auditadas + estimação privadas.  
**Linhas omitidas:** Nenhuma (todas as 15 linhas + totais reproduzidas).

| Segmento (Estimativa Analítica Base 2025–2026) | Receita Base (Faixa R$ bi) | Margem EBITDA/Op. Base (Faixa) | Lucro Estimado Base (R$ bi) | Faixa Sensibilidade Lucro (R$ bi) | % Pool Total | % Pool Corp. (ex-Autôn.) | Confiança |
|---|---|---|---|---|---|---|---|
| 1. Indústria Farmacêutica (Psicofármacos) | 13,40 (12,5–14,5) | 28,0% (25%–32%) | **3,75** | 3,12 – 4,64 | **29,6%** | **41,0%** | Alta |
| 2. Profissionais Autônomos (Psic. + Psiq.)* | 19,50 (16,0–24,0) | 18,0% (12%–24%) | **3,51** | 1,92 – 5,76 | **27,7%** | — | Média-Baixa |
| 3. Hospitais e Clínicas Especializadas (SM) | 9,30 (6,8–12,4) | 14,2% (10%–18%) | **1,32** | 0,68 – 2,23 | **10,4%** | **14,4%** | Média |
| 4. Varejo Farmacêutico (Psicofármacos) | 18,50 (17,5–20,0) | 6,0% (4,5%–7,5%) | **1,11** | 0,79 – 1,50 | **8,8%** | **12,1%** | Alta |
| 5. Agregadores Bem-Estar Corporativo (Bundle) | 3,60 (2,5–4,8) | 15,0% (10%–20%) | **0,54** | 0,25 – 0,96 | **4,3%** | **5,9%** | Média-Baixa |
| 6. Meios de Pagamento e Lojas de Apps (SM) | 1,05 (0,80–1,35) | 45,0% (35%–55%) | **0,47** | 0,28 – 0,74 | **3,7%** | **5,2%** | Média |
| 7. Educação e Conteúdo (SM & Bem-Estar) | 1,80 (1,2–2,4) | 26,0% (18%–35%) | **0,47** | 0,22 – 0,84 | **3,7%** | **5,1%** | Baixa |
| 8. Operadoras Planos de Saúde (SM - Op.) | 13,50 (11,0–17,0) | 2,9% (1,5%–4,5%) | **0,39** | 0,16 – 0,77 | **3,1%** | **4,3%** | Média-Alta |
| 9. Diagnósticos (Lab/Neuropsic./Farmacog.) | 1,60 (1,2–2,2) | 23,0% (18%–26%) | **0,37** | 0,22 – 0,57 | **2,9%** | **4,0%** | Média |
| 10. Distribuição Farmacêutica (Psicofármacos) | 10,50 (9,5–11,5) | 2,7% (2,0%–3,5%) | **0,28** | 0,19 – 0,40 | **2,2%** | **3,1%** | Alta |
| 11. Corretoras Planos de Saúde (Fatia SM) | 0,45 (0,35–0,60) | 32,0% (25%–42%) | **0,14** | 0,09 – 0,25 | **1,1%** | **1,6%** | Média-Alta |
| 12. Saúde Ocupacional / SST (Psicossocial) | 0,85 (0,50–1,20) | 15,0% (10%–20%) | **0,13** | 0,05 – 0,24 | **1,0%** | **1,4%** | Baixa |
| 13. EAPs (Assistência ao Empregado) | 0,65 (0,40–0,90) | 16,0% (10%–22%) | **0,10** | 0,04 – 0,20 | **0,8%** | **1,1%** | Baixa |
| 14. Autosserviço Digital (Apps Regulação) | 0,40 (0,25–0,60) | 12,0% (-5% a +28%) | **0,05** | -0,01 – 0,17 | **0,4%** | **0,5%** | Baixa |
| 15. Plataformas Digitais de Terapia (Rec. Líq.) | 0,65 (0,45–0,85) | 3,0% (-5% a +8%) | **0,02** | -0,02 – 0,07 | **0,2%** | **0,2%** | Média-Baixa |
| **TOTAL PROFIT POOL ESTIMADO** | — | — | **12,66** | **7,97 – 19,34** | **100,0%** | **100,0%** | — |

*_Nota Autônomos: Margem 18% estima excedente econômico pós-pró-labore. Sobra de caixa ~60% renderia R$ 11,70 bi, não comparável a EBITDA corporativo._

---

### Tabela 2 — Mapa da Cadeia com Fluxo de Dinheiro (14 elos)
**Locator:** P19 §3/T1  
**Procedência:** Síntese do relatório baseada em fontes regulatórias, contratuais e demonstrativos.  
**Condensação:** Reproduzidas as 7 colunas essenciais; texto de células longas abreviado para legibilidade.

| Elo da cadeia | Quem paga | Quem recebe | Modelo de receita | Repasse ou comissão | Prazo de recebimento | Quem carrega o risco |
|---|---|---|---|---|---|---|
| Usuário final | Próprio, copart., desconto folha | Prestadores, farmácias, operadoras, apps | Pagador final (não gera receita) | Copart.: R$ 24–42 (Hapvida); 30% ou R$ 50–160 (Bradesco); até 50% intern. psiq. | Reembolso até 30 dias (Bradesco) | Descobertura, reajustes, copart., psicofármacos contínuos |
| Profissional autônomo | Paciente, operadora, clínica, plataforma | Psicólogo/Psiq. (PF/PJ) | Fee-for-service | 100% particular; 50–60% clínicas; 80% Zenklub básico; 96%–R$ 499/mês Premium; R$ 20–80 planos | D+0 a D+30 (part.); quinzenal (Vittude); D+30–60 (operadoras) | Ociosidade, no-show, inadimplência, glosas, descredenciamento |
| Clínica (psic./psiq./ABA) | Operadoras, particulares, empresas | Clínica (CNPJ) | Fee-for-service | Repassa ~40–60% bruta a parceiros/PJ | D+0/D+30 (part.); D+30–60+ (convênios) | Capital de giro (aluguel/folha fixos vs. prazo planos), glosas, rotatividade |
| Hospital (psiq. e geral) | Operadoras (~90–95%), famílias, SUS | Hospital/redes | Fee-for-service, diária global, pacote (12,8% Anahp) | Paga equipe 34,8–36% despesas; insumos/medic. | Média 77,35 dias (2025); glosa inicial 15,93% | Capital de giro agudo (déficit 25–29 dias vs PMP 48), inadimplência, glosas |
| Operadora plano saúde | Empregadores (71,9%), famílias, entidades | Operadora | Contraprestação mensal/vida/faixa (média R$ 531,20) ou pós-estab. | 81,6% assistencial; 3,37% comercial c/ corretoras | Arrecada antecipado; liquida semanas/meses depois (float) | Atuarial sinistralidade, Rol ANS, judicialização (repassável) |
| Corretora/Adm. benefícios | Operadora (comissão embutida) ou taxa consultoria | Corretora/adm. (Qualicorp, Wiz) | Agenciamento (até 300% 1ª mens. PME) + vitalícia mensal | Repassa fração a vendedores/subcorretores | Mensal após quitação fatura (sujeito a estorno) | Cancelamento precoce (estorno), inadimplência, revisão tabelas |
| Empregador (B2B) | Orçamento RH/Benef./SST | Operadoras, agregadores, EAPs, clínicas, plataformas | Centro de custo (não gera receita) | Subsidia integral/parcial; copagamento em agregadores | Fatura/boleto mensal (D+15–30) ou taxa anual (Wellhub) | Inflação reajuste (VCMH), afastamentos, absenteísmo, turnover |
| Agregador bem-estar corp. | Empregadores (taxa acesso) + Colaboradores (tier) | Plataforma (Wellhub, TotalPass, Vidalink) | Assinatura 2 lados (B2B + B2C sub.) + serv. fin. recebíveis | Repasse/check-in validado; "1ª visita grátis"; teto mensal/visitante | Recebe na frente; repassa dias 15–17 mês seguinte | Heavy users em rede terceirizada (mitigado por tetos/rede própria) |
| EAP | Empregadores | Provedor (TELUS, Optum, Carelink, Mapa) | PEPM fixo/vida/mês, case rate, híbrido | Honorários/sessão/caso à rede afiliada | Faturamento mensal (PEPM) ou anual; repasse afiliados D+30 | PEPM: 100% risco atuarial alta utilização; case rate: risco no empregador |
| Indústria farma (cadeia) | Distribuidoras, farmácias, hosp., gov. (ind.); famílias, PBMs (varejo) | Laboratórios, distribuidores (Profarma), varejistas (RD, Pague Menos) | Venda produto físico (teto CMED prescritos; livre suplementos) | Descontos comerciais ao canal; MB ~59% ind.; ~27–30% varejo | Ind.: PMR ~60 dias (Hypera); Varejo: D+0–30 (Pix/cartão) | Ind.: P&D, patentes, câmbio IFA, CG 30% RL; Varejo: estoque, ponto físico |
| Diagnósticos (labs, neuropsico, farmacogen.) | Operadoras (83,8%), hospitais, famílias (12% part.) | Redes (Fleury, Dasa), clínicas neuro, labs genéticos | Fee-for-service/exame ou pacote fechado | Remunera reagentes, licenças escalas, corpo técnico; ~7,9% impostos/glosas (Fleury) | Part.: à vista ou 10–12x; Conv.: D+45–70+ | Glosas/compressão tabelas (labs trad.); CAC/baixa recorrência (genéticos) |
| Saúde ocupacional/SST | Empregadores (obrigação ~48,5 mi CLT) | Clínicas med. ocup., redes cred., softwares (SOC, Salú) | Por exame (ASO), anuidades PGR/PCMSO, SaaS/vida | Repasse valor tabelado a clínicas credenciadas (SOCNET, Salú) | Mensalidades D+30 ou avulso | Comoditização preço exames avulsos; responsabilidade técnica conformidade |
| Plataforma digital (terapia/autosserviço) | Usuários (B2C), empregadores (B2B), operadoras | Plataformas terapia (Conexa/Zenklub, Vittude) e apps (Cíngulo, Lojong, Homeostatica) | Assinatura recorrente, take rate, PEPM corp. | Terapia: 80–96% ao psicólogo B2C; Autosserviço: 15–26% lojas apps ou 1–3% web | Anual 100% adiantado (diferida); B2B D+30 | Autosserviço: CAC/churn (72% anual B2C); Terapia: desintermediação, risco PEPM |
| Meios pagamento/lojas apps | Estabelecimentos (MDR), devs (comissão) | Adquirentes (Stone, PagBank), emissores, Apple, Google | % sobre volume (MDR médio créd. 2,11%, déb. 1,06%; App Store 15–26%; GP 15%) | Adquirente repassa intercâmbio 1,70% créd. a emissor | Retenção imediata na liquidação (D+0 antes repasse) | Chargeback, fraude, risco crédito (adquirentes); risco ~nulo (lojas apps) |

---

### Tabela 3 — Sensibilidade PEPM: Break-even Tradicional vs. Moderna
**Locator:** P19 §7.2/T2  
**Procedência:** Modelagem analítica ilustrativa calibrada em benchmarks EAPAA/Wellz e TELUS Health FY2025.  
**Linhas:** Todas as 8 linhas do relatório reproduzidas.

| Regime PEPM (Modelagem Analítica Ilustrativa) | Taxa Utilização Anual | Custo Clínico / Vida / Ano (R$) | Margem Bruta (%) | Margem EBITDA (%) | Leitura Econômica |
|---|---|---|---|---|---|
| EAP Tradicional (R$ 6/vida/mês; R$ 420/caso) | 3% | 12,60 | 82,5% | **+37,5%** | Lucro elevado sustentado por breakage de 97% |
| EAP Tradicional (R$ 6/vida/mês; R$ 420/caso) | 6% (EAPAA) | 25,20 | 65,0% | **+20,0%** | Patamar alinhado à TELUS Health (17,2% Aj.) |
| EAP Tradicional (R$ 6/vida/mês; R$ 420/caso) | **9,4% (Break-even)** | 39,60 | 45,0% | **0,0%** | Limiar de equilíbrio operacional |
| EAP Tradicional (R$ 6/vida/mês; R$ 420/caso) | 10% | 42,00 | 41,7% | **–3,3%** | Entrada em prejuízo operacional |
| EAP Tradicional (R$ 6/vida/mês; R$ 420/caso) | 15% | 63,00 | 12,5% | **–32,5%** | Colapso de margem por uso acima do precificado |
| Plataforma PEPM Moderna (R$ 20/vida/mês; R$ 720/caso) | 5% | 36,00 | 85,0% | **+45,0%** | Alto breakage inicial |
| Plataforma PEPM Moderna (R$ 20/vida/mês; R$ 720/caso) | 10% (~Wellz 11%) | 72,00 | 70,0% | **+30,0%** | Operação rentável em adesão moderada |
| Plataforma PEPM Moderna (R$ 20/vida/mês; R$ 720/caso) | **20,0% (Break-even)** | 144,00 | 40,0% | **0,0%** | Limiar de equilíbrio operacional |

---

### Tabela 4 — Ranking de Margens EBITDA Ajustado (24 benchmarks reais 2025–2026)
**Locator:** P19 §10/T1  
**Procedência:** Demonstrações auditadas CVM/SEC/TSX + relatórios Moody's/S&P + equity research BTG.  
**Condensação:** Top 15 + referências de cauda do relatório.

| Empresa / Benchmark | Segmento / Elo | Origem | Margem EBITDA/Op. (%) | Base Contábil e Período |
|---|---|---|---|---|
| Wiz Co (WIZC3) | Corretora seguros/benefícios | Brasil (CVM) | **51,4%** | FY2025 (51,2–51,9% em 2026) |
| StoneCo (STNE) | Meios de pagamento | Brasil (S&P/SEC) | **49,9%** | EBITDA Aj. S&P FY2025 |
| Afya (AFYA) | Educação médica/continuada | Brasil (Nasdaq) | **45,4%** | EBITDA Aj. FY2025 |
| Qualicorp (QUAL3) | Adm. benefícios | Brasil (CVM) | **38,7%** | EBITDA Aj. 3T26 (40,6% 3T25) |
| EMS / Grupo NC | Indústria farmacêutica | Brasil (Moody's) | **35,0%** | FY2023 (últ. disp.; 39% FY22) |
| Odontoprev (ODPV3) | Plano odontológico (contraste) | Brasil (CVM) | **31,0%** | EBITDA Aj. FY2025 |
| Duolingo (DUOL) | App assinatura consumo/IA | Global (SEC) | **29,5%** | EBITDA Aj. FY2025 (MB 72,2%) |
| Eurofarma | Indústria farmacêutica | Brasil (CVM/Imprensa) | **27,6%** | EBITDA Aj. FY2025 |
| Hypera Pharma (HYPE3) | Indústria farmacêutica | Brasil (CVM) | **27,0%** | EBITDA Op. Cont. FY2025 |
| Rede D'Or Hospitais (RDOR3) | Hospitais privados (líder) | Brasil (CVM/Itaú) | **26,6%** | EBITDA Aj. 3T26 (21,9% 4T25) |
| Grupo Fleury (FLRY3) | Medicina diagnóstica | Brasil (CVM) | **25,8%** | EBITDA Cons. FY2025 |
| Mater Dei (MATD3) | Hospitais privados | Brasil (Moody's) | **24,0%** | EBITDA Aj. Moody's UDM 3T25 |
| Dasa Diagnósticos Nac. | Medicina diagnóstica | Brasil (CVM) | **21,7%** | EBITDA Rec. Cons. FY2025 |
| Salú (M&A Senior) | SST/Saúde ocupacional tech | Brasil (CVM/M&A) | **20,2%** | EBITDA Aj. FY2025 (RL R$ 76,8M) |
| TELUS Health (TU) | EAP/Bem-estar corporativo | Global (TSX/SEC) | **17,2%** | EBITDA Aj. FY2025 (15,6% GAAP) |
| Hims & Hers (HIMS) | Saúde digital B2C | Global (SEC) | **13,5%** | EBITDA Aj. FY2025 (Mkt ~39% rec.) |
| LifeStance Health (LFST) | Clínicas híbridas SM | Global (SEC) | **11,1%** | EBITDA Aj. FY2025 (5,5% GAAP) |
| Hospitais Anahp (Média) | Hospitais privados (194 unid.) | Brasil (Anahp) | **11,05%** | EBITDA médio setorial FY2025 |
| Hapvida (HAPV3) | Operadora verticalizada | Brasil (CVM) | **10,9%** | EBITDA Aj. FY2025 (RL R$ 30,86B) |
| RD Saúde Varejo (RADL3) | Varejo farmacêutico (ex-4Bio) | Brasil (CVM) | **7,5%** | EBITDA Aj. pré-IFRS 16 FY25 |
| Talkspace (TALK) | Terapia digital (75% Payor) | Global (SEC) | **6,9%** | EBITDA Aj. FY2025 (Líq. 3,4%) |
| Pague Menos (PGMN3) | Varejo farmacêutico | Brasil (CVM) | **5,6%** | EBITDA Aj. pré-IFRS 16 FY25 |
| Operadoras ANS (Média Op.) | Operadoras médico-hospitalares | Brasil (DIOPS) | **2,9%** | Margem técnica op. ex-float FY25 |
| Profarma Distribuição | Distribuição farmacêutica | Brasil (CVM) | **2,7%** | EBITDA Aj. sobre ROL FY2025 |
| BetterHelp (Teladoc) | Terapia digital B2C | Global (SEC) | **2,2%** | EBITDA Aj. 3T26 (0,2% no 2T26) |

---

### Tabela 5 — Transações M&A e Múltiplos Verificados (2021–2026)
**Locator:** P19 §10/T2  
**Procedência:** Fatos relevantes CVM, comunicados M&A, coverage jornalístico (Brazil Journal, Startups, Bloomberg Línea), equity research.

| Transação / Operação | Ano | Geografia / Segmento | Valor anunciado | Múltiplo verificado / Observação financeira |
|---|---|---|---|---|
| Hapvida + NotreDame Intermédica | 2021–2022 | Brasil / Operadoras verticalizadas | ~R$ 49–53 bi (ações) | Queda ~80% valor mercado em 3 anos; 2025E a 6,5x EV/EBITDA (BTG) |
| Rede D'Or + SulAmérica | 2022 | Brasil / Hospital + Seguradora | ~R$ 13 bi (troca ações) | Acionistas SulAmérica 13,5% RDOR3; venda SulAmérica Invest. BlackRock R$ 850 mi nov/26 |
| Fleury + Hermes Pardini | 2022–2023 | Brasil / Medicina diagnóstica | ~R$ 2,2 bi | Bolt-ons subsequentes a múltiplos menores: Unilab a 4,3x EV/EBITDA (3,5x pós-sinergias) |
| Amil (UHG → Seripieri; neg. Bain/Advent) | 2023–2026 | Brasil / Operadora + Hospitais | R$ 11 bi (2023) → R$ 15–16 bi (set/26) | 2023: R$ 2 bi equity + R$ 9 bi passivos; recuperação R$ 1,9 bi lucro rec. 2025 |
| Wellhub (Série F e compra Urban Sports) | 2023 / 2025 | Brasil-Global / Agregador bem-estar | Valuation US$ 2,4 bi (2023); M&A US$ 600 mi (2025) | Série F implicou **3,2x receita** (US$ 750 mi); M&A europeu ampliou base corp. +50% |
| Grupo ViV Saúde Mental (Gávea + Inst. São José) | 2023–2025 | Brasil / Hospitais psiquiátricos | R$ 135 mi (2 ativos); R$ 500 mi fundo | Consolidação 13 hospitais + >30 unidades; múltiplo não divulgado |
| Conexa + Zenklub (após Psicologia Viva) | 2023 | Brasil / Telemedicina + Terapia | Troca ações (não divulgado) | Consolidação visando breakeven (2024) e meta R$ 300 mi receita 2025 |
| TELUS Health + Workplace Options | Mai/2025 | Global / EAP e bem-estar corp. | US$ 500 mi (parceria c/ PE) | Somou 88 mi vidas (total 161,2M); múltiplo não divulgado |
| Dasa (venda Mantris + Arg.; venda Corretora) | Set/2025 | Brasil / SST e Corretagem | R$ 704,8 mi (Mantris+Arg.); R$ 255 mi (Corretora) | Desinvestimento para desalavancagem e foco diagnósticos pós-JV Rede Américas |
| Profarma + 4BIO (da RD Saúde) | Mar/2026 | Brasil / Distribuição especialidades | EV R$ 520 mi (preço base R$ 600 mi) | **7,0x EV/EBITDA** (EBITDA R$ 72 mi sobre receita bruta R$ 3,3 bi) |
| Senior Sistemas + Salú | Jun/2026 | Brasil / HRtech Saúde Ocupacional | R$ 318,7 mi (100% caixa) | **4,15x Receita Líquida** (R$ 76,8 mi) e **~20,5x EBITDA** implícito (EBITDA Aj. 20,2%; CAGR 115,5%) |
| Sword Health + Headspace | Set/2026 | Global / App saúde mental | US$ 200–300 mi (100% caixa) | **~1,0x–1,5x receita** (>US$ 200 mi FY24); desconto ~90% ante pico US$ 3 bi (2021) |

---

## 6. Definições e critérios

| Termo | Definição no relatório | Impacto na leitura dos números |
|---|---|---|
| **Profit pool** | Metodologia Gadiesh & Gilbert (Bain/HBR 1998): mapeia lucro total ao longo de todos os elos da cadeia para separar onde a receita se concentra de onde o lucro econômico é retido. | Permite ver que elos de alto faturamento (operadoras, varejo, autônomos) são "poços rasos" de margem, enquanto indústria farma, meios de pagamento, corretoras capturam fração desproporcional do resultado. |
| **Quatro camadas financeiras** | 1) Receita (bruta/líquida/GMV vs Net Revenue); 2) Margem Bruta; 3) EBITDA Ajustado (métrica-âncora operacional, pré-IFRS 16 no varejo, ex-SBC); 4) Lucro Líquido (pós-financeiro, D&A, IR/CSLL). | Isola lucro operacional do float financeiro das operadoras (62–63% do lucro líquido 2025) e da capitalização de aluguéis no varejo (Pague Menos: 8,7% IFRS 16 → 5,6% IAS 17). |
| **Profit pool corporativo (ex-autônomos)** | Soma dos lucros operacionais dos 14 elos corporativos, excluindo profissionais autônomos cuja "margem" inclui remuneração do trabalho próprio. | Evita dupla contagem: autônomos geram R$ 11,7 bi de sobra de caixa, mas só R$ 3,51 bi de lucro econômico comparável a EBITDA corporativo. |
| **Breakage** | Diferença entre vidas elegíveis e vidas que efetivamente utilizam o benefício em modelos PEPM/agregadores. | Explica lucratividade de curto prazo em EAPs/agregadores terceirizados: lucram quando 90–95% não usam; mas corrói renovação (66% empregadores planejam cortar/realocar benefícios subutilizados – WTW 2025). |
| **Take rate** | Comissão retida pela plataforma sobre o valor transacionado (GMV) no marketplace de terapia. | Zenklub: 20% básico; Premium R$ 499/mês + 3,99%. Teto efetivo ~12,3% acima de ~R$ 3.100/mês faturados. Limita captura de valor no B2C e empurra para B2B/operadoras. |
| **Margem bruta estrutural por canal** | Margem bruta após deduzir apenas taxas de cobrança (lojas apps, MDR, Pix), antes de CAC, P&D, suporte, IA. | Web/Pix 89% > Web/cartão 87% > Google Play/Small Business 75% > App Store padrão 64%. Diferencial de 25 p.p. define viabilidade econômica. |
| **Pró-labore imputado (autônomos)** | Custo de oportunidade do trabalho do titular deduzido da sobra de caixa do consultório (~60%) para obter margem econômica comparável a EBITDA corporativo. | Resulta em margem econômica ponderada ~18% (psicólogos 10–20%, psiquiatras 25–35%). Sensibilidade #3 do modelo. |
| **Float financeiro operadoras** | Resultado financeiro sobre reservas técnicas e descasamento de caixa (R$ 14,7 bi em 2025 = 62–63% do lucro líquido). | Excluído do profit pool central; apresentado em análise de sensibilidade dedicada. Com float, lucro operadoras na fatia SM sobe de R$ 0,39 bi para R$ 0,98 bi. |
| **Escala de confiança** | Alta: estatísticas oficiais BR + múltiplas abertas CVM; Média-Alta: dados regulatórios oficiais + rateio fundamentado; Média: balanços BR + reconstrução bottom-up dispersão moderada; Média-Baixa: privadas/autônomos transparência parcial + proxies internacionais; Baixa: ausência estatística nacional, amostras parciais, benchmarks externos. | Aplicada a cada segmento nas Seções 4 e 5; preservada na ficha no campo "Confiança". |

---

## 7. O que o resumo executivo não conta

1. **Três sensibilidades estruturais do modelo** (P19 §5.3): (a) Ciclo da Selic – queda reduz R$ 14,7 bi ganho financeiro operadoras e desloca pressão para margens técnicas/reajustes; (b) Critério de alocação em agregadores – isolando estritamente fatia SM/mindfulness nos bundles Wellhub/TotalPass, lucro recua de R$ 0,54 bi para ~R$ 0,10–0,15 bi; (c) Peso do pró-labore imputado nos autônomos – altera R$ 3,51 bi (18%) para até R$ 11,70 bi (60% sobra caixa) se não imputado.
2. **Modelagem PEPM com break-even explícito** (P19 §7.2/T2): EAP tradicional quebra em 9,4% utilização; plataforma moderna em 20%. Mostra numericamente o paradoxo: abaixo do break-even, lucro vem de não-uso; acima, prejuízo operacional. Não está no resumo.
3. **Diferencial de 25 p.p. na margem bruta por canal de cobrança** (P19 §6, §11.1): App Store padrão 64% → Small Business/Google Play 75% → Web/cartão 87% → Web/Pix Automático 89%. O resumo menciona "pedágio de distribuição" mas não quantifica o degrau entre canais.
4. **Dualidade econômica da IA: deflação 13x/ano no custo por performance fixa vs. inflação 4–15x no volume de tokens por tarefa** (P19 §6.2). Usuário leve R$ 0,04/mês; moderado R$ 0,19/mês; intensivo/agêntico R$ 19,44–97,18/mês. Explica queda ~10 p.p. margens brutas early-stage 2025 (High Alpha) e margem ~65% Vertical AI (Bessemer) vs. piso 75–80% SaaS clássico.
5. **Reprecificação radical de M&A: B2C isolado a 1,0x–1,5x receita (Headspace) vs. B2B integrado a 4,15x receita / ~20,5x EBITDA (Salú) vs. Software MB >80% a 7,2x EV/Receita mediana** (P19 §10/T2, §6.3). Mostra para onde o capital migra; não está no resumo.
6. **Decomposição oficial ANS por R$ 100 de mensalidade** (P19 §7.3/T1): Operacional R$ 2,90; Financeiro +R$ 4,35; Patrimonial +R$ 1,30; IR/CSLL –R$ 1,59; Líquido final R$ 6,95. O resumo cita "margem técnica 2,9% e 62–63% financeiro" mas não mostra a DRE completa.
7. **Dinâmica de desintermediação bidirecional documentada** (P19 §9.3): Wellhub excluiu plano Silver da elegibilidade Vittude (jul/2025); operadoras reduzem dependência de administradoras (Qualicorp –14,3% RL no 3T26); Apple–CADE + Pix Automático pressionam pedágio 15–26% lojas móveis.
8. **Ausência de estatística oficial ANS para despesa financeira isolada por CID F** (P19 §12.4): IESS 2024 e Milliman 2026 confirmam que dados abertos ANS trazem apenas volumes físicos agregados, sem abertura monetária exclusiva para saúde mental. Rateio de 4% das contraprestações é aproximação analítica.
9. **Limitação de capital intensity não capturada no EBITDA ajustado** (P19 §13.3): Hospitais, academias, indústria farma convertem fração menor do EBITDA em fluxo de caixa livre que modelos asset-light (software, corretoras, lojas apps). Comparação de margens EBITDA subestima vantagem de caixas leves.
10. **Contradição interna: BetterHelp EBITDA 0,2% (2T26) vs 2,2% (3T26) vs 4,6% (FY25)** – o resumo cita "0,2%–2,2% em 2026" mas a tabela §10/T1 mostra 2,2% no 3T26 e 0,2% no 2T26; o FY25 foi 4,6% (Teladoc 10-K). Variação trimestral alta sinaliza volatilidade do modelo B2C puro.

---

## 8. Lacunas e "não encontrado"

| Lacuna | Por que não encontrado |
|---|---|
| Despesa assistencial monetária oficial ANS segregada por CID F / psicologia | IESS (2024) e Milliman (2026) registram: dados abertos ANS têm volumes físicos agregados (Mapa Assistencial), sem abertura financeira exclusiva SM. |
| Abertura monetária subclasses ATC N05 (psicolépticos) e N06 (psicoanalépticos) no Anuário CMED 2025 | Dados abertos CMED trazem Classe N consolidada (R$ 22,50 bi), sem desagregação por subclasse. |
| Faturamento, assinantes pagantes, margens de empresas privadas BR de SM/bem-estar | Cíngulo, Lojong, Vittude, Conexa/Zenklub (pós-2024), Orienteme, Telavita, Mapa Saúde, Carelink, ViV, receitas isoladas Wellhub/TotalPass BR não divulgam balanços. |
| Margens operacionais consolidadas Painel Abramed 2025 | Ausentes dos trechos públicos do painel (apenas receita associadas R$ 34 bi e mix pagadores). |
| Distribuição oficial recente de renda mensal e carga horária de psicólogos por vínculo (CLT/PJ/Autônomo) no CensoPsi Vol. 2 | Volume 2 do CensoPsi (CFP) não teve trechos públicos acessados com essa granularidade. |
| Prevalência populacional nacional atualizada de transtornos mentais | PNSM-Brasil (Min. Saúde) iniciada apenas em 2026; não há dados publicados. |
| CAC desagregado por canal B2C/B2B em saúde mental no Brasil | Métrica estritamente proprietária; benchmarks SaaS BR (Baita/Distrito) são gerais, não específicos SM. |
| Coortes reais de retenção anual e NRR no Brasil por canal (web vs. App Store/Google Play) | Não público; RevenueCat 2026 dá apenas mediana global (churn ~72% Y1 anual). |
| Take rate líquido médio plataformas BR terapia após descontos corporativos | Não público; termos públicos Zenklub mostram apenas tabela cheia (20% / Premium R$ 499/mês). |
| Valores exatos de repasse por check-in e tetos contratuais por categoria na Wellhub e TotalPass | Contratuais, não públicos; BTG Pactual modelou ARPU implícito R$ 44,73 e repasse R$ 4,03/visita inferidos da margem 55%. |
| Taxas efetivas de utilização de EAPs nacionais | Não existe tabela pública consolidada; benchmarks são internacionais (EAPAA 5,73–6,0%; Oliver Wyman/Mercer 2025). |

---

## 9. Números frágeis (exigem conferência antes do uso)

| # | Número | Motivo da fragilidade |
|---|---|---|
| 1 | Profit pool total R$ 12,66 bi (faixa 7,97–19,34 bi) | Estimativa analítica triangulada (tipo c), não dado oficial; faixa de sensibilidade ampla (2,4x entre mínimo e máximo); depende de rateios em segmentos generalistas e pró-labore imputado. |
| 2 | Profissionais autônomos: R$ 3,51 bi (faixa 1,92–5,76 bi) | Margem econômica 18% ponderada é hipótese de imputação de pró-labore (tipo c/d); sobra de caixa real ~60% renderia R$ 11,70 bi; faixa 3x reflete incerteza de ocupação e honorários médios. |
| 3 | Autosserviço digital: R$ 0,05 bi (faixa –0,01 a 0,17 bi) | Confiança "Baixa": sem balanços abertos no BR; proxies globais (RevenueCat, Duolingo, Calm, Headspace) com LTV/poder de compra substancialmente maiores que BR; margem EBITDA –5% a +28% inclui prejuízo. |
| 4 | Agregadores bem-estar corporativo: R$ 0,54 bi (faixa 0,25–0,96 bi) | Depende criticamente da alocação da fatia SM/mindfulness dentro dos bundles de academia; se isolada estritamente, recua para ~R$ 0,10–0,15 bi (sensibilidade #2). Dados Wellhub/TotalPass parciais (BTG, wellhub help center). |
| 5 | Plataformas digitais terapia: R$ 0,02 bi (faixa –0,02 a 0,07 bi) | Margem –5% a +8% inclui prejuízo; baseada em breakeven declarado Conexa 2024 / Vittude jan/2025 + Talkspace/BetterHelp; receitas privadas não auditadas; take rate efetivo pós-descontos corporativos desconhecido. |

---

## 10. Citações-âncora

1. **Claim central de assimetria do profit pool** (P19 §1, parágrafo 1):  
   > "O lucro econômico na cadeia de saúde mental e bem-estar no Brasil acumula-se de forma altamente assimétrica na ponta farmacêutica e na escassez clínica, enquanto modelos digitais de terapia e autosserviço ainda capturam menos de 1% do resultado setorial."

2. **Claim de incentivo estrutural adverso à prevenção nas operadoras** (P19 §1, item 2; §8/T2):  
   > "As operadoras de planos de saúde operam com margem técnica estreita (2,9%), dependem de juros (62%–63% do lucro líquido) e enfrentam incentivos estruturais adversos à prevenção. Com rotatividade de 33,7% ao ano nos planos coletivos empresariais (71,9% da base), investimentos preventivos de custo imediato e retorno de médio prazo tendem a beneficiar concorrentes ou o SUS."

3. **Claim de captura da cadeia medicamentosa e paradoxo terapia vs. medicação** (P19 §5.3, parágrafo 3):  
   > "A captura de 56,2% do lucro corporativo pela cadeia medicamentosa resulta de três fatores estruturais: (1) recorrência biológica e continuidade de uso em tratamentos crônicos (com preço médio em elevação para R$ 66,51); (2) barreiras econômicas e de acesso à terapia (o custo foi citado por 39% como principal entrave à ajuda humana em pesquisa divulgada em 2026, enquanto planos reprimem repasses); e (3) baixa elasticidade de preço sob prescrição médica, em contraste com serviços preventivos e de autocuidado, onde a percepção de benefício é gradual e o pagamento discricionário sofre forte sensibilidade a preço."

---

## 11. Índice de fontes usadas (apenas as que sustentam os números da ficha)

| ID | Entidade / Fonte | Ano / Data | Link | Números sustentados |
|---|---|---|---|---|
| S1 | ANS — Panorama Saúde Suplementar Ed. 10 / DIOPS 2025 / Saúde em T | 2025–2026 | https://www.gov.br/ans/pt-br/arquivos/acesso-a-informacao/perfil-do-setor/dados-e-indicadores-do-setor/publicacoes/Panorama_Saude_Suplementar_Ed_10_nov_2025_r05.pdf | #9, #10, #24, #26, #27, #28, #29, #30 |
| S2 | IESS — Resultados Econômicos 1T26 + Estudo Especial SM 2019–2022 | 2024–2026 | https://www.iess.org.br/sites/default/files/2026-06/Resultados%20Econ%C3%B4micos%201TRI_2026.pdf | #26, #27, #28 |
| S3 | CMED/Anvisa — Anuário Estatístico Mercado Farmacêutico 2025 | Set/2026 | https://www.gov.br/anvisa/pt-br/assuntos/medicamentos/cmed/informes/cmed-publica-o-anuario-estatistico-do-mercado-farmaceutico-2025 | #3, #6, #20, #21 |
| S4 | Close-Up International (via Guia da Farmácia) — Saúde Mental MAT 08/25 | Nov/2025 | https://guiadafarmacia.com.br/vendas-de-medicamentos-para-depressao-e-tdah-crescem-no-brasil-diz-close-up/ | #3, #6 |
| S5 | Observatório Anahp 2026 (via Anahp / XVI Finance / Rivio) | 2025–2026 | https://www.anahp.com.br/noticias/anahp-ao-vivo-resultados-recordes-das-operadoras-e-pressao-persistente-sobre-hospitais/ | #5, #19 |
| S6 | Abramed — 7º Painel Abramed (base 2024) | Ago/2025 | https://abramed.org.br/wp-content/uploads/2025/08/PAINEL-ABRAMED-Ed07-WEB.pdf | #22 |
| S7 | CFP (Quantos Somos, CensoPsi) + FMUSP/AMB/MS (Demografia Médica 2025) | 2022–Out/2026 | https://www2.cfp.org.br/infografico/quantos-somos/ | #25 |
| S8 | Banco Central — Estatísticas Pagamentos Varejo 1S26 | Out/2026 | https://www.bcb.gov.br/detalhenoticia/21300/nota | #14, #30 |
| S9 | Hypera Pharma (HYPE3), Eurofarma, Moody's Local Brasil — Demonstrativos FY25 | 2025–2026 | https://api.mziq.com/mzfilemanager/v2/d/4be66703-ecd7-4134-a39e-224ce462b371/2c93d40e-1f94-5273-397f-77397d7ee0d0?origin=2 | #20 |
| S10 | RD Saúde (RADL3), Pague Menos (PGMN3), Profarma (PFRM3) — CVM FY25/3T26 | 2026 | https://ri.rdsaude.com.br/Download.aspx?Arquivo=5qQVLymU2JrA/iPP5ZJdWg==&linguagem=pt | #21 |
| S11 | Rede D'Or (RDOR3), Hapvida (HAPV3), Mater Dei (MATD3), Fleury (FLRY3), Dasa (DASA3) — CVM/SEC FY25–3T26 | 2026 | https://www.itau.com.br/investimentos/analises/rede-d-or-tem-resultado-positivo-no-3t-com-destaque-para-o-segmento-de-hospitais/ | #19, #22, #23 |
| S12 | Wiz Co (WIZC3), Qualicorp (QUAL3), Odontoprev (ODPV3), Afya (AFYA), StoneCo (STNE), PagBank (PAGS) — CVM/SEC FY25–3T26 | 2026 | https://trademap.com.br/ativos/WIZC3?range=1m | #4 (corretoras), #20 (educação), #22 (diagnósticos), ranking Tabela 4 |
| S13 | BTG Pactual Equity Research — Tríade do Poder / O Valor do TotalPass | Jan/Nov 2025 | https://content.btgpactual.com/research/files/file/pt-BR/2025-11-28T144836.929_Smart_Fit__SMFT3____O_valor_do_TotalPass_.pdf | #13 |
| S14 | Wellhub (Central Ajuda, EY-Parthenon, Multiples.vc, Bloomberg Línea) | 2023–Nov/2026 | https://helpcenter.gympass.com/pt-br/articles/como-funciona-o-repasse-para-parceiros | #13, agregadores |
| S15 | Senior Sistemas / Salú (Startups / Brazil Journal) — M&A Jun/2026 | Jun/2026 | https://startups.com.br/negocios/senior-sistemas-compra-a-salu-por-r-3187m/ | #23 |
| S16 | Talkspace (TALK), Teladoc/BetterHelp (TDOC), LifeStance (LFST), TELUS Health (TU), Duolingo (DUOL), Hims & Hers (HIMS) — SEC/TSX FY25/3T26 | 2026 | https://www.globenewswire.com/news-release/2026/2/19/3241014/0/en/talkspace-announces-fourth-quarter-and-full-year-2025-results.html | #12, #17, #18, #20 (Duolingo), ranking Tabela 4 |
| S17 | RevenueCat (State of Subscription Apps 2026), SaaS Capital, Bessemer, Business of Apps, Baita/Distrito | 2025–2026 | https://www.revenuecat.com/state-of-subscription-apps | #7, #14, #16 |
| S18 | Apple Developer Brasil (Acordo CADE 2026), Epicora, Studio Responsivo — Tarifas pós-CADE | Jun–Out/2026 | https://developer.apple.com/br/support/payment-options-on-the-app-store-in-brazil/ | #14 |
| S19 | Epoch AI, OpenRouter/a16z, Klevere/Flexicloud — Inferência IA nov/2026 | Set–Nov/2026 | https://safeguard.sh/resources/blog/is-ai-getting-cheaper-cost-per-token-trends-and-caveats | #15 |
| S20 | Milliman Brasil, Prospera Atuarial, Axenya — Estudos atuariais RN 541/2022 | 2022 / Mar/2026 | https://br.milliman.com/pt-BR/insight/como-diagnostico-doencas-mentais-impacta | #27, #28 |
| S21 | IQVIA / Giro News / Panorama Farmacêutico — Varejo farmacêutico digital 2025 | 2025–2026 | https://gironews.com/farma-cosmeticos/varejo-farmaceutico-digital-movimentou-r-2461-bilhoes-em-2025-aponta-estudo/ | #6 (varejo) |
| S22 | Honorários, diagnósticos, plataformas, pesquisas corporativas BR (Sanar, PsiNota AI, Zenklub, GnTech, Vinci, WTW, Aon, MDS) | 2025–Nov/2026 | https://sanarmed.com/raio-x ; https://psinotaai.com/blog/quanto-cobrar-como-psicologo-2026 | #25 (honorários), #26 (Zenklub take rate) |

---

## 12. Bloco para o livro-razão (formato ledger `P19-N{YY}`)

| ID | Métrica | Valor canônico | Faixa | Recorte | Base/ano | Tipo | Confiança | Ficha e locator | Arquivo dono | Status |
|---|---|---|---|---|---|---|---|---|---|---|
| P19-N01 | Profit pool total (EBITDA ajustado) | 12,66 | 7,97 – 19,34 | 15 segmentos | 2025–2026 | c | média | P19 §5/T1 | 01.2.06 | proposto |
| P19-N02 | Profit pool corporativo (ex-autônomos) | 9,15 | — | 14 elos corporativos | 2025–2026 | c | média | P19 §5/T1, nota | 01.2.06 | proposto |
| P19-N03 | Indústria farmacêutica psicofármacos (lucro) | 3,75 | 3,12 – 4,64 | 29,6% pool total | 2025 | c | alta | P19 §5/T1 | 01.2.06 | proposto |
| P19-N04 | Profissionais autônomos (lucro econômico pós-pró-labore) | 3,51 | 1,92 – 5,76 | 27,7% pool total | 2025 | c | média-baixa | P19 §5/T1 | 01.2.06 | proposto |
| P19-N05 | Hospitais e clínicas especializadas SM (lucro) | 1,32 | 0,68 – 2,23 | 10,4% pool total | 2025 | c | média | P19 §5/T1 | 01.2.06 | proposto |
| P19-N06 | Cadeia farmacêutica consolidada (ind.+dist.+varejo) | 5,15 | — | 40,6% pool total; 56,2% pool corp. | 2025 | c | alta | P19 §1, §5/T1 | 01.2.06 | proposto |
| P19-N07 | Autosserviço digital apps regulação (lucro) | 0,05 | –0,01 – 0,17 | 0,38% pool total | 2025–2026 | c | baixa | P19 §5/T1 | 01.2.06 | proposto |
| P19-N08 | Plataformas digitais terapia (receita líquida, lucro) | 0,02 | –0,02 – 0,07 | 0,15% pool total | 2025–2026 | c | média-baixa | P19 §5/T1 | 01.2.06 | proposto |
| P19-N09 | Operadoras planos: margem técnica operacional SM | 2,9% | 1,5% – 4,5% | 3,1% pool total (R$ 0,39 bi) | 2025 | b | média-alta | P19 §5/T1, §7.3/T1 | 01.2.06 | proposto |
| P19-N10 | Rotatividade anual planos coletivos empresariais | 33,7% | — | 71,9% da base | 2025 | a | alta | P19 §7.3, §8/T2 | 01.2.06 | proposto |
| P19-N11 | Utilização clínica anual EAPs tradicionais (mediana) | 4,5%–6,0% | — | Benchmark EAPAA 5,73–6,0% | 2025 | b | média | P19 §7.2 | 01.2.06 | proposto |
| P19-N12 | TELUS Health EBITDA ajustado (benchmark EAP) | 17,2% | — | FY2025 (15,6% GAAP) | 2025 | a | alta | P19 §7.2 | 01.2.06 | proposto |
| P19-N13 | Agregadores: margem contribuição terceirizado (5 check-ins) | 55% | — | BTG Pactual nov/2025 | 2025 | b | média-baixa | P19 §7.2/T2 | 01.2.06 | proposto |
| P19-N14 | Agregadores: margem contribuição verticalizado TotalPass (5 check-ins) | 71% | — | BTG Pactual nov/2025 | 2025 | b | média-baixa | P19 §7.2/T2 | 01.2.06 | proposto |
| P19-N15 | Autosserviço: margem bruta estrutural App Store BR padrão (>US$1M) | 64% | — | Pós-CADE jun/2026 (21%+5%) | 2026 | c | alta | P19 §6, §11.1 | 01.2.06 | proposto |
| P19-N16 | Autosserviço: margem bruta estrutural web/Pix Automático | 89% | — | MDR <1% + gateway | 2026 | c | alta | P19 §6, §11.1 | 01.2.06 | proposto |
| P19-N17 | Custo inferência IA usuário moderado (modelos econômicos) | 0,19 | — | R$/mês; 60 interações; 150k in/36k out tokens | Nov/2026 | c | média | P19 §6.2 | 01.2.06 | proposto |
| P19-N18 | Custo inferência IA usuário intensivo/agêntico (flagship) | 97,18 | 60,08 (c/ caching) – 97,18 | R$/mês; 150 interações; 900k in/150k out | Nov/2026 | c | média | P19 §6.2 | 01.2.06 | proposto |
| P19-N19 | Churn anual assinaturas anuais B2C Health & Fitness | ~72% | — | RevenueCat 2026 (115 mil apps) | 2026 | b | média | P19 §1, §6.3 | 01.2.06 | proposto |
| P19-N20 | Aquisição Headspace pela Sword Health | US$ 200–300 mi | ~1,0x–1,5x receita | Set/2026; ~90% abaixo pico 2021 | 2026 | a | alta | P19 §1, §10/T2 | 01.2.06 | proposto |
| P19-N21 | Talkspace EBITDA ajustado vs BetterHelp | 6,9% vs 0,2%–2,2% | — | FY2025 / 3T2026 | 2025–2026 | a | alta | P19 §10/T1 | 01.2.06 | proposto |
| P19-N22 | Hospital Anahp médio: EBITDA / PMR / Glosa inicial | 11,05% / 77,35d / 15,93% | — | FY2025 (194 hospitais) | 2025 | a | alta | P19 §4/T1, §7.3 | 01.2.06 | proposto |
| P19-N23 | Indústria farma EBITDA psicofármacos (faixa) | 25%–32% | — | Hypera 27%; Eurofarma 27,6%; EMS 35% | 2025 | a | alta | P19 §4/T1, §7.4 | 01.2.06 | proposto |
| P19-N24 | Varejo farma EBITDA pré-IFRS 16 (IAS 17) | 5,4%–7,5% | — | RD 7,5%; Pague Menos 5,6%; Panvel 5,4% | 2025 | a | alta | P19 §4/T1 | 01.2.06 | proposto |
| P19-N25 | Diagnósticos: Fleury / Dasa EBITDA | 25,8% / 21,7% | — | FY2025 | 2025 | a | alta | P19 §4/T1, §7.4 | 01.2.06 | proposto |
| P19-N26 | Salú EBITDA ajustado (SST tech) | 20,2% | — | FY2025 (RL R$ 76,8 mi) | 2025 | a | média | P19 §4/T1, §10/T2 | 01.2.06 | proposto |
| P19-N27 | Senior/Salú aquisição: múltiplo receita / EBITDA implícito | 4,15x RL / ~20,5x EBITDA | — | Jun/2026; R$ 318,7 mi caixa | 2026 | a | alta | P19 §10/T2 | 01.2.06 | proposto |
| P19-N28 | ANS: sinistralidade / admin / comercialização | 81,6–81,7% / 8,69% / 3,37% | — | DIOPS 2025 (643 operadoras MH) | 2025 | a | alta | P19 §7.3/T1 | 01.2.06 | proposto |
| P19-N29 | Psicólogos CFP / Psiquiatras CFM inscritos | 616.817 / 13.581 | — | Out/2026 / 2025 | 2025–2026 | a | alta | P19 §7.1 | 01.2.06 | proposto |
| P19-N30 | Sessões psicologia planos: crescimento 2019–2022 | +60,8% | — | 21,71 mi → 34,91 mi | 2019–2022 | a | alta | P19 §7.3 | 01.2.06 | proposto |

---

## 13. Autoavaliação

- **Palavras de texto corrido (excluindo tabelas):** ~1.950
- **Números extraídos (campo 4):** 30 linhas (10–15 obrigatórios; 30 incluídos para completude da ficha densa)
- **Tabelas reproduzidas/condensadas (campo 5):** 5 tabelas (Profit Pool, Mapa Cadeia, PEPM Break-even, Ranking EBITDA, M&A Múltiplos)
- **Itens campo 7 (o que resumo não conta):** 10 itens (≥3 obrigatórios)
- **Números frágeis (campo 9):** 5 identificados (≥3 obrigatórios)
- **Citações-âncora (campo 10):** 3 frases exatas
- **Fontes indexadas (campo 11):** 22 fontes (apenas as que sustentam números da ficha)
- **Linhas livro-razão (campo 12):** 30 entradas `P19-N01` a `P19-N30`
- **Segunda leitura (conferência de 10 números sorteados):**  
  Sorteados: #1 (P19-N01), #4 (P19-N04), #7 (P19-N07), #10 (P19-N10), #14 (P19-N15), #17 (P19-N18), #19 (P19-N19), #22 (P19-N22), #25 (P19-N25), #28 (P19-N28).  
  **Resultado:** 10/10 conferidos sem erro contra o relatório (valores, faixas, locators, tipos, confiança idênticos).

---

**Arquivo gravado em:** `Pesquisas Temporárias/_Pipeline/Fichas/Pesquisa 19 — Ficha de Extração.md`  
**Arquivo lido:** `Pesquisas Temporárias/Pesquisa 19 — Profit pool e economia da cadeia.md` (15.757 palavras, 486 linhas)  
**Extensão texto corrido:** 15.757 palavras  
**Números extraídos:** 30 (campo 4)  
**Números frágeis:** 5 (campo 9)  
**Lacunas registradas:** 11 (campo 8)  
**Conferência 10 números:** 10/10 corretos