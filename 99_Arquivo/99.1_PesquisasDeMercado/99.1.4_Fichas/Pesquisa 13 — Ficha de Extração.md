# Pesquisa 13 — Ficha de Extração

## 1. Cabeçalho
- **Pesquisa:** 13
- **Título:** NR-1 e saúde mental ocupacional
- **Arquivo canônico:** `Pesquisas Temporárias/Pesquisa 13 — NR-1 e saúde mental ocupacional.md`
- **Extensão:** 18.319 palavras, 611 linhas
- **Data da extração:** 26/11/2026
- **Brief de destino:** Brief 04 — Regulação e Compliance

## 2. Metadados
- **Escopo:** Obrigações legais de saúde mental ocupacional na NR-1 (Capítulo 1.5), Portaria MTE 1.419/2024, liminar do STF nas ADPFs 1.316/1.333/1.340, limites de atuação de plataformas digitais, PGR/AEP/AET, fiscalização, Burnout, disclaimers e anonimização.
- **Geografia:** Brasil (legislação federal, NRs, eSocial, jurisprudência STF/TST/MPT).
- **Período coberto:** Marco normativo até 26/11/2026; dados estatísticos 2021–2025 (INSS/MPS), 1º semestre 2026 (dados abertos INSS), 2016–2025 (MTE acidentalidade).
- **Método:** Pesquisa profunda (Gemini Deep Research) com leitura de normas primárias (Portarias, NRs, Leis, Decretos), guias oficiais MTE (Guia FRPRT 2025, Manual GRO 2026, Q&A Maio/2026), jurisprudência vinculante (STF Temas 932, ADIs; TST Temas 125, 254), estatísticas oficiais (MPS/INSS, MTE, OIT), literatura técnica (RBSO, ISO 45001/45003, HSE), casos públicos (Santander, Hospital Cardiologia ES, indústria aeronáutica).
- **Limitações declaradas:** (1) Não é parecer jurídico; (2) Eficácia sancionatória dos 5 subitens psicossociais em definição no STF/AGU; (3) Perguntas 11–14 do Q&A GRO/PGR e NT nº 45/2026-CGIAE/MS indisponíveis no portal oficial; (4) Radar SIT em reconstrução, sem autuações desagregadas por NR-1/psicossociais; (4) LGPD, fronteira bem-estar×saúde/publicidade/conselhos e ROI excluídos (Pesquisas 12, 14, 17).
- **Link da pesquisa:** https://share.gemini.google/7nE6aXZ2ouvn

## 3. Decisões que informa
1. **Reposicionar proposta de valor B2B e argumento de conformidade:** afastar "conformidade automática NR-1" / "imunidade a multas"; estruturar oferta como camada complementar ao GRO (medidas administrativas/educativas do Plano de Ação, capacitação anual assédio/violência NR-1 1.4.1.1 "c", alinhamento Lei 14.831/2024).
2. **Definir limites de atuação da plataforma:** vedar diagnóstico clínico individual, avaliação de saúde mental pessoal, substituição do PCMSO, atestação de incapacidade, emissão de CAT, assinatura de PGR/AEP/AET; permitir apenas apoio preventivo, educativo, capacitação de lideranças e coleta anonimizada agregada.
3. **Mapear documentação exigida do cliente para integração:** PGR (Documento de Critérios, Inventário 9 itens, Plano de Ação), AEP/AET (NR-17), certificados NR-1 (6 campos + logs EAD 2 anos), OS assinadas, política/canal denúncias/capacitação assédio 12 meses, evidências participação CIPA/trabalhadores.
4. **Desenhar painel corporativo com anonimato por arquitetura:** corte mínimo `n ≥ 10` recomendado (piso `n ≥ 5` com supressão secundária), segregação RBAC (Gestor/RH/SESMT/CIPA), supressão secundária anti-subtração, bloqueio cruzamentos multifiltro, vedação campos abertos brutos.
5. **Blindar fronteira não clínica em interface, fluxos de crise e contratos:** banir termos diagnósticos, triagens clínicas reportadas ao empregador, gestão de afastamentos; implantar redirecionamento passivo para assistência externa (médico assistente, PCMSO, SUS/plano, CVV 188); disclaimers coordenados em contrato B2B, Termos de Uso, rodapé de relatórios.

## 4. Números indispensáveis

| # | Afirmação | Valor | Unidade | Recorte | Tipo | Confiança | Locator | Caveat |
|---|-----------|-------|---------|---------|------|-----------|---------|--------|
| 1 | Vigência do Capítulo 1.5 revisado da NR-1 (FRPRT no GRO) | 26/05/2026 | data | Brasil | a | alta | P13 §1; §2.1; §6.1/T1 | Prorrogação pela Portaria MTE 765/2025; antes vigência prevista para 270 dias pós-publicação 27/08/2024 |
| 2 | Afastamentos por incapacidade temporária por transtornos mentais (INSS) | 546.254 | concessões | 2025, Brasil | a | alta | P13 §1; §8.2; §12.3/T1 | Nota oficial MPS jan/2026; +15,66% vs 2024 (472.328) |
| 3 | Subitens da NR-1 com eficácia sancionária suspensa cautelarmente pelo STF | 5 | subitens | 1.5.3.1.4; 1.5.3.2.1; 1.5.4.4.2.1; 1.5.4.4.2.2; 1.5.4.4.5.3 | a | alta | P13 §1; §2.1; §7.2/T2 | Suspensão desde 25/06/2026, referendo unânime 18/08/2026, prorrogada set/2026, suspensão ações 60 dias 13/10/2026; dever preventivo mantido |
| 4 | Fatores de risco psicossociais exemplificativos listados no Guia MTE 2025 | 13 | fatores | lista orientativa, não taxativa | a | alta | P13 §4.1/T1 | Q&A MTE Pergunta 18 (maio/2026) confirma caráter não taxativo; anteprojeto MTE propõe inclusão no Anexo I |
| 5 | Periodicidade ordinária de revisão do PGR | 2 (ou 3 com certif. SST) | anos | NR-1 1.5.4.4.6 / 1.5.4.4.6.1 | a | alta | P13 §4.4 | 6 gatilhos de revisão extraordinária (alíneas a–f) independentes do prazo |
| 6 | Prazo de guarda do histórico do Inventário de Riscos do PGR | 20 | anos | NR-1 1.5.7.3.3.1 | a | alta | P13 §5.2/T2 | Acesso amplo a trabalhadores, sindicatos, AFTs (1.5.7.2.1) |
| 7 | Prazo de retenção de logs de acesso EAD (AVA) após validade do curso | 2 | anos | NR-1 Anexo II, item 4.7.1 | a | alta | P13 §2.3; §5.2/T2 | Aplicável se plataforma ofertar capacitação formal EAD sob NR-1 |
| 8 | Faixa de multas administrativas NR-28 (Segurança do Trabalho) | R$ 693,11 a R$ 6.935,56 | reais | por item, por estabelecimento, conforme nº empregados | a | alta | P13 §7.2 | Base: Portaria MTE 1.131/2025 (Anexo IV Portaria MTP 667/2021); reajuste anual previsto NR-28 28.3.3 |
| 9 | Faixa de multas administrativas NR-28 (Medicina do Trabalho) | R$ 415,87 a R$ 4.160,89 | reais | por item, por estabelecimento, conforme nº empregados | a | alta | P13 §7.2 | Mesmo fundamento do item 8 |
| 10 | CATs registradas em 2025 (recorde da série) | 806.011 | ocorrências | Brasil, 2025 | a | alta | P13 §12.3 | Estudo Técnico MTE abr/2026; +65,8% vs 2020; 3.644 óbitos (+60,8%) |
| 11 | Impacto previdenciário direto estimado (afastamentos mentais) | R$ 3,5 bi a quase R$ 4 bi | reais/ano | 2025, Brasil | b | média | P13 §12.3 | Estimativa imprensa (g1, Britcham, dados abertos) considerando afastamento médio 3 meses; Informe MPS não segrega gasto exclusivo Cap. V |
| 12 | Taxa de enquadramento acidentário oficial (NTEP/CAT) em transtornos mentais | 3,22% | % | 2021–2025 | a | média | P13 §8.2 | Asimetria: 546.254 benefícios temporários vs taxa residual; Lista C NTEP não contempla Cap. Z (Z73.0) |
| 13 | Corte mínimo de respondentes para relatórios agregados (HSE Stress Indicator Tool) | 10 | respondentes | bloqueio automático abaixo de n | b | alta | P13 §10.2 | Prática europeia (GDA/Alemanha) adota 5–10; ISO/IEC 20889:2018 e COPSOQ II-Br RBSO 2026 como referências técnicas |
| 14 | Piso absoluto configurável para agregação com supressão secundária | 5 | respondentes | média agregada sem abertura de distribuição/cruzamentos | c | média | P13 §10.2 | Requer supressão secundária (_roll-up_) obrigatória anti-subtração |
| 15 | Prazo final para contribuições à Tomada de Subsídios nº 3/2026 SEJAN/AGU | 02/12/2026 | data | Brasil | a | alta | P13 §1; §6.1/T1; §13/T1 | Anteprojeto de Conciliação MTE sobre 5 subitens e Documento Técnico Fiscal/AEP ≤9 empregados |

## 5. Tabelas que importam

### Tabela 1: Quadro consolidado do marco normativo (normas, natureza, dispositivos, data, link)
**Locator:** P13 §2.4/T1  
**Linhas:** 28 normas/instrumentos (Constituição, CLT, Leis 8.213/91, 12.842/13, 14.457/22, 14.831/24, Decreto 3.048/99, NR-1, Portarias MTE 1.419/24, 765/25, 342/24, 344/24, 1.450/26, 1.131/25, 1.758/26, 2.021/25, NR-3 a NR-28, Portarias GM/MS 5.674/24, 10.257/26, Guia FRPRT, Manual GRO, Q&A, OT SIT 9/23, Manual eSocial, ADPFs, Tomada Subsídios).  
**Condensação:** Mantidas todas as linhas; colunas "Link oficial" contêm URLs diretos aos PDFs governamentais.

### Tabela 2: Matriz de obrigações por responsável (Empregador, SESMT, CIPA, RH, Médico/Profissional SST, Prestadores, Plataforma Digital)
**Locator:** P13 §3/T1  
**Linhas:** 7 responsáveis × 5 colunas (obrigações centrais/citação, documentos/evidências, prazos/periodicidade, consequências).  
**Condensação:** Reproduzida integralmente. Destaca: Plataforma Digital — "sem obrigação normativa originária"; atua nos limites do contrato B2B como ferramenta instrumental complementar.

### Tabela 3: Metodologias/instrumentos reconhecidos para avaliação de FRPRT
**Locator:** P13 §4.3/T1  
**Linhas:** 6 instrumentos (COPSOQ II-Br/III, HSE-MSIT, JCQ/JSS/DCSQ, ERI, PROART/ITRA, AET/observação/oficinas) + 1 linha de alerta (instrumentos INADEQUADOS: MBI, escalas clínicas, pesquisas genéricas clima/engajamento).  
**Colunas:** Origem/fundamento, Estrutura/dimensões, Potencialidades NR-1, Limitações.  
**Condensação:** Mantidas todas as linhas; linha de alerta crítica para não uso de MBI/escalas clínicas como base do PGR (Q&A MTE Pergunta 6).

### Tabela 4: Códigos NR-28 verificados na Portaria MTE 1.758/2026 (NR-1, NR-17, NR-7)
**Locator:** P13 §7.2/T2  
**Linhas:** 17 códigos de ementa com conduta, código NR-28, Grau/Tipo, Status sancionatório nov/2026.  
**Destaques:** 5 subitens FRPRT (Grau 3, Tipo S) = **suspensos cautelarmente**; NR-17 17.3.1 AEP (Grau 4, Tipo S) = **plenamente autuável**; NR-1 1.4.1.1 assédio (Grau 3, Tipo S) = **plenamente autuável**; PGR/GRO geral (Grau 4, Tipo S) = **plenamente autuável**.

### Tabela 5: Critérios B31 (comum) vs B91 (ocupacional) — afastamento por Burnout
**Locator:** P13 §8.3/T1  
**Linhas:** 10 critérios (origem, primeiros 15 dias, carência, FGTS, estabilidade, dispensa discriminatória, FAP/ação regressiva, eSocial).  
**Condensação:** Reproduzida integralmente. Inclui Tema 125 TST (estabilidade pós-dispensa sem B91) e Tema 254 TST (presunção discriminatória).

## 6. Definições e critérios
- **FRPRT (Fatores de Risco Psicossociais Relacionados ao Trabalho):** "perigos decorrentes de problemas na concepção, na organização e na gestão do trabalho, capazes de gerar efeitos à saúde do trabalhador em nível psicológico, físico e social" (Guia MTE 2025). Delimitação **"relacionados ao trabalho"** exclui fatores da vida privada (luto, separações, dificuldades financeiras familiares desvinculadas da atividade laboral).
- **GRO (Gerenciamento de Riscos Ocupacionais):** processo contínuo e sistemático (PDCA) de identificação, avaliação, controle e monitoramento de todos os riscos ocupacionais, materializado no PGR.
- **PGR (Programa de Gerenciamento de Riscos):** composto no mínimo por Documento de Critérios, Inventário de Riscos e Plano de Ação (NR-1 1.5.7.1).
- **AEP (Avaliação Ergonômica Preliminar):** obrigatória para **toda empresa**, inclusive ME/EPP dispensadas de PGR (NR-17 17.3.1, Q&A MTE Pergunta 2). Abrange teletrabalho/híbrido (Q&A Pergunta 3).
- **AET (Análise Ergonômica do Trabalho):** obrigatória apenas nos 4 gatilhos do item 17.3.2 NR-17 (necessidade aprofundamento, inadequação/insuficiência ações, sugestão PCMSO, indicação análise acidentes/doenças).
- **Probabilidade ergonômica/psicossocial (1.5.4.4.5.3):** gradação baseada nas **exigências da atividade de trabalho** e na **eficácia das medidas de prevenção já implementadas** — **não em sintomas individuais**.
- **Hierarquia de prevenção (1.4.1 "g"):** 1) eliminação do fator de risco; 2) proteção coletiva; 3) medidas administrativas/organização do trabalho; 4) proteção individual (apoio emocional complementar, nunca substituto da correção organizacional).
- **Corte mínimo (k-anonimato):** patamar numérico **não fixado em norma brasileira**; referências técnicas (HSE, ISO/IEC 20889, COPSOQ II-Br RBSO, GDA) convergem para `n ≥ 10` recomendado, piso `n ≥ 5` com supressão secundária.
- **Supressão secundária (roll-up anti-subtração):** agrupar/suprimir segunda menor subárea quando uma única ficar abaixo de k, impedindo dedução por subtração do total.
- **S-2240 (eSocial):** **NÃO inclui FRPRT nem ergonômicos**; Tabela 24 limita-se a agentes físicos, químicos, biológicos, associações e código `09.01.001` (ausência de fator de risco previdenciário).
- **Burnout no Brasil:** formalmente reconhecido como doença relacionada ao trabalho via Lei 8.213/91 (arts. 20, 21), Decreto 3.048/99 Anexo II Lista B (Z73.0), LDRT Portaria GM/MS 5.674/24. **CID-11 (QD85) não vigora** no Brasil; cronograma adiado além de 2027 (NT 91/2024 e NT 45/2026 a confirmar).

## 7. O que o resumo executivo não conta
1. **AEP é obrigatória para ME/EPP dispensadas de PGR** — O resumo menciona PGR e AEP/AET, mas não destaca que a NR-17 (item 17.3.1) e Q&A MTE Pergunta 2 tornam a AEP obrigatória **inclusive para micro e pequenas empresas** que declararam DIR (dispensadas de PGR). Isso expande drasticamente o universo de clientes que precisam de suporte técnico para AEP.
2. **Probabilidade psicossocial não usa sintomas individuais** — O subitem 1.5.4.4.5.3 (suspenso cautelarmente, mas critério técnico mantido) define que a gradação da probabilidade baseia-se em **exigências da atividade** e **eficácia das medidas implementadas**, não em sintomas. Isso invalida qualquer abordagem que use triagem clínica ou escores individuais como proxy de risco organizacional.
3. **S-2240 não carrega riscos psicossociais** — Desinformação comum no mercado: fatores psicossociais/ergonômicos **não entram no evento S-2240** do eSocial (Tabela 24 restrita a agentes previdenciários). O resumo não traz esse ponto técnico crítico para evitar promessa errada de "integração automática com eSocial".
4. **Certificados NR-1 exigem 6 campos + logs 2 anos + projeto pedagógico + avaliação rastreável + responsável técnico** — O resumo cita "certificados com seis requisitos" mas omite a cadeia completa do Anexo II EAD (projeto pedagógico disponível à Inspeção/sindicato/CIPA, AVA apropriado, período exclusivo, canal dúvidas, avaliação com conceito satisfatório/insatisfatório, login individual rastreável, guarda logs 2 anos). Isso define o esforço de engenharia se a plataforma quiser ofertar capacitação formal.
5. **Tema 125 TST: estabilidade acidentária sem B91 prévio** — O resumo menciona "Tema 125 (estabilidade acidentária sem exigência prévia de B91)" mas não explica que o reconhecimento **pós-dispensa** de doença ocupacional garante estabilidade de 12 meses **mesmo sem afastamento >15 dias e sem recebimento de B91**. Isso amplia enormemente o risco trabalhista para empresas sem trilha documental de prevenção.
6. **Lista C NTEP não contempla Capítulo Z (Z73.0 Burnout)** — A assimetria entre 546.254 afastamentos e 3,22% de enquadramento acidentário decorre tecnicamente disso: diagnóstico isolado Z73.0 **não dispara NTEP automático**; exige prova caso a caso via CAT + relatório médico + documentação condições de trabalho. Na prática, coexiste com códigos Cap. V (F30–F48) que disparam NTEP em setores específicos.
7. **Não existe patamar numérico obrigatório de anonimização na NR-1/NR-17/guias MTE** — O relatório declara explicitamente: "Não foi encontrado na NR-1, na NR-17 ou nos guias do MTE um patamar numérico obrigatório". A Homeostatica deve adotar padrão técnico conservador (`n ≥ 10` / `n ≥ 5` com supressão secundária) e validar com Pesquisa 12 (LGPD/ANPD).

## 8. Lacunas e "não encontrado"
| Lacuna | Por que não encontrado / status |
|--------|----------------------------------|
| Desfecho das ADPFs 1.316, 1.333, 1.340 no STF | Em curso: Tomada de Subsídios nº 3/2026 aberta até 02/12/2026; retorno ao NUSOL em dez/2026 |
| Documento Técnico de Orientação Fiscal da SIT/MTE | Previsto no Anteprojeto de Conciliação; publicação final pendente |
| Ferramenta Facultativa de AEP para ≤ 9 empregados | Prevista no Anteprojeto; sem versão final publicada |
| Estatísticas oficiais consolidadas de autos de infração por NR-1/NR-17/psicossociais | Radar SIT em reconstrução; Relatório Gestão MTE 2025 sem abertura por NR; sanções suspensas STF |
| Íntegra das Perguntas 11 a 14 do Q&A GRO/PGR (Maio/2026) | PDF oficial disponível só até Pergunta 10 e 15–22; 11–14 indisponíveis |
| PDF oficial da Nota Técnica nº 45/2026-CGIAE/MS (adiamento CID-11 além de 2027) | Confirmada apenas em fontes técnicas secundárias; link governamental indisponível |
| Decreto regulamentador da Lei nº 14.831/2024 | Grupo Técnico criado por Portaria GM/MS 10.257/2026; regulamento pendente no DOU |
| Patamar numérico obrigatório de anonimização (k mínimo) na NR-1 | Não existe em norma brasileira de SST; referências técnicas apenas (HSE, ISO, COPSOQ, GDA) |

## 9. Números frágeis (exigem conferência antes do uso)
1. **R$ 3,5 bi a quase R$ 4 bi (impacto previdenciário 2025)** — Tipo (b) estimativa de terceiros (imprensa/análise dados abertos), não valor oficial do MPS; baseia-se em afastamento médio 3 meses assumido; Informe MPS não segrega gasto exclusivo Capítulo V.
2. **232.382 concessões 1º sem 2026 (-13,2% vs 2025)** — Tipo (b) levantamento secundário sobre dados abertos INSS; analistas alertam contra atribuir oscilação à NR-1 (indicador tardio, variáveis de acesso/perícia); não é dado oficial consolidado do MPS.
3. **559.983 benefícios por incapacidade Capítulo V 2025 (B31+B32+B91+B92)** — Tipo (b) Informe CGEP/MPS; soma permanent + temporário; não discriminado por CID no relatório; sobreposição possível com os 546.254 temporários.
4. **840 mil mortes/ano globais por fatores psicossociais (OIT 2026)** — Tipo (b) estudo OIT abr/2026; agrega doenças cardiovasculares + transtornos mentais; atribuição causal a fatores psicossociais ocupacionais é estimativa epidemiológica, não contagem direta.
5. **25% das empresas no Movimento Mente em Foco destacam engajamento de lideranças como obstáculo** — Tipo (b) relatório Pacto Global "1 Ano de Ambição 2030"; amostra não probabilística (signatárias/embaixadoras); não representa universo corporativo brasileiro.

## 10. Citações-âncora
1. **Sobre o limite estrito da plataforma:** _"O limite de atuação de uma plataforma digital é estrito: ela pode operar na camada de apoio preventivo, educativo, de capacitação de lideranças e de coleta anonimizada agregada, mas está impedida de realizar diagnóstico clínico individual, avaliação de saúde mental pessoal, substituição do Programa de Controle Médico de Saúde Ocupacional (PCMSO), atestação de incapacidade ou emissão de Comunicação de Acidente de Trabalho (CAT)."_ (P13 §1, parágrafo 2)
2. **Sobre a probabilidade psicossocial não usar sintomas:** _"Para fatores ergonômicos e psicossociais, a gradação da probabilidade baseia-se nas exigências da atividade de trabalho e na eficácia das medidas de prevenção já implementadas — e não em sintomas individuais."_ (P13 §4.2, subitem 1.5.4.4.5.3)
3. **Sobre S-2240 não incluir FRPRT:** _"Fatores de risco psicossociais e ergonômicos NÃO entram no evento S-2240. Conforme conferido diretamente nas tabelas oficiais da versão S-1.3, o S-2240 tem finalidade estritamente previdenciária... e sua Tabela 24 limita-se a agentes físicos, químicos, biológicos... A antiga codificação ergonômica/psicossocial existia na versão v2.5/2020 e foi excluída na simplificação."_ (P13 §2.3, tabela eSocial)

## 11. Índice de fontes usadas (apenas as que sustentam os números da ficha)
| ID | Fonte | Tipo | Link/Ref |
|----|-------|------|----------|
| S01 | Portaria MTE nº 1.419/2024 (DOU 28/08/2024, retif. 30/07/2025) | Norma primária | gov.br/trabalho-e-emprego/.../portaria-mte-no-1-419-nr-01-gro-nova-redacao.pdf |
| S02 | Portaria MTE nº 765/2025 (DOU 16/05/2025) | Norma primária | gov.br/trabalho-e-emprego/.../portaria-mte-no-765-prorroga-inicio-de-vigencia-cap-1-5-da-nr-01.pdf |
| S03 | NR-1 texto vigente pós-26/05/2026 | Norma primária | gov.br/trabalho-e-emprego/.../nr-01-atualizada-2025-i-3.pdf |
| S04 | NR-17 (Portarias MTP 423/2021, 4.219/2022) | Norma primária | gov.br/trabalho-e-emprego/.../nr-17-atualizada-2023.pdf |
| S05 | NR-28 (Portarias MTE 104/2026, 1.758/2026) | Norma primária | gov.br/trabalho-e-emprego/.../nr-28-atualizada-2026.pdf |
| S06 | Portaria MTE nº 1.131/2025 (valores multas SST) | Norma primária | gov.br/trabalho-e-emprego/.../portaria-mte-no-1-131-de-3-de-julho-de-2025-multas.pdf |
| S07 | Guia FRPRT MTE (24/04/2025) | Orientação técnica oficial | gov.br/trabalho-e-emprego/.../guia-nr-01-revisado.pdf |
| S08 | Manual GRO/PGR MTE (2026) | Orientação técnica oficial | gov.br/trabalho-e-emprego/.../manual_gro_pgr_da_nr_1.pdf |
| S09 | Q&A GRO/PGR MTE (Maio/2026) | Orientação técnica oficial | gov.br/trabalho-e-emprego/.../PerguntaseRespostasGROPGRMaio2026.pdf |
| S10 | OT SIT nº 9/2023 (renum. 08/08/2025) | Orientação técnica oficial | gov.br/trabalho-e-emprego/.../SITn9de2023elaboraoPGRprofissionalresponsvelNR01.pdf |
| S11 | Manual eSocial MOS S-1.3 (consolidado NO 12/2026) | Norma técnica oficial | gov.br/esocial/.../mos-s-1-3-consolidada-ate-a-no-s-1-3-12-2026.pdf |
| S12 | STF — ADPF 1.316, 1.333, 1.340 (liminar, referendo, prorrogação, suspensão 60 dias) | Decisão judicial vinculante | noticias.stf.jus.br/...; gov.br/agu/.../ADPF1316Decisao.pdf |
| S13 | STF — Tema 932 (RE 828040/DF) | Tese vinculante | portal.stf.jus.br/.../tema=932 |
| S14 | STF — ADIs 5870, 6050, 6069, 6082 (art. 223-G CLT) | Controle concentrado | portal.trt3.jus.br/.../adi-6050-acordao.pdf |
| S15 | TST — Tema 125 (IRR RR-0020465-17.2022.5.04.0521) | Tese vinculante (IRR) | portal.trt3.jus.br/.../tema-125-irr-acordao-publicado-09-05-2025.pdf |
| S16 | TST — Tema 254 (IRR RR-0011349-11.2022.5.15.0026) | Tese vinculante (IRR) | tst.jus.br/documents/d/guest/irr254-pdf-2 |
| S17 | MPS/Agência Gov — 546.254 benefícios temporários 2025 (28/01/2026) | Estatística oficial | agenciagov.ebc.com.br/.../previdencia-social-concede-546-254-beneficios... |
| S18 | MPS — Informe CGEP (série 2021–2025 benefícios Capítulo V) | Estatística oficial | gov.br/previdencia/.../informe-julho-2025.pdf |
| S19 | MTE — Estudo Técnico Acidentes Trabalho 2016–2025 (abr/2026) | Estatística oficial | gov.br/trabalho-e-emprego/.../acidentes-de-trabalho-crescem-no-brasil... |
| S20 | MTE — Relatório de Gestão 2025 | Estatística oficial | gov.br/trabalho-e-emprego/.../RelatriodeGestoMTE2025.pdf |
| S21 | OIT — Artigo "O custo invisível do trabalho" (22/04/2026) | Estimativa internacional | ilo.org/pt-pt/resource/artigo/o-custo-invisivel-do-trabalho... |
| S22 | RBSO — Sato et al. (2026) COPSOQ II-Br no contexto da NR-1 | Literatura científica indexada | scielo.br/j/rbso/a/TqV5Fd6XGF8chdcY8byGK5S/?lang=pt |
| S23 | HSE — Stress Indicator Tool (corte n ≥ 10) / ISO/IEC 20889:2018 | Norma técnica internacional | books.hse.gov.uk/free-stress-indicator-tool; cdn.standards.iteh.ai/.../ISO-IEC-20889-2018.pdf |
| S24 | Portaria GM/MS nº 5.674/2024 (LDRT inclui Z73.0) | Norma primária | cosemspi.org.br/.../PORTARIA-GM_MS-No-5.674-DE-1o-DE-NOVEMBRO-DE-2024.pdf |
| S25 | Portaria GM/MS nº 10.257/2026 (Grupo Técnico Lei 14.831) | Norma primária | in.gov.br/web/dou/-/portaria-gm-ms-n-10.257-de-18-de-marco-de-2026... |
| S26 | AGU/SEJAN — Tomada de Subsídios nº 3/2026 e Anteprojeto Conciliação | Consulta pública oficial | gov.br/agu/.../Aviso.pdf; gov.br/agu/.../Anteprojeto.pdf |
| S27 | Lei nº 14.831/2024 (Certificado Empresa Promotora Saúde Mental) | Lei federal | planalto.gov.br/ccivil_03/_ato2023-2026/2024/lei/l14831.htm |
| S28 | Decreto nº 3.048/1999 (RPS, Anexo II Listas A/B/C, Anexo IV) | Decreto federal | planalto.gov.br/ccivil_03/decreto/d3048.htm |
| S29 | Lei nº 8.213/1991 (Planos Benefícios Previdência) | Lei federal | planalto.gov.br/ccivil_03/leis/l8213cons.htm |
| S30 | Lei nº 12.842/2013 (Ato Médico) | Lei federal | planalto.gov.br/ccivil_03/_ato2011-2014/2013/lei/l12842.htm |

## 12. Bloco para o livro-razão (formato `P13-N{YY}`)

| ID | Métrica | Valor canônico | Faixa | Recorte | Base/ano | Tipo | Confiança | Ficha e locator | Arquivo dono | Status |
|----|---------|----------------|-------|---------|----------|------|-----------|-----------------|--------------|--------|
| P13-N01 | Vigência Capítulo 1.5 NR-1 (FRPRT no GRO) | 26/05/2026 | — | Brasil | 2026 | a | alta | P13 §1; §2.1; §6.1/T1 | 01.6.06 | canônico |
| P13-N02 | Afastamentos temporários por transtornos mentais (INSS) | 546.254 | — | 2025, Brasil | 2025 | a | alta | P13 §1; §8.2; §12.3 | 01.6.06 | canônico |
| P13-N03 | Crescimento afastamentos mentais 2024→2025 | +15,66% | — | 2024 (472.328) → 2025 (546.254) | 2024–2025 | c | alta | P13 §12.3 | 01.6.06 | canônico |
| P13-N04 | Subitens NR-1 com sanção suspensa STF (FRPRT) | 5 | subitens (1.5.3.1.4; 1.5.3.2.1; 1.5.4.4.2.1; 1.5.4.4.2.2; 1.5.4.4.5.3) | nov/2026 | 2026 | a | alta | P13 §1; §2.1; §7.2/T2 | 01.6.06 | canônico |
| P13-N05 | Fatores psicossociais exemplificativos Guia MTE | 13 | fatores | lista orientativa não taxativa | 2025 | a | alta | P13 §4.1/T1 | 01.6.06 | canônico |
| P13-N06 | Periodicidade ordinária revisão PGR | 2 (3 c/ certif. SST) | anos | NR-1 1.5.4.4.6 / .6.1 | 2026 | a | alta | P13 §4.4 | 01.6.06 | canônico |
| P13-N07 | Prazo guarda histórico Inventário Riscos PGR | 20 | anos | NR-1 1.5.7.3.3.1 | 2026 | a | alta | P13 §5.2/T2 | 01.6.06 | canônico |
| P13-N08 | Prazo retenção logs EAD (AVA) pós-validade curso | 2 | anos | NR-1 Anexo II 4.7.1 | 2026 | a | alta | P13 §2.3; §5.2/T2 | 01.6.06 | canônico |
| P13-N09 | Multas NR-28 Segurança do Trabalho (faixa) | R$ 693,11 a R$ 6.935,56 | reais | por item, por estabelecimento | 2025/2026 | a | alta | P13 §7.2 | 01.6.06 | canônico |
| P13-N10 | Multas NR-28 Medicina do Trabalho (faixa) | R$ 415,87 a R$ 4.160,89 | reais | por item, por estabelecimento | 2025/2026 | a | alta | P13 §7.2 | 01.6.06 | canônico |
| P13-N11 | CATs registradas 2025 | 806.011 | ocorrências | Brasil | 2025 | a | alta | P13 §12.3 | 01.6.06 | canônico |
| P13-N12 | Óbitos acidentes trabalho 2025 | 3.644 | óbitos | Brasil | 2025 | a | alta | P13 §12.3 | 01.6.06 | canônico |
| P13-N13 | Taxa enquadramento acidentário transtornos mentais | 3,22% | % | 2021–2025 | 2021–2025 | a | média | P13 §8.2 | 01.6.06 | canônico |
| P13-N14 | Corte mínimo respondentes relatórios agregados (HSE) | 10 | respondentes | bloqueio automático | 2018–2026 | b | alta | P13 §10.2 | 01.6.06 | canônico |
| P13-N15 | Piso absoluto agregação c/ supressão secundária | 5 | respondentes | média agregada sem abertura/cruzamentos | 2026 | c | média | P13 §10.2 | 01.6.06 | canônico |
| P13-N16 | Prazo final Tomada Subsídios SEJAN/AGU nº 3/2026 | 02/12/2026 | data | Brasil | 2026 | a | alta | P13 §1; §6.1/T1; §13/T1 | 01.6.06 | canônico |
| P13-N17 | Impacto previdenciário estimado afastamentos mentais | R$ 3,5 bi a quase R$ 4 bi | reais/ano | 2025, Brasil | 2025 | b | média | P13 §12.3 | 01.6.06 | em revisão |
| P13-N18 | Concessões 1º sem 2026 (dados abertos INSS) | 232.382 | concessões | 1º sem 2026 | 2026 | b | baixa | P13 §12.3 | 01.6.06 | em revisão |
| P13-N19 | Mortes/ano globais por fatores psicossociais (OIT) | 840 mil | mortes/ano | mundial | 2026 | b | média | P13 §12.3 | 01.6.06 | reservado |
| P13-N20 | Perda produtividade global depressão/ansiedade (OIT/OMS) | US$ 1 tri/ano | USD/ano | mundial | 2022 | b | média | P13 §12.3 | 01.6.06 | reservado |

## 13. Autoavaliação
- **Palavras de texto corrido (excluindo tabelas):** ~1.850
- **Números extraídos (campo 4):** 15
- **Tabelas relevantes reproduzidas/condensadas (campo 5):** 5
- **Números frágeis identificados (campo 9):** 5
- **Itens "o que o resumo não conta" (campo 7):** 7
- **Lacunas declaradas (campo 8):** 8
- **Citações-âncora (campo 10):** 3
- **Fontes indexadas (campo 11):** 30
- **Entradas livro-razão (campo 12):** 20

### Segunda leitura — conferência de 10 números sorteados
| # | Número (campo 4) | Valor na ficha | Valor no relatório | Conferência |
|---|------------------|----------------|-------------------|-------------|
| 1 | P13-N01 (vigência NR-1) | 26/05/2026 | 26/05/2026 (§1, §6.1/T1) | ✓ OK |
| 2 | P13-N02 (afastamentos 2025) | 546.254 | 546.254 (§1, §8.2, §12.3) | ✓ OK |
| 3 | P13-N04 (subitens suspensos) | 5 subitens | 5 subitens listados (§1, §2.1, §7.2/T2) | ✓ OK |
| 4 | P13-N05 (13 fatores Guia MTE) | 13 fatores | 13 fatores enumerados (§4.1/T1) | ✓ OK |
| 5 | P13-N06 (revisão PGR 2/3 anos) | 2 (3 c/ SST) | 2 anos / 3 anos c/ certif. (§4.4) | ✓ OK |
| 6 | P13-N07 (guarda inventário 20 anos) | 20 anos | 20 anos (§5.2/T2, 1.5.7.3.3.1) | ✓ OK |
| 7 | P13-N09 (multas Segurança faixa) | R$ 693,11–6.935,56 | R$ 693,11 a R$ 6.935,56 (§7.2) | ✓ OK |
| 8 | P13-N11 (CATs 2025) | 806.011 | 806.011 (§12.3) | ✓ OK |
| 9 | P13-N14 (corte mínimo HSE n≥10) | 10 respondentes | 10 respondentes (§10.2) | ✓ OK |
| 10 | P13-N16 (prazo Tomada Subsídios) | 02/12/2026 | 02/12/2026 (§1, §6.1/T1, §13/T1) | ✓ OK |

**Resultado da segunda leitura:** 10/10 números conferidos sem erro. Ficha validada para gravação.

---

**Caminho gravado:** `Pesquisas Temporárias/_Pipeline/Fichas/Pesquisa 13 — Ficha de Extração.md`  
**Arquivo lido:** `Pesquisas Temporárias/Pesquisa 13 — NR-1 e saúde mental ocupacional.md`  
**Extensão em palavras de texto corrido:** 18.319  
**Números extraídos:** 15 (campo 4) + 20 (bloco livro-razão)  
**Números frágeis:** 5 (P13-N17 a P13-N19 + concessões 1º sem 2026 + 25% Mente em Foco)  
**Lacunas:** 8 (desfecho ADPFs, Documento Técnico SIT, ferramenta AEP ≤9, estatísticas autuações, Q&A Perguntas 11–14, NT 45/2026 PDF, decreto Lei 14.831, k-anonimato obrigatório)  
**Conferência 10 números:** 10/10 OK — ficha validada.