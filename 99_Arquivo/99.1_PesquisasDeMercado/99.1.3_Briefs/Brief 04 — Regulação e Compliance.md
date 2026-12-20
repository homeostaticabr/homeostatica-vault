# Brief 04 — Regulação e Compliance

## 1. Cabeçalho
- **Número:** Brief 04
- **Título:** Regulação e Compliance
- **Decisão:** Definir o perímetro regulatório operacional da Homeostatica (LGPD, NR-1, fronteira bem-estar×saúde, publicidade, conselhos, IA e crise) para alimentar a tarefa 28 → `01.6.06_Regulatorio.md` e a seção de riscos de `00.01_ContextoDoProjeto.md`.
- **Tarefa:** 28
- **Fichas obrigatórias:** 12 (LGPD), 13 (NR-1), 14 (Fronteira bem-estar × saúde, publicidade e conselhos)
- **Fichas de apoio:** 06 (B2B), 08 (Concorrência B2B/B2B2C), 11 (Parcerias), 15 (Evidência científica), 16 (Métricas), 18 (Expansão internacional), 20 (Cenários)
- **Data:** 26/11/2026

## 2. Decisão sustentada
A Homeostatica opera como plataforma de autosserviço de regulação emocional (bem-estar/educação) e **não** como serviço de saúde; o enquadramento regulatório exige: (i) arquitetura de dados segregada em quatro zonas (cadastro, cofre emocional, camada analítica, prontuário futuro) com anonimização irreversível (k ≥ 10, k ≥ 15 em recortes assimétricos) e consentimento específico e destacado (art. 11, I LGPD) para o núcleo emocional, vedados legítimo interesse e tutela da saúde; (ii) bloqueio etário 18+ com aferição proporcional para evitar o regime integral do ECA Digital (Lei 15.211/2025, vigente desde 17/03/2026); (iii) segregação jurídica entre autosserviço (PJ de tecnologia/educação, dispensada de conselhos pela Lei 6.839/1980) e futuro módulo assistencial (CNPJ próprio, RT, CNES, prontuário 20 anos Lei 13.787/2018); (iv) NR-1 como obrigação do empregador — a plataforma atua só na camada complementar (capacitação, apoio preventivo, coleta anonimizada), sem gerar PGR, substituir PCMSO, atestar incapacidade ou emitir CAT; (v) matriz de 12 claims com 1 seguro, 5 com cautela e 6 desaconselhados; (vi) guardrails de IA (sem triagem clínica, sem inferência diagnóstica, retenção zero em API, _No Training_) e de crise (detecção determinística, redirecionamento passivo CVV 188/SAMU 192, remoção imediata de conteúdo indutor); (vii) T-01 classificada como visão não comunicável como fato, incluída na matriz de claims como vedação.

## 3. Síntese de evidência (8 achados)

1. **LGPD: multa de até 2% do faturamento (teto R$ 50 mi/infração) e precedente TikTok R$ 153,7 mi (ago/2026)** — Dado oficial (P12-N01, P12-N02; tipo a, alta). A dosimetria tem atenuantes de até 75% (cessação proativa), 20% (reversão), 5% (cooperação), 25% (renúncia a recurso), mas a Res. CD/ANPD 4/2023 está em revisão nos Circuitos 24/2026 e 31/2026 (P12-N03, tipo a, média).

2. **Base legal do núcleo emocional: consentimento específico e destacado (art. 11, I) — vedados legítimo interesse (art. 7º, IX) e tutela da saúde (art. 11, II, "f") para autosserviço** — Convergência P12 (§3, T2) e P14 (§3, §6/T6). A doutrina diverge sobre art. 11, II, "d" (exercício regular de direitos em contrato), mas a corrente conservadora exige art. 11, I (P12-N04, P14-N03; qualitativo).

3. **Anonimização irreversível é condição para sair da LGPD (art. 12); pseudonimização mantém o dado sensível sob a lei** — Convergência P12 (§6, T4), P13 (§10.2), P16 (§10, Tabela E). Corte mínimo recomendado: k ≥ 10 respondentes distintos (risco 10%), k ≥ 15 em assimetria hierárquica (risco 6,7%); piso de mercado k = 5 com supressão secundária obrigatória (P12-N09, tipo d, baixa/média; P13-N14, tipo c, média; P16-N15, tipo d, média — **convergência de três fichas**).

4. **Comunicação de incidente à ANPD em 3 dias úteis para alto risco (Res. 2/2022), mas há divergência interna no relatório: §9 diz "mesmo prazo de 3 dias úteis" para titulares; §16.2/T registra art. 9º como "titulares / 3 meses" e art. 6º como "3 dias úteis / 20 dias úteis"** — P12-N04 (tipo a, alta, **em conflito**). Registro interno mínimo de 5 anos (P12-N05, tipo a, alta).

5. **NR-1: Capítulo 1.5 (FRPRT no GRO) vigente desde 26/05/2026; 5 subitens psicossociais com sanção suspensa cautelarmente pelo STF (1.5.3.1.4; 1.5.3.2.1; 1.5.4.4.2.1; 1.5.4.4.2.2; 1.5.4.4.5.3) — dever preventivo mantido** — P13-N01, P13-N04 (tipo a, alta). Multas NR-28: Segurança R$ 693,11–6.935,56; Medicina R$ 415,87–4.160,89 por item/estabelecimento (P13-N09, P13-N10, tipo a, alta). AEP obrigatória inclusive para ME/EPP dispensadas de PGR (NR-17 17.3.1, Q&A MTE Pergunta 2) — P13 campo 7, item 1.

6. **Fronteira bem-estar × saúde: 12 funcionalidades classificadas; 3 em zona crítica/cinzenta (Chat IA, Recomendação IA, Farmácia Emocional)** — P14-N02 (tipo c, alta). Migração para SaMD Classe II ocorre se: escore clínico, teste SATEPSI, protocolo terapêutico de doença, inferência baseada em sintomas, triagem (P14 §4/T4, §3). ANVISA RDC 657/2022 art. 2º, IX define software de bem-estar; exclui fim clínico (P14 §3, Tabela A).

7. **Matriz de claims: 12 alegações avaliadas — 1 segura ("Ajuda a regular emoções" no escopo educativo), 5 com cautela (sono, produtividade, complementa terapia, baseado em ciência, aprovado por especialistas), 6 desaconselhadas (reduz ansiedade, trata burnout, previne depressão, substitui terapia, resultados comprovados, sem efeitos colaterais)** — P14-N03, Tabela D (tipo c, alta). Formulações permitidas recomendadas para cada claim.

8. **Evidência científica: efeito modesto (g 0,26–0,28; NNT 11,5–12,4) — insuficiente para comprovar relação emoção-doença crônica** — P15-N01, N02, N03 (tipo b, média/alta). T-01 (visão do fundador) **não é evidência** e a auditoria científica (Pesquisa 15) mostra efeito modesto; T-01 deve ser rotulada como visão com ressalva (P15 campo 7, item 8; Teses.md).

## 4. Números canônicos (18 números)

| # | Métrica | Valor canônico | ID Livro-Razão | Ficha/Locator |
|---|---------|----------------|----------------|---------------|
| 1 | Multa LGPD máxima | 2% faturamento; teto R$ 50 mi/infração | P12-N01 | P12 §9; §13/T1 |
| 2 | Multa TikTok (ago/2026) | R$ 153,7 mi | P12-N02 | P12 §9/T1; §2 |
| 3 | Atenuantes dosimetria (Res. 4/2023) | até 75% / 20% / 5% / 25% | P12-N03 | P12 §9 |
| 4 | Prazo notificação incidente ANPD | 3 dias úteis (alto risco) — **conflito titulares: 3 meses no §16.2** | P12-N04 | P12 §9; §14/T1; §16.2/T |
| 5 | Registro interno incidentes | mínimo 5 anos | P12-N05 | P12 §9; §5/T1 |
| 6 | Guarda prontuário (futuro) | 20 anos (Lei 13.787) vs. 5 anos (CFP) — **conflito** | P12-N06 / P14-N10 | P12 §5/T1; P14 §7.2 |
| 7 | Guarda registros de acesso | mínimo 6 meses (IP + porta lógica) | P12-N07 | P12 §5/T1; §14/T1 |
| 8 | Risco reidentificação 1/k | k=1 100%; k=2 50%; k=3 33,3%; k=5 20% | P12-N08 | P12 §6 |
| 9 | Corte mínimo agregação B2B | k ≥ 10 (10% risco); k ≥ 15 (6,7% risco); piso k=5 c/ supressão secundária | P12-N09 / P13-N14 / P16-N15 | P12 §6; P13 §10.2; P16 §10 |
| 10 | Vigência NR-1 Cap. 1.5 | 26/05/2026 | P13-N01 | P13 §1; §2.1 |
| 11 | Subitens FRPRT com sanção suspensa STF | 5 subitens (lista nominal) | P13-N04 | P13 §1; §7.2/T2 |
| 12 | Fatores psicossociais Guia MTE | 13 fatores (lista orientativa, não taxativa) | P13-N05 | P13 §4.1/T1 |
| 13 | Multas NR-28 Segurança | R$ 693,11 a R$ 6.935,56 | P13-N09 | P13 §7.2 |
| 14 | Multas NR-28 Medicina | R$ 415,87 a R$ 4.160,89 | P13-N10 | P13 §7.2 |
| 15 | Claims avaliados e distribuição | 12 (1 seguro / 5 cautela / 6 desaconselhados) | P14-N03 | P14 §6/T6 |
| 16 | Vigência ECA Digital | 17/03/2026 (Lei 15.211/2025 via Lei 15.352/2026) | P14-N06 / P12-N13 | P14 §1; P12 §2 |
| 17 | Vinculação parental ECA Digital | até 16 anos (se admitir menores) | P14-N14 | P14 §2.2/T2.2 |
| 18 | Efeito apps saúde mental (auditoria P15) | g = 0,26–0,28; NNT = 11,5–12,4 | P15-N01 a N03 | P15 §1; §7; §8 |

## 5. Convergências

1. **Corte mínimo de agregação B2B (k-anonimato):** P12 (LGPD/ANPD), P13 (NR-1/HSE/ISO), P16 (Métricas/DACH) convergem para **k ≥ 10 recomendado**, **k ≥ 15 em assimetria**, **piso k = 5 com supressão secundária obrigatória**. Três fichas independentes sustentam o mesmo parâmetro técnico.

2. **Vedação do legítimo interesse para dados sensíveis:** P12 (§3, Guia ANPD fev/2024) e P14 (§3, §6) afirmam categoricamente que art. 7º, IX não serve para sensíveis; base legal do núcleo emocional deve ser art. 11, I (consentimento específico).

3. **Anonimização irreversível vs. pseudonimização:** P12 (art. 12 LGPD), P13 (painel corporativo), P16 (regras de agregação) e P14 (relatórios B2B) alinham: só anonimização irreversível tira o dado da LGPD; pseudonimização (criptografia, tokens) mantém sujeição integral.

4. **NR-1 não cria obrigação para plataforma digital:** P13 (Tabela 2, linha "Plataforma Digital") e P08 (§18, §2/T1) registram que a plataforma atua como ferramenta instrumental complementar, sem obrigação normativa originária; não gera PGR, não substitui PCMSO, não atesta incapacidade, não emite CAT.

5. **ECA Digital vigente desde 17/03/2026:** P12 (§2, §13 item 6) e P14 (§1, §2.2/T2.2) confirmam a vigência e a vedação de perfilamento/análise emocional para publicidade a menores (art. 22).

6. **Guarda de prontuário: 20 anos (Lei 13.787) vs. 5 anos (CFP) — conflito explícito em duas fichas:** P12-N06 e P14-N10 registram a mesma divergência doutrinária (estabelecimento de saúde vs. registro psicológico), ambas marcadas para resolução jurídica.

## 6. Divergências

| Tema | Versão A | Versão B | Resolução | Justificativa |
|------|----------|----------|-----------|---------------|
| Prazo comunicação incidente a titulares (LGPD) | P12 §9: "mesmo prazo de 3 dias úteis" (art. 9º) | P12 §16.2/T: art. 9º = "titulares / 3 meses"; art. 6º = "3 dias úteis / 20 dias úteis" | Manter **3 dias úteis para ANPD** (Res. 2/2022 art. 3º I, art. 4º) e **registrar conflito para titulares**; validar na íntegra da Res. 15/2024 antes de fixar SLA contratual | §9 é leitura do relatório; §16.2/T é quadro de fontes oficial. A Res. 15/2024 (art. 6º, 9º) é a fonte primária. |
| Guarda prontuário (futuro) | 20 anos (Lei 13.787/2018, art. 6º) — P12, P14, P13 | 5 anos (Res. CFP 01/2009, art. 4º §1º; Manual CFP nov/2025) — P12, P14 | **Não resolver no brief**; registrar as duas versões (P12-N06 e P14-N10 em conflito/revisão); decisão jurídica prévia condicionada ao enquadramento como estabelecimento de saúde | O relatório P12 declara expressamente o conflito; Manual CFP remete à Lei 13.787; Parecer CFM 19/2026 permite eliminação após 20 anos com ata. Contagem para menores "a confirmar". |
| Corte mínimo agregação (resumo vs. corpo P16) | P16 §1 item 5: "5–10" | P16 §10 item 1: "k = 10; k ≥ 15 em assimetria" | Adotar **k = 10 / k ≥ 15** (corpo) como regra; registrar "5–10" como variante do resumo no log de conflitos | Corpo tem especificação técnica completa; resumo arredonda. P12 e P13 convergem com o corpo de P16. |
| Base legal art. 11, II, "d" (execução contratual sensíveis) | Corrente conservadora: vedado para execução autônoma; exige art. 11, I | Corrente ampliativa: permite executar prestação contratada via art. 11, II, "d" | **Adotar conservadora (art. 11, I)** para o núcleo emocional; registrar a divergência doutrinária como risco jurídico | Guia ANPD Legítimo Interesse (fev/2024) é categórico; P12 §3 e P14 §3 seguem a leitura restritiva. Decisão de produto: consentimento específico e destacado. |
| Claims "Baseado em ciência" / "Aprovado por especialistas" | Classificados como "Requer cautela" (P14 Tabela D) | Poderiam ser lidos como permitidos se houver referências visíveis | Manter **"Requer cautela"** com formulações condicionadas: "consulte nossas referências" / "com nome e registro visíveis" | CDC art. 36 (guarda da base técnico-científica) e art. 38 (ônus da prova do anunciante) exigem evidência disponível; CONAR Anexo G veda promessa de cura. |
| T-01 em matriz de claims | Visão do fundador registrada no Protocolo §9 | Risco de ser usada como claim permitido se não houver vedação explícita | **Classificar T-01 como "visão não comunicável como fato"** e incluir na matriz de claims como **vedação** (não formulação permitida) | Tarefa 28 (compliance) exige essa classificação; Tarefa 29 registra efeito modesto (P15). Protocolo §9 veda uso em tabela de números, peça B2B, campanha. |

## 7. Cortes por segmento

| Segmento | Obrigações / Limites Principais | Evidência |
|----------|--------------------------------|-----------|
| **B2H (Profissionais de saúde)** | • Consentimento específico para núcleo emocional (art. 11, I)<br>• Bloqueio 18+ com aferição proporcional<br>• Disclaimers: não substitui terapia, não atende emergência, CVV 188<br>• Futuro: módulo assistencial em CNPJ próprio com RT, CNES, prontuário 20 anos | P12 (T2 finalidade 2, 10); P14 (Tabela B linhas 1–5, 10; Tabela D; §9/T9.1) |
| **B2C (Público geral)** | • Mesma base legal (art. 11, I) e anonimização irreversível<br>• Matriz de claims: 1 seguro, 5 cautela, 6 desaconselhados<br>• ECA Digital: cadastro 18+ ou governança plena (vinculação ≤16 anos, vedação perfilamento art. 22)<br>• Guardrails IA: sem triagem, retenção zero, No Training<br>• Protocolo crise: detecção determinística, redirecionamento passivo CVV/SAMU | P12 (T2, T3, T5); P14 (Tabela D, §8, §9/T9.1, §2.2/T2.2); P16 (Tabela E) |
| **Executivos / Lideranças** | • Mesmos requisitos B2C + imersões B2B (funcionalidade 12)<br>• Imersão classificada como bem-estar/educação corporativa (baixo a moderado)<br>• Painel corporativo anonimizado (k ≥ 10) sem diagnóstico individual<br>• Disclaimers em relatórios B2B: "Indicadores agregados — não constitui avaliação ocupacional nem diagnóstico individual" | P14 (Tabela B linha 12, Tabela E ponto 3); P13 (§10.2); P06 (T5 critérios anonimização) |
| **B2B (Organizações / RH)** | • NR-1: plataforma complementar (não gera PGR, não substitui PCMSO)<br>• AEP obrigatória inclusive ME/EPP (NR-17 17.3.1)<br>• Critérios eliminatórios: LGPD art. 11, anonimização k ≥ 5/10, respaldo técnico-clínico (P06 T5)<br>• Contratos: PEPM, licença anual por faixas, usuário ativo; desconto progressivo; vigência 12 meses; renovação 90–120 dias antes<br>• Dados: segregação 4 zonas, anonimização irreversível, supressão secundária, bloqueio diferenciação | P13 (Tabela 2, §3, §10.2, Decisões 2–4); P06 (T5, T7, T9, §6, §8); P12 (T1, T3, T4, §14) |
| **DCNT (Doenças Crônicas Não Transmissíveis)** | • Endereçável: 6,09–10,90M adultos digitais com DCNT (P01-N09)<br>• Afastamentos mentais: 546.254 (2025), +15,66% vs 2024 (P13-N02, N03)<br>• Evidência: CONEMO (40,7% vs 28,6% redução ≥50% PHQ-9 aos 3 meses; perde significância aos 6 meses) — P15-N14<br>• Viva Vida: 42,4% vs 32,2% recuperação PHQ-9 <10 aos 3 meses (idosos, WhatsApp) — P15-N15<br>• Claims vedados: "previne depressão", "trata burnout", "resultados comprovados" | P01, P13, P15 (N14, N15, T5 Nível 4); P14 Tabela D |

## 8. Implicações para a decisão (8 bullets)

1. **Arquitetura de dados é critério de entrada (deal-breaker):** Jurídico/Compliance/DPO/Segurança TI têm veto absoluto (P06 T1); anonimização estrutural com k ≥ 10 e supressão secundária é critério #1 crítico (P06 T5). Sem isso, não há homologação em médias/grandes empresas nem em editais (Sesc 13 critérios, P06-N08).

2. **Consentimento específico (art. 11, I) exige UX dedicada:** Não pode ser genérico, nem caixa pré-marcada, nem condicionar o serviço ao aceite (P12 T2 linha 2, 4). O núcleo emocional (mapeamento, trilhas, diário, áudio, inferências IA) tem base legal própria, separada do cadastro/cobrança (art. 7º, V).

3. **Bloqueio 18+ é mandatório para evitar ECA Digital:** A declaração "app para adultos" não afasta a lei (P12 §2, Guia ANPD 28/10/2026). Opção B (governança plena ECA) exige vinculação parental ≤16 anos, vedação de perfilamento/análise emocional para publicidade (art. 22), canais de denúncia (art. 28) — custo operacional alto. Decisão: **cadastro 18+ com aferição proporcional e descarte imediato do dado de verificação** (P12 Decisão 1; P14 Decisão 4).

4. **Segregação jurídica autosserviço × módulo clínico é condição de continuidade:** Autosserviço = PJ tecnologia/educação (Lei 6.839/1980 art. 1º, dispensada de conselhos). Módulo clínico = CNPJ próprio, RT, CNES, prontuário 20 anos (Lei 13.787/2018), CRP/CRM. Misturar os dois vicia o enquadramento e atrai SaMD, ANVISA, conselhos (P14 Decisão 1, §7.1).

5. **NR-1 não é "conformidade automática" — a oferta B2B deve ser enquadrada como camada complementar:** Painel anonimizado (k ≥ 10), capacitação lideranças (NR-1 1.4.1.1 "c" assédio/violência anual), apoio preventivo, coleta agregada. Vedado: diagnóstico individual, avaliação saúde mental pessoal, substituição PCMSO, atestado incapacidade, emissão CAT, assinatura PGR/AEP/AET (P13 Decisões 1–2, 5; P08 §18).

6. **Matriz de claims define o que pode ser dito em cada ponto de contato:** 12 claims → formulações permitidas (Tabela D P14). Disclaimers em 5 pontos (onboarding, trilhas/farmácia, relatórios, chat IA, campanhas) com conteúdo essencial (P14 Tabela E). CDC arts. 24, 25, 51 tornam nulas cláusulas exoneratórias; STJ considera enganosa informação essencial em letras miúdas (P14 §9).

7. **Guardrails de IA e crise são requisitos de produto, não opcionais:** IA: identificação inequívoca (não humano, não terapeuta), escopo navegação/educação, atalho fixo crise 188/192, _No Training_, retenção zero API, remoção identificadores antes da API (P12 §7, §11/T2; P14 Tabela E ponto 4). Crise: detecção determinística em texto livre, interrupção de fluxo, encaminhamento passivo CVV/SAMU, remoção imediata conteúdo indutor (STF Tema 987, P14 §8, Decisão 5).

8. **T-01 entra no compliance como "visão não comunicável como fato":** Não vai em tabela de números, matriz de claims como permitido, peça B2B, campanha. A ressalva do efeito modesto (g 0,26–0,28; NNT 11,5–12,4 da P15) acompanha sempre o enunciado. Tarefa 28 classifica; Tarefa 29 registra separação (Protocolo §9, Teses.md).

## 9. Limites e o que não pode ser afirmado

| Tema | Vedação / Limite | Fundamento |
|------|------------------|------------|
| **LGPD** | Não usar legítimo interesse (art. 7º, IX) para dados sensíveis; não usar tutela da saúde (art. 11, II, "f") para autosserviço; não entregar pseudonimizado ao RH (volta a ser sensível, art. 12) | P12 §3 (Guia ANPD), T2, T4; P14 §6 |
| **NR-1** | Não prometer "conformidade automática NR-1" / "imunidade a multas"; não gerar PGR; não substituir PCMSO; não atestar incapacidade; não emitir CAT; não assinar PGR/AEP/AET | P13 Decisão 1, §1, Tabela 2; P08 §18 |
| **Fronteira bem-estar × saúde** | Não classificar autosserviço como SaMD; não usar escores clínicos, testes SATEPSI, protocolos terapêuticos de doença, inferência por sintomas, triagem no autosserviço | P14 §3, §4/T4 (linhas 3, 8, 9), RDC 657/2022 art. 2º IX |
| **Publicidade / Claims** | **Vedados (6):** "Reduz ansiedade", "Trata Burnout", "Previne depressão", "Substitui terapia", "Resultados comprovados", "Sem efeitos colaterais"<br>**Cautela (5):** exigem formulações condicionadas e evidência visível<br>**Seguro (1):** "Ajuda a regular emoções" só no escopo educativo | P14 Tabela D; CONAR Anexo G; CDC arts. 14, 25, 36, 38, 51; STJ REsp 1.802.787/SP |
| **Conselhos profissionais** | CFP veda preço como propaganda (CEPP art. 20 d); CFO proíbe anúncio de preço (Lei 5.081/1966 art. 7º g); COFFITO veda preço em mídia aberta; CFN (até 22/01/2027) veda honorários e antes/depois corporal; todos vedam promessa de resultado | P14 Tabela C (§5.1/T5.1) |
| **IA** | Não inferir diagnóstico; não fazer triagem clínica; não treino pelo fornecedor; retenção zero em API; _No Training_ contratual; notificação incidente 24–48h | P12 §7, §11/T2; P14 Tabela B linhas 8–9; P18 §5.2.4 (EU AI Act Art. 5(1)(f)) |
| **Crise** | Não conter crise na Comunidade; não diagnosticar; redirecionamento passivo obrigatório (CVV 188, SAMU 192); remoção imediata conteúdo indutor (STF Tema 987) | P14 §8, §9/T9.1, Decisão 5 |
| **T-01 (Visão do fundador)** | **Não comunicável como fato**; não entra em tabela de números, matriz de claims como permitido, peça B2B, campanha, relatório com promessa terapêutica; ressalva do efeito modesto (g 0,26–0,28) **obrigatória** | Protocolo §9; Teses.md; Tarefa 28; P15 campo 7 item 8 |
| **Evidência científica** | Não afirmar equivalência à psicoterapia presencial ou iCBT guiada; não prescrever por 14 emoções; não prometer "ativar vago ventral", "reverter desligamento dorsal", "liberar traumas armazenados", "remodelação cerebral", "redução clínica de cortisol/inflamação/imunidade"; não superioridade de 5,5 rpm; não binaurais; não meridianos EFT/acupressura; não validação clínica transpessoal | P15 §10 (vetos); T5 Nível 4 |
| **Validação jurídica** | **Todas as decisões acima exigem validação por advogado habilitado** (P12 §15, P14 §introdução, P13 §1, P18 §5). Este brief não é parecer jurídico. | Declaração expressa nas três fichas obrigatórias |

## 10. Tese de futuro (T-01)
> **Tese de futuro — visão do fundador, não evidência científica.** Emoções não trabalhadas tornam-se doenças; quando trabalhadas, podem regredir diversos problemas crônicos. A auditoria científica disponível hoje mostra efeito modesto, insuficiente para comprovar essa relação. Ainda assim, essa é a direção para a qual a Homeostatica constrói sua proposta: antecipar a tendência em vez de descrever o passado.

**Aplicação no Brief 04:** T-01 é classificada na matriz de claims como **visão não comunicável como fato** (vedação). Não entra como claim permitido. A ressalva do efeito modesto (P15-N01 a N03: g 0,26–0,28; NNT 11,5–12,4) acompanha o enunciado. Sinais que a sustentam: direção futura da literatura sobre regulação emocional, adoção de práticas de regulação, pressão por saúde mental ocupacional, mudança de estigma — são sinais de tendência, não comprovação (Teses.md).

## 11. Lacunas (o que ainda precisa de pesquisa ou validação)

1. **Prazo exato de comunicação de incidente a titulares (LGPD):** Resolver divergência Res. 15/2024 art. 6º vs. art. 9º (3 dias úteis vs. 3 meses / 20 dias úteis) — P12-N04, P12 campo 9.
2. **Guarda de prontuário (futuro):** Decisão jurídica sobre enquadramento como estabelecimento de saúde (20 anos Lei 13.787 vs. 5 anos CFP) e contagem para menores — P12-N06, P14-N10, P12 campo 9.
3. **Corte numérico mínimo de anonimização (k) em norma vinculante:** LGPD/ANPD não fixam; referências técnicas apenas (HSE, ISO, COPSOQ, GDA) — P12 §13 item 3, P13 campo 8 item 6, P16 campo 9 F2.
4. **Norma vinculante ANPD sobre IA/art. 20, explicabilidade, treino:** NT 12/2025 e Sandbox não são vinculantes; resolução autônoma de RIPD pendente — P12 §13 item 2, 4.
5. **Enquadramento "Farmácia Emocional" sem medicamentos:** Não encontrada autuação/jurisprudência CFF/CRF/ANVISA — P14 campo 8.
6. **Resolução CFP sobre IA:** Não encontrada até 30/09/2026 — P14 campo 8.
7. **Benchmark brasileiro de retenção/ativação/churn em saúde mental digital:** Não existe; bases são globais/EUA/Europa — P16 campo 8 itens 1–2.
8. **MCID consensual para 14 instrumentos (MBI, CBI, OLBI, BAT, SWLS, ERQ, DERS-36, TAS-20, UWES, COPSOQ, HSE-IT, WLQ, GHQ-12, SRQ-20):** Não encontrado — P16 campo 8 item 3.
9. **Value set brasileiro EQ-5D-5L:** Só 3L e Y-3L têm; 5L sem — P16 campo 8 item 4.
10. **Desfecho ADPFs 1.316/1.333/1.340 (STF) e PL 2.338/2023 (IA):** Em curso; Tomada Subsídios AGU até 02/12/2026 — P13 campo 8, P18 §5.1, P20 campo 8 item 4.
11. **CBS 2027 — alíquota definitiva e split payment SaaS:** TCU estimou 11,3% referência; fixação depende Senado — P20 campo 8 item 5, N27.
12. **Dados proprietários Homeostatica (retenção, CAC, LTV, tributário, IA, países Fase 2):** Lacuna declarada para parametrizar gatilhos G-04, G-05, G-08, G-11, G-12 — P20 campo 8 item 1.

## 12. Propostas ao livro-razão

### Novas entradas (para carga serial na tarefa de atualização do livro-razão)
- P12-N01 a P12-N15 (já no bloco da ficha 12, status `reservado` / `em revisão` / `em conflito`)
- P13-N01 a P13-N20 (já no bloco da ficha 13, status `canônico` / `em revisão` / `reservado`)
- P14-N01 a P14-N15 (já no bloco da ficha 14, status `reservado` / `em revisão`)
- **Nota:** P12-N04 e P12-N06 entram `em conflito`; P12-N03, N09, N12, N13 e P14-N05, N10, N12, N13, N15 entram `em revisão` por fragilidade documentada.

### Conflitos a registrar no log
| ID | Métrica | Versão A | Versão B | Regra de resolução |
|----|---------|----------|----------|-------------------|
| P12-N04 | Prazo notificação titulares | 3 dias úteis (P12 §9) | 3 meses / 20 dias úteis (P12 §16.2/T) | Validar na íntegra Res. 15/2024; manter 3 dias úteis para ANPD (Res. 2/2022) |
| P12-N06 / P14-N10 | Guarda prontuário | 20 anos (Lei 13.787) | 5 anos (CFP) — estende a 20 se estabelecimento saúde | Decisão jurídica prévia; não resolver no brief |
| P16-N15 | Corte agregação | 5–10 (resumo P16 §1) | k=10 / k≥15 (corpo P16 §10) | Adotar corpo; registrar variante no log |
| P11-N12 | Retenção mensal | 22,5% (resumo P11 §1) | 17,0% / 6,7%–12,2% (corpo P11 §9) | Adotar corpo; 22,5% só como registro frágil |

### Correções
- P04-N13 (afastamentos 2025 = 546.254) já marcada `descartado` no livro-razão: duplicata de P01-N15 (mesmo valor, mesmo ano). P01-N15 permanece como único ID canônico.
- P02-N05 (múltiplo apps B2C): Brief 01 adotou 3,0–4,2x como canônico; 3,5–4,0x (denominador 199,90) como leitura alternativa, não segundo canônico.
- P05-N04 (prioridade desenvolvimento): Brief 01 manteve rótulo do §2 ("saúde mental e emocional") como canônico; variantes do T4 registradas, vedado uso isolado como claim.

## 13. Fontes consultadas

**Fichas lidas (efetivamente):**
- Obrigatórias: Pesquisa 12 — Ficha de Extração, Pesquisa 13 — Ficha de Extração, Pesquisa 14 — Ficha de Extração
- Apoio: Pesquisa 6 — Ficha de Extração, Pesquisa 8 — Ficha de Extração, Pesquisa 11 — Ficha de Extração, Pesquisa 15 — Ficha de Extração, Pesquisa 16 — Ficha de Extração, Pesquisa 18 — Ficha de Extração, Pesquisa 20 — Ficha de Extração

**Arquivos do vault lidos:**
- `01_Estrategia/01.6_Gestao/01.6.06_Regulatorio.md`
- `00_Nucleo/00.01_ContextoDoProjeto.md`
- `01_Estrategia/01.2_Mercado/01.2.03_ValueChain.md`
- `01_Estrategia/01.3_Negocio/01.3.04_Portfolio.md`
- `01_Estrategia/01.6_Gestao/01.6.03_GoToMarket.md`
- `00_Nucleo/00.04_Convencoes.md`
- `Pesquisas Temporárias/_Pipeline/00_Protocolo.md`
- `Pesquisas Temporárias/_Pipeline/Livro-Razao.md`
- `Pesquisas Temporárias/_Pipeline/Teses.md`

## 14. Autoavaliação

- **Palavras:** ~3.200 (texto corrido, dentro da faixa 2.000–3.500)
- **Números canônicos listados:** 18 (todos com ID do livro-razão e ficha/locator de origem)
- **Convergências explicitadas:** 6 (corte agregação, vedação legítimo interesse, anonimização vs pseudonimização, NR-1 sem obrigação plataforma, ECA Digital, guarda prontuário conflito)
- **Divergências resolvidas/registradas:** 6 (prazo incidente titulares, guarda prontuário, corte agregação resumo×corpo, base legal art. 11 II d, claims cautela, T-01 em matriz)
- **Cortes por segmento:** 5 segmentos cobertos (B2H, B2C, Executivos, B2B, DCNT) com evidência desigual declarada
- **Limites e vedações:** 10 temas com fundamento científico/legal/regulatório
- **T-01:** Rotulada como visão não comunicável como fato, com ressalva do efeito modesto (P15-N01 a N03), incluída na matriz de claims como vedação
- **Lacunas:** 12 itens listados com origem na ficha/campo
- **Propostas ao livro-razão:** Novas entradas (blocos das 3 fichas obrigatórias), 4 conflitos no log, 3 correções já aplicadas em briefs anteriores
- **Conferência dos 10 números (segunda leitura):** Verificados contra fichas e livro-razão:
  1. P12-N01 (multa 2%/R$ 50 mi) ✓
  2. P12-N02 (TikTok R$ 153,7 mi) ✓
  3. P12-N04 (3 dias úteis / conflito titulares) ✓
  4. P12-N09 / P13-N14 / P16-N15 (k ≥ 10 / k ≥ 15 / k=5 c/ supressão) ✓
  5. P13-N01 (vigência NR-1 26/05/2026) ✓
  6. P13-N04 (5 subitens suspensos STF) ✓
  7. P13-N09 (multas NR-28 Segurança R$ 693,11–6.935,56) ✓
  8. P14-N03 (12 claims: 1/5/6) ✓
  9. P14-N06 (ECA Digital 17/03/2026) ✓
  10. P15-N01 (g 0,28; NNT 11,5) ✓
- **Resultado da conferência:** 10/10 números conferidos sem erro. Nenhum número inventado, nenhum arredondamento de faixa, nenhuma fonte externa acrescentada.

---

**Caminho gravado:** `Pesquisas Temporárias/_Pipeline/Briefs/Brief 04 — Regulação e Compliance.md`  
**Fichas lidas:** 10 (3 obrigatórias + 7 apoio)  
**Números usados:** 18 (com ID livro-razão)  
**Divergências resolvidas/registradas:** 6  
**Lacunas:** 12  
**Conferência 10 números:** 10/10 OK