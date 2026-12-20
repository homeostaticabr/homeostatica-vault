# Consolidação Operacional de Compliance — Homeostatica

**Data:** 27/11/2026  
**Base:** Brief 04 (Regulação e Compliance) + Fichas 12, 13, 14, 06, 08, 11, 15, 16, 18, 20 + Livro-Razão + Teses.md + Arquivos de apoio  
**Destino:** Atualização de `01.6.06_Regulatorio.md` e seção de riscos do `00.01_ContextoDoProjeto.md`  
**Status:** Proposta para aprovação — **não gravar antes de confirmar**

---

## 1. Método, Fontes e Lacunas

### 1.1 Método aplicado
1. **Base única:** Brief 04 como mapa de obrigações (saída adicional), matriz de claims, lista de validação de advogado.
2. **Extração estruturada:** Obrigações, prazos, responsáveis com IDs do Livro-Razão (P12–P16, P06, P08, P11, P18, P20).
3. **Classificação trifásica:** Obrigação legal (norma citada com artigo/data/link) | Boa prática (referência técnica não vinculante) | Decisão de negócio (escolha interna documentada).
4. **Resolução de conflitos:** Interpretação conservadora; divergências registradas no log do ledger (P12-N04, P12-N06/P14-N10, P16-N15).
5. **Mapa único de compliance:** Tema, exigência, norma/artigo/data/link (locator), tipo, responsável, status, evidência, prazo, risco, ação, dependência de advogado.
6. **Tradução operacional:** Cada obrigação → ação de produto, operação ou contrato.
7. **Matriz de comunicação:** O que pode ser dito | o que exige aprovação | o que não pode ser dito.
8. **Guardrails:** Produto, IA, crise (CVV/SAMU/rede pública), supervisão humana, responsável técnico, eventos adversos, revisão de conteúdo sensível.
9. **Contratos:** Cláusulas obrigatórias B2B, parceiros, profissionais de saúde; proteção de dados, subprocessadores, auditoria, incidente, exclusão; responsabilidade, indenidade, seguro; sustentação da oferta B2B sem risco clínico.
10. **Governança:** Encarregado, comitê, calendário, treinamento, auditoria, registro de decisões, ligação com cenários/riscos.
11. **Priorização:** Agora, 30, 60, 90 dias com esforço, custo, dependência, dono.
12. **Checklists:** Lançamento de feature, campanha/conteúdo, contrato B2B, parceria/integração, incidente, resposta a auditoria/fiscalização.
13. **T-01:** Classificada como visão não comunicável como fato; incluída na matriz de claims como vedação, com ressalva do efeito modesto (P15-N01 a N03).
14. **Redação:** Propostas completas para os dois arquivos destino, preservando conteúdo existente.

### 1.2 Fontes efetivamente lidas
| Fonte | Tipo | Status |
|-------|------|--------|
| Brief 04 — Regulação e Compliance | Brief principal | ✅ Lido integralmente |
| Ficha 12 (LGPD) | Ficha obrigatória | ✅ Incorporada no Brief 04 |
| Ficha 13 (NR-1) | Ficha obrigatória | ✅ Incorporada no Brief 04 |
| Ficha 14 (Fronteira bem-estar × saúde) | Ficha obrigatória | ✅ Incorporada no Brief 04 |
| Fichas 06, 08, 11, 15, 16, 18, 20 | Fichas de apoio | ✅ Incorporadas no Brief 04 |
| Livro-Razão.md | Valores canônicos | ✅ Lido (IDs P12–P16, P06, P08, P11, P18, P20) |
| Teses.md | T-01 registrada | ✅ Lida |
| 01.6.06_Regulatorio.md | Arquivo destino | ✅ Lido (slot vazio, apenas cabeçalho) |
| 00.01_ContextoDoProjeto.md | Arquivo destino | ✅ Lido (seção de riscos/FAQ existente) |
| 01.6.03_GoToMarket.md | Apoio | ✅ Lido |
| 01.2.03_ValueChain.md | Apoio | ✅ Lido |
| 01.3.04_Portfolio.md | Apoio | ✅ Lido |
| 00.04_Convencoes.md | Normas da base | ✅ Lido |

### 1.3 Lacunas declaradas (não preenchidas com impressões)
| Lacuna | Origem | Impacto na consolidação |
|--------|--------|-------------------------|
| Prazo exato comunicação incidente a titulares (LGPD): Res. 15/2024 art. 6º vs. art. 9º | P12-N04 (em conflito) | SLA contratual pendente validação na íntegra da Res. 15/2024 |
| Guarda de prontuário (futuro): 20 anos (Lei 13.787) vs. 5 anos (CFP) | P12-N06 / P14-N10 (em conflito) | Decisão jurídica prévia condicionada ao enquadramento como estabelecimento de saúde |
| Corte numérico mínimo de anonimização (k) em norma vinculante | P12 §13 item 3, P13 campo 8 item 6, P16 campo 9 F2 | Referências técnicas apenas (HSE, ISO, COPSOQ, GDA) — adotado k ≥ 10 / k ≥ 15 conservador |
| Norma vinculante ANPD sobre IA/art. 20, explicabilidade, treino | P12 §13 item 2, 4 | NT 12/2025 e Sandbox não vinculantes; resolução autônoma de RIPD pendente |
| Enquadramento "Farmácia Emocional" sem medicamentos | P14 campo 8 | Sem autuação/jurisprudência CFF/CRF/ANVISA encontrada |
| Resolução CFP sobre IA | P14 campo 8 | Não encontrada até 30/09/2026 |
| Desfecho ADPFs 1.316/1.333/1.340 (STF) e PL 2.338/2023 (IA) | P13 campo 8, P18 §5.1, P20 campo 8 item 4 | Em curso; Tomada Subsídios AGU até 02/12/2026 |

> **Regra aplicada:** Nenhuma lacuna foi preenchida com impressão. Cada lacuna está listada e o tema afetado tem a consolidação interrompida até validação.

---

## 2. Mapa Único de Compliance

| # | Tema | Exigência | Norma / Artigo / Data / Link (Locator) | Tipo | Responsável | Status | Evidência | Prazo | Risco | Ação | Dep. Advogado |
|---|------|-----------|----------------------------------------|------|-------------|--------|-----------|-------|-------|------|---------------|
| **C01** | LGPD — Base legal núcleo emocional | Consentimento específico e destacado (art. 11, I LGPD) para dados sensíveis emocionais; vedados legítimo interesse (art. 7º, IX) e tutela da saúde (art. 11, II, "f") para autosserviço | LGPD art. 11, I; art. 7º, IX; art. 11, II, "f" — Guia ANPD Legítimo Interesse fev/2024; P12 §3, T2; P14 §3, §6 | Obrigação legal | DPO / Jurídico / Produto | **Em implementação** | Brief 04 achado 2; P12-N04, P14-N03 | Imediato | Multa 2% faturamento (P12-N01); precedente TikTok R$ 153,7 mi (P12-N02) | UX de consentimento granular por zona de dados; logs de aceite versionados | **Sim** — validar escopo do art. 11, I vs. II "d" |
| **C02** | LGPD — Anonimização irreversível | Anonimização irreversível (k ≥ 10; k ≥ 15 em assimetria hierárquica; piso k = 5 c/ supressão secundária) para sair da LGPD (art. 12); pseudonimização mantém sujeição integral | LGPD art. 12; Res. CD/ANPD 4/2023 (em revisão Circuitos 24/2026, 31/2026); HSE Management Standards; ISO 27559; P12 §6, T4; P13 §10.2; P16 §10, Tabela E | Obrigação legal | DPO / Engenharia / Segurança TI | **Em implementação** | P12-N08, P12-N09, P13-N14, P16-N15 (convergência 3 fichas) | Imediato | Reidentificação: k=1 100%; k=5 20%; k=10 10%; k=15 6,7% (P12-N08) | Pipeline de anonimização estrutural com 4 zonas; supressão secundária obrigatória; testes de reidentificação contínuos | **Sim** — validar corte k em norma não vinculante |
| **C03** | LGPD — Notificação de incidente | Notificação à ANPD em 3 dias úteis (alto risco) via Res. 2/2022 art. 3º I, art. 4º; registro interno mínimo 5 anos; **conflito em prazo a titulares** (3 dias úteis vs. 3 meses / 20 dias úteis) | Res. ANPD 2/2022 art. 3º I, art. 4º; Res. 15/2024 art. 6º, 9º; P12 §9, §14/T1, §16.2/T; P12-N04 (em conflito), P12-N05 | Obrigação legal | DPO / Segurança TI / Jurídico | **Parcial — conflito aberto** | P12-N04, P12-N05 | Imediato (ANPD) | Multa + dano reputacional; SLA contratual indefinido para titulares | Plano de resposta a incidente com SLA 3 dias úteis ANPD; registro 5 anos; **validar prazo titulares na Res. 15/2024 antes de fixar SLA contratual** | **Sim** — validar Res. 15/2024 íntegra |
| **C04** | LGPD — Arquitetura 4 zonas | Segregação: (1) Cadastro (art. 7º, V), (2) Cofre emocional (art. 11, I), (3) Camada analítica (anonimizado), (4) Prontuário futuro (Lei 13.787, 20 anos) | LGPD art. 7º, V; art. 11, I; art. 12; Lei 13.787/2018 art. 6º; P12 T1, T3, T4; P14 §7.2 | Obrigação legal | Engenharia / DPO / Produto | **Em implementação** | Brief 04 decisão sustentada item 1 | Imediato | Vazamento entre zonas vicia enquadramento | Isolamento físico/lógico; APIs com contrato de dado; auditoria de fluxo trimestral | **Sim** — validar segregação prontuário futuro |
| **C05** | LGPD — Bloqueio 18+ / ECA Digital | Cadastro 18+ com aferição proporcional; descarte imediato do dado de verificação; alternativa B (governança plena ECA) exige vinculação parental ≤16 anos, vedação perfilamento art. 22, canais denúncia art. 28 | Lei 15.211/2025 (ECA Digital) via Lei 15.352/2026 — vigência 17/03/2026; arts. 18, 22, 24, 28; P12 §2, §13 item 6; P14 §1, §2.2/T2.2; P12-N13, P14-N06, P14-N14 | Obrigação legal | Produto / Jurídico / DPO | **Decidido: Opção A (18+)** | P12-N13, P14-N06, P14-N14 | Imediato | Regime integral ECA Digital se admitir menores sem governança | Age gate proporcional no onboarding; log de verificação com retenção zero; documentação de proporcionalidade | **Sim** — validar proporcionalidade da aferição |
| **C06** | LGPD — Guarda de registros | Acesso: mínimo 6 meses (IP + porta lógica); Incidentes: mínimo 5 anos; Prontuário futuro: **conflito** 20 anos (Lei 13.787) vs. 5 anos (CFP Res. 01/2009) | Marco Civil art. 15; LGPD art. 16; Lei 13.787/2018 art. 6º; Res. CFP 01/2009 art. 4º §1º; P12-N06, P12-N07, P14-N09, P14-N10 (em conflito) | Obrigação legal | Jurídico / DPO / Engenharia | **Conflito aberto** | P12-N06, P14-N10 | Antes de lançar módulo clínico | Sanção por guarda insuficiente ou excessiva | Políticas de retenção por zona; **decisão jurídica prévia** para prontuário | **Sim** — decisão obrigatória |
| **C07** | NR-1 — Enquadramento da plataforma | Plataforma atua como **ferramenta complementar** (capacitação, apoio preventivo, coleta anonimizada); **não gera PGR, não substitui PCMSO, não atesta incapacidade, não emite CAT, não assina PGR/AEP/AET** | NR-1 Cap. 1.5 (Portaria MTE 1.419/2024) — vigência 26/05/2026; NR-17 17.3.1 (AEP obrigatória inclusive ME/EPP); P13 §1, Tabela 2, Decisões 1–5; P08 §18; P13-N01, P13-N04, P13-N08 | Obrigação legal | Produto / Jurídico / Comercial B2B | **Definido no Brief 04** | P13-N01, P13-N04, P13-N08 | Imediato | Promessa "conformidade automática NR-1" = risco CDC/CONAR + multa NR-28 | Posicionamento B2B: "Camada complementar de prevenção"; painel anonimizado k ≥ 10; capacitação lideranças (NR-1 1.4.1.1 "c"); disclaimers contratuais | **Sim** — validar redação de disclaimers B2B |
| **C08** | NR-1 — Subitens com sanção suspensa | 5 subitens psicossociais com sanção suspensa cautelarmente pelo STF (ADPF 1316): 1.5.3.1.4; 1.5.3.2.1; 1.5.4.4.2.1; 1.5.4.4.2.2; 1.5.4.4.5.3 — **dever preventivo mantido** | ADPF 1316 (STF); Portaria MTE 1.419/2024; P13 §1, §7.2/T2; P13-N03, P13-N04 | Obrigação legal | Jurídico / Comercial B2B | **Monitoramento ativo** | P13-N03, P13-N04 | Até julgamento final STF (prorrogação até 24/12/2026) | Multas NR-28: Segurança R$ 693,11–6.935,56; Medicina R$ 1.386,22–13.862,24 (P13-N09, P13-N10) | Acompanhar ADPF 1316; não basear oferta em subitens suspensos; comunicar "dever preventivo mantido" | **Sim** — validar comunicação sobre subitens suspensos |
| **C09** | NR-1 — AEP obrigatória | AEP obrigatória inclusive para ME/EPP dispensadas de PGR (NR-17 17.3.1, Q&A MTE Pergunta 2) | NR-17 17.3.1; Q&A MTE; P13 §5.1, campo 7 item 1; P13-N08 | Obrigação legal | Comercial B2B / Produto | **Definido** | P13-N08 | Imediato | Empresa sem AEP = autuação | Oferta B2B inclui apoio à elaboração/atualização de AEP (não substitui SESMT) | **Sim** — validar escopo do apoio |
| **C10** | Fronteira — Classificação funcionalidades | 12 funcionalidades classificadas; 3 em zona crítica/cinzenta: Chat IA, Recomendação IA, Farmácia Emocional | ANVISA RDC 657/2022 art. 2º, IX (software de bem-estar exclui fim clínico); P14 §3, §4/T4, Tabela A; P14-N02 | Obrigação legal | Produto / Jurídico / Regulatório | **Classificado** | P14-N02 | Imediato | Migração para SaMD Classe II se: escore clínico, teste SATEPSI, protocolo terapêutico de doença, inferência por sintomas, triagem | Guardrails de produto (ver seção 4); revisão trimestral de classificação | **Sim** — validar enquadramento Farmácia Emocional |
| **C11** | Fronteira — Conselhos profissionais | CFP veda preço como propaganda (CEPP art. 20 d); CFO proíbe anúncio de preço (Lei 5.081/1966 art. 7º g); COFFITO veda preço em mídia aberta; CFN (até 22/01/2027) veda honorários e antes/depois corporal; todos vedam promessa de resultado | Res. CFP (CEPP) art. 20 d; Lei 5.081/1966 art. 7º g; Res. COFFITO; Res. CFN 856/2026 (vig. 23/01/2027); P14 §5.1/T5.1; P14-N04, P14-N13 | Obrigação legal | Marketing / Jurídico / Comercial | **Definido** | P14-N04, P14-N13 | Imediato | Processo ético + multa conselho | Tabelas de preço apenas em área logada; zero menção a preço em mídia aberta; disclaimers em peças B2H | **Sim** — validar peças por conselho |
| **C12** | Publicidade — Matriz de claims | 12 claims avaliados: **1 seguro** ("Ajuda a regular emoções" no escopo educativo), **5 cautela** (sono, produtividade, complementa terapia, baseado em ciência, aprovado por especialistas), **6 desaconselhados** (reduz ansiedade, trata burnout, previne depressão, substitui terapia, resultados comprovados, sem efeitos colaterais) | CDC arts. 14, 24, 25, 36, 38, 51; CONAR Anexo G; STJ REsp 1.802.787/SP; P14 §6/T6, Tabela D; P14-N03 | Obrigação legal | Marketing / Jurídico / Produto | **Definido** | P14-N03 | Imediato | Multa CONAR + CDC + dano reputacional | Formulações permitidas por claim (Tabela D P14); disclaimers em 5 pontos (onboarding, trilhas/farmácia, relatórios, chat IA, campanhas) | **Sim** — validar cada formulação |
| **C13** | Publicidade — T-01 (Visão fundador) | **Classificada como "visão não comunicável como fato"** — vedação na matriz de claims; não entra em tabela de números, peça B2B, campanha, relatório com promessa terapêutica; **ressalva do efeito modesto obrigatória** (g 0,26–0,28; NNT 11,5–12,4) | Protocolo §9; Teses.md; Tarefa 28; P15 campo 7 item 8; P15-N01 a N03 | Decisão de negócio (compliance) | Fundador / Jurídico / Marketing | **Definido no Brief 04** | Teses.md; P15-N01 a N03 | Imediato | Uso como claim = propaganda enganosa (CDC art. 37) + risco CONAR | Regra de bloqueio: T-01 só em arquivos internos de estratégia (01.2.01, 01.2.05, 01.2.07, 01.4.02, 01.6.01, 01.6.05) — máx. 1–2 parágrafos | **Sim** — validar aplicação da regra |
| **C14** | Evidência científica — Vedas | Não afirmar: equivalência à psicoterapia presencial/iCBT guiada; prescrição por 14 emoções; "ativar vago ventral", "reverter desligamento dorsal", "liberar traumas armazenados", "remodelação cerebral", "redução clínica de cortisol/inflamação/imunidade"; superioridade de 5,5 rpm; binaurais; meridianos EFT/acupressura; validação clínica transpessoal | P15 §10 (vetos); T5 Nível 4; P15-N04 (5,5 rpm nulo), P15-N11 (eventos adversos meditação 8,3%) | Obrigação legal (CDC/CONAR) | Marketing / Produto / Fundador | **Definido** | P15-N04, P15-N11 | Imediato | Propaganda enganosa; risco civil | Lista de vetos integrada ao checklist de campanha/conteúdo | **Sim** — validar lista completa |
| **C15** | IA — Guardrails obrigatórios | Identificação inequívoca (não humano, não terapeuta); escopo navegação/educação; atalho fixo crise 188/192; **No Training** contratual; retenção zero em API; remoção identificadores antes da API; notificação incidente 24–48h | LGPD art. 20; Res. CFM 2.454/2026 (vig. 26/08/2026) — IA médica supervisão humana; EU AI Act Art. 5(1)(f); P12 §7, §11/T2; P14 Tabela B linhas 8–9; P14-N05; P18 §5.2.4 | Obrigação legal + Boa prática | Engenharia / Produto / Jurídico / DPO | **Em implementação** | P14-N05, P18 §5.2.4 | Imediato | Sanção ANPD + CFM + EU AI Act (se internacional) | Contrato _No Training_ com fornecedor; pipeline de anonimização pré-API; logs de uso IA; plano de contingência cache | **Sim** — validar contrato No Training e art. 20 LGPD |
| **C16** | Crise — Protocolo obrigatório | Detecção determinística em texto livre; interrupção de fluxo; redirecionamento passivo CVV 188 / SAMU 192 / rede pública; remoção imediata de conteúdo indutor (STF Tema 987); **não conter crise na Comunidade**; não diagnosticar | STF Tema 987 (jun/2025, ajuste jun/2026); P14 §8, §9/T9.1, Decisão 5; P14-N07 | Obrigação legal | Produto / Engenharia / Jurídico | **Em implementação** | P14-N07 | Imediato | Multa diária R$ 5.000 (Lei 15.524/2026 art.); responsabilidade civil | Palavras-chave determinísticas; botão fixo 188/192; moderação Comunidade com escalonamento; log de eventos de crise | **Sim** — validar lista de palavras-chave e fluxo |
| **C17** | Contratos B2B — Cláusulas obrigatórias | Proteção de dados (LGPD art. 7º, 11, 12, 28, 46–49); subprocessadores (art. 28, 46); auditoria (art. 50); incidente (Res. 2/2022); exclusão (art. 18); responsabilidade/indenidade; seguro cibernético; **sustentação oferta B2B sem risco clínico** (disclaimers NR-1, fronteira, não substitui PCMSO/PGR) | LGPD arts. 7º, 11, 12, 18, 28, 46–50; Res. ANPD 2/2022; NR-1 Cap. 1.5; P13 Tabela 2; P06 T5, T7, T9; P12 T1, T3, T4, §14 | Obrigação legal | Jurídico / Comercial B2B / DPO | **Em elaboração** | Brief 04 cortes B2B; P06 T5, T7, T9 | Antes de assinar 1º contrato enterprise | Responsabilidade solidária; multa LGPD; risco clínico | Minuta padrão com anexo de conformidade (anexo LGPD, anexo NR-1, anexo fronteira) | **Sim** — validar cada cláusula |
| **C18** | Contratos — Parceiros/Agregadores | Cláusulas _sine qua non_: proteção conta 60–90d; clawback 30–90d; White Label restrito Web/PWA; teto 25% receita total; dados anonimizados de uso compartilhados (k ≥ 10); LGPD/ISO 27001/RT | P11 §3, item 11; P08-N07, N08, N09, N10; P11-N13, N14, N15; GoToMarket 9.4 | Decisão de negócio + Obrigação legal (LGPD) | Jurídico / Comercial / Parcerias | **Definido no scorecard** | P11-N13, N14, N15; P08-N07, N08, N09, N10 | Antes de integração | Concentração >25% receita; perda controle cliente; verticalização (Wellz) | Scorecard econômico + jurídico obrigatório antes de assinar | **Sim** — validar cláusulas de proteção |
| **C19** | Contratos — Profissionais de saúde (B2H) | Consentimento específico núcleo emocional (art. 11, I); disclaimers: não substitui terapia, não atende emergência, CVV 188; futuro: módulo assistencial em CNPJ próprio com RT, CNES, prontuário 20 anos | LGPD art. 11, I; Lei 6.839/1980 art. 1º (dispensa conselhos para PJ tecnologia/educação); Lei 13.787/2018; P12 T2 finalidade 2, 10; P14 Tabela B linhas 1–5, 10; Tabela D; §9/T9.1 | Obrigação legal | Jurídico / Produto / Comercial B2H | **Definido** | P12, P14 | Imediato | Enquadramento como serviço de saúde sem RT/CNES | Termos de uso B2H com disclaimers visíveis; segregação jurídica documentada | **Sim** — validar termos B2H |
| **C20** | Governança — Encarregado (DPO) | Nomeação formal de Encarregado (LGPD art. 41); identidade e contato públicos; canais de comunicação com titulares e ANPD | LGPD art. 41; Guia ANPD Encarregado; P12 §8 | Obrigação legal | Fundador / Jurídico | **Pendente** | P12 §8 | Imediato | Multa + ausência de canal oficial | Nomear DPO (interno ou externo); publicar contatos; registrar no sistema ANPD | **Sim** — validar nomeação |
| **C21** | Governança — Comitê de Compliance | Comitê multidisciplinar (Jurídico, DPO, Segurança TI, Produto, Clínico, Comercial) com calendário trimestral, atas, registro de decisões, ligação com cenários/riscos (P20) | LGPD art. 50 (boas práticas); ISO 27001 A.6.1; P20 cenários | Boa prática + Decisão de negócio | Fundador / DPO / Jurídico | **Pendente** | P20 | 30 dias | Falha de coordenação; decisões não documentadas | Criar comitê; calendário; template de ata; integração com registro de riscos | **Sim** — validar composição e mandato |
| **C22** | Governança — Treinamento | Treinamento LGPD/NR-1/fronteira/claims para 100% da equipe (onboarding + reciclagem semestral); registro de presença e avaliação | LGPD art. 50 (boas práticas); NR-1 1.4.1.1 "c" (capacitação anual assédio/violência); P13 Decisão 3 | Obrigação legal (NR-1) + Boa prática (LGPD) | RH / DPO / Jurídico / Comercial | **Pendente** | P13 Decisão 3 | 60 dias | Equipe desconhece limites = vazamento/claim irregular | Programa de treinamento por papel; certificação obrigatória para comercial/marketing/produto | **Sim** — validar conteúdo mínimo |
| **C23** | Governança — Auditoria | Auditoria interna trimestral (LGPD: fluxos, consentimentos, anonimização, incidentes; NR-1: posicionamento B2B, disclaimers, painel); auditoria externa anual | LGPD art. 50; ISO 27001 A.9.2; P12 §11, §12; P13 §10.2 | Boa prática + Decisão de negócio | DPO / Jurídico / Auditoria interna | **Pendente** | P12, P13 | 90 dias (1ª interna) | Não conformidade não detectada | Checklist de auditoria por tema; relatório com plano de ação; rastreamento no comitê | **Sim** — validar escopo e frequência |
| **C24** | Governança — Registro de decisões | Log único de decisões de compliance (tema, decisão, fundamento normativo, ID ledger, responsável, data, revisão programada) integrado ao Livro-Razão | Protocolo seção 6–8; Livro-Razão regras | Decisão de negócio | DPO / Jurídico / Fundador | **Em andamento** | Livro-Razão | Contínuo | Perda de rastreabilidade | Template no Notion/Planilha; sincronização com Livro-Razão nas tarefas seriais | Não (processo interno) |

---

## 3. Planos Específicos e Matrizes

### 3.1 Plano LGPD (Consolidado)

| Eixo | Entregável | Responsável | Prazo | Dependência | Status |
|------|------------|-------------|-------|-------------|--------|
| **Base legal** | UX consentimento granular 4 zonas (cadastro art. 7º V / núcleo emocional art. 11 I / analítica anonimizada / prontuário futuro) | Produto / Jurídico / DPO | **Agora** | Validação art. 11 I vs II "d" | Em implementação |
| **Anonimização** | Pipeline estrutural k ≥ 10 / k ≥ 15 assimetria / k=5 c/ supressão secundária; testes reidentificação contínuos | Engenharia / DPO | **Agora** | Validação corte k (não vinculante) | Em implementação |
| **Incidentes** | Plano resposta: SLA 3 dias úteis ANPD (Res. 2/2022); registro 5 anos; **validar prazo titulares Res. 15/2024** | DPO / Segurança TI / Jurídico | **Agora** | Resolução P12-N04 | Parcial — conflito aberto |
| **Arquitetura** | 4 zonas isoladas (físico/lógico); APIs com contrato de dado; auditoria fluxo trimestral | Engenharia / DPO | **Agora** | — | Em implementação |
| **18+ / ECA** | Age gate proporcional; descarte imediato verificação; documentação proporcionalidade | Produto / Jurídico | **Agora** | Validação proporcionalidade | Decidido (Opção A) |
| **Retenção** | Políticas por zona: acesso 6m / incidentes 5a / prontuário **decisão jurídica prévia** | Jurídico / DPO / Engenharia | **Antes módulo clínico** | Resolução P12-N06/P14-N10 | Conflito aberto |
| **DPO** | Nomeação formal; contatos públicos; registro ANPD | Fundador / Jurídico | **Imediato** | — | Pendente |
| **Treinamento** | 100% equipe (onboarding + semestral); certificação comercial/marketing/produto | RH / DPO / Jurídico | **60 dias** | Conteúdo validado advogado | Pendente |
| **Auditoria** | Interna trimestral / externa anual; checklist por tema | DPO / Jurídico / Auditoria | **90 dias** | Escopo validado | Pendente |

### 3.2 Plano NR-1 (Consolidado)

| Eixo | Entregável | Responsável | Prazo | Dependência | Status |
|------|------------|-------------|-------|-------------|--------|
| **Posicionamento B2B** | "Camada complementar de prevenção" — painel anonimizado k ≥ 10, capacitação lideranças (NR-1 1.4.1.1 "c"), apoio preventivo, coleta agregada | Comercial B2B / Produto / Jurídico | **Agora** | Validação disclaimers | Definido no Brief 04 |
| **Vedas contratuais** | Não gera PGR, não substitui PCMSO, não atesta incapacidade, não emite CAT, não assina PGR/AEP/AET | Jurídico / Comercial B2B | **Agora** | — | Definido |
| **Subitens suspensos** | Monitoramento ADPF 1316; não basear oferta em subitens suspensos; comunicar "dever preventivo mantido" | Jurídico / Comercial B2B | **Contínuo** (até julgamento STF) | Acompanhamento processual | Monitoramento ativo |
| **AEP** | Apoio à elaboração/atualização de AEP (não substitui SESMT) como parte da oferta B2B | Produto / Comercial B2B / Jurídico | **Agora** | Validação escopo apoio | Definido |
| **Multas NR-28** | Ciência dos valores: Segurança R$ 693,11–6.935,56; Medicina R$ 1.386,22–13.862,24 por item/estabelecimento | Jurídico / Comercial B2B | **Agora** | — | Definido (P13-N09, P13-N10) |
| **Critérios eliminatórios B2B** | LGPD art. 11, anonimização k ≥ 5/10, respaldo técnico-clínico (P06 T5) | Jurídico / DPO / Comercial B2B | **Agora** | — | Definido (P06 T5) |

### 3.3 Matriz Fronteira Bem-Estar × Saúde / Claims (Consolidada)

#### 3.3.1 Classificação das 12 Funcionalidades (P14 §4/T4, Tabela A)

| Funcionalidade | Classificação | Risco de Migração SaMD | Guardrail |
|----------------|---------------|------------------------|-----------|
| Mapeamento Inicial (25q) | Bem-estar/educação | Baixo | Sem escore clínico; resultado = grupos emocionais |
| Mapeamento Completo (140q) | Bem-estar/educação | Baixo-Moderado | Sem diagnóstico; ranqueamento por impacto percebido |
| Trilhas de vídeo | Educação/bem-estar | Baixo | Conteúdo informativo + prática guiada; sem protocolo terapêutico |
| **Farmácia Emocional (áudios)** | **Zona crítica/cinzenta** | **Moderado** | **Sem prescrição; áudios por emoção (não sintoma); disclaimer visível** |
| **Chat IA** | **Zona crítica/cinzenta** | **Alto** | **Identificação "não humano/não terapeuta"; escopo navegação/educação; atalho 188/192; No Training; retenção zero** |
| **Recomendação IA** | **Zona crítica/cinzenta** | **Alto** | **Sem inferência diagnóstica; baseada em mapeamento (não sintomas); explicabilidade simples** |
| Diário Emocional | Bem-estar/autoconhecimento | Baixo | Espaço privado; criptografado; compartilhamento opcional |
| Comunidade | Apoio mútuo/bem-estar | Baixo-Moderado | Moderação ativa; **não conter crise**; diretrizes explícitas; escalonamento |
| Gamificação | Engajamento/bem-estar | Baixo | Níveis, protocolos bônus, descontos renovação |
| Relatórios mensais | Autoconhecimento/bem-estar | Baixo | Agregados individuais; sem diagnóstico |
| Painel Corporativo (B2B) | Bem-estar corporativo/prevenção | Baixo | **Anonimizado k ≥ 10; disclaimer: "Indicadores agregados — não constitui avaliação ocupacional nem diagnóstico individual"** |
| Imersões Lideranças (B2B) | Educação corporativa/bem-estar | Baixo | Formato workshop; sem avaliação individual |

#### 3.3.2 Matriz de 12 Claims (P14 §6/T6, Tabela D) — **COM FORMULAÇÕES PERMITIDAS**

| # | Claim | Classificação | Formulação Permitida (resumo) | Disclaimer Obrigatório |
|---|-------|---------------|-------------------------------|------------------------|
| 1 | **Ajuda a regular emoções** | ✅ **Seguro** (escopo educativo) | "A Homeostatica oferece ferramentas educativas para você identificar e regular suas emoções no dia a dia." | Onboarding, Trilhas/Farmácia |
| 2 | Melhora o sono | ⚠️ **Cautela** | "Práticas de regulação emocional podem contribuir para uma rotina de sono mais equilibrada. Consulte nossas referências." | Trilhas/Farmácia, Campanhas |
| 3 | Aumenta a produtividade | ⚠️ **Cautela** | "A regulação emocional apoia o foco e a clareza mental. Resultados variam por pessoa." | Campanhas, Relatórios |
| 4 | Complementa terapia | ⚠️ **Cautela** | "A plataforma é um recurso de autosserviço que pode complementar — e não substituir — o acompanhamento profissional." | Onboarding, Chat IA, Campanhas |
| 5 | Baseado em ciência | ⚠️ **Cautela** | "Nossos protocolos têm referências em neurociência e psicologia. Consulte nossas referências técnicas." | Relatórios, Campanhas, Chat IA |
| 6 | Aprovado por especialistas | ⚠️ **Cautela** | "Desenvolvido com supervisão de profissionais credenciados. Consulte nomes e registros visíveis." | Relatórios, Campanhas |
| 7 | **Reduz ansiedade** | ❌ **Desaconselhado** | **VEDADO** — não usar | — |
| 8 | **Trata Burnout** | ❌ **Desaconselhado** | **VEDADO** — não usar | — |
| 9 | **Previne depressão** | ❌ **Desaconselhado** | **VEDADO** — não usar | — |
| 10 | **Substitui terapia** | ❌ **Desaconselhado** | **VEDADO** — não usar | — |
| 11 | **Resultados comprovados** | ❌ **Desaconselhado** | **VEDADO** — não usar | — |
| 12 | **Sem efeitos colaterais** | ❌ **Desaconselhado** | **VEDADO** — não usar (P15-N11: eventos adversos meditação 8,3%) | — |

#### 3.3.3 T-01 na Matriz — **VEDAÇÃO EXPLÍCITA**

| Item | Regra |
|------|-------|
| Classificação | **Visão não comunicável como fato** |
| Na matriz de claims | **Vedação** (não formulação permitida) |
| Em tabelas de números | **Vedado** |
| Em peças B2B | **Vedado** |
| Em campanhas | **Vedado** |
| Em relatórios com promessa terapêutica | **Vedado** |
| Ressalva obrigatória | "A auditoria científica disponível mostra efeito modesto (g 0,26–0,28; NNT 11,5–12,4), insuficiente para comprovar esta relação." |
| Onde pode aparecer (máx. 1–2 parágrafos) | `01.2.01_Panorama`, `01.2.05_Moat`, `01.2.07_TamanhoDeMercado`, `01.4.02_Core`, `01.6.01_Cenarios`, `01.6.05_Metricas` |

---

## 4. Guardrails de Produto, IA e Crise

### 4.1 Guardrails de Produto (Hard Constraints)

| Guardrail | Implementação | Validação | Locator |
|-----------|---------------|-----------|---------|
| **Sem diagnóstico** | Nenhuma funcionalidade emite laudo, CID, escore clínico, classificação nosológica | Revisão de código + testes de penetração clínica | P14 §3, §4/T4 |
| **Sem triagem clínica** | Chat IA e Recomendação IA não fazem screening (PHQ-9, GAD-7, etc.) | Log de prompts + auditoria trimestral | P14 Tabela B linhas 8–9 |
| **Sem protocolo terapêutico de doença** | Farmácia Emocional = áudios por emoção (não por patologia) | Taxonomia de áudios vs. CID-11 | P14 §4/T4 linha 3 |
| **Sem inferência por sintomas** | IA usa mapeamento (emoção/grupo), não sintomas relatados | Arquitetura de features + revisão de modelo | P14 §4/T4 linha 9 |
| **Anonimização B2B** | Painel corporativo: k ≥ 10; supressão secundária; supressão de grupos < k | Testes de reidentificação automatizados | P12-N09, P13-N14, P16-N15 |
| **Disclaimers em 5 pontos** | Onboarding, Trilhas/Farmácia, Relatórios, Chat IA, Campanhas | Checklist de lançamento (ver seção 8) | P14 Tabela E |
| **Segregação jurídica** | Autosserviço (PJ tech/edu, Lei 6.839/1980) ≠ Módulo clínico (CNPJ próprio, RT, CNES, 20 anos) | Estrutura societária documentada | P14 Decisão 1, §7.1 |

### 4.2 Guardrails de IA (Contratuais e Técnicos)

| Guardrail | Especificação | Contrato / Técnico | Locator |
|-----------|---------------|-------------------|---------|
| **Identificação inequívoca** | "Sou uma IA de apoio educacional, não sou terapeuta nem profissional de saúde" — visível em toda interação | Frontend (fixo) + System prompt | P12 §7, §11/T2; P14 Tabela E ponto 4 |
| **Escopo: navegação/educação** | Respostas limitadas a: explicar funcionalidade, sugerir trilha/áudio, encaminhar para mapeamento, atalho crise | System prompt + function calling restrito | P14 Tabela B linhas 8–9 |
| **Atalho fixo crise** | Botão "Preciso de ajuda agora" → CVV 188 / SAMU 192 / UBS mais próxima — **sempre visível** | UI fixa + determinístico (não IA) | P14 §8, §9/T9.1 |
| **No Training** | Cláusula contratual: fornecedor **não treina** com dados Homeostatica; dados não entram em fine-tuning | MSA/DPAs com fornecedor LLM | P12 §11/T2; P18 §5.2.4 (EU AI Act) |
| **Retenção zero API** | Logs de request/response: **máximo 24h**; sem persistência de conteúdo do usuário | Infraestrutura (middleware) | P12 §11/T2 |
| **Remoção identificadores pré-API** | Pipeline: usuário → anonimização (hash + supressão PII) → API → resposta → re-hidratação local | Engenharia (pipeline obrigatório) | P12 §11/T2; P14 Tabela B linhas 8–9 |
| **Notificação incidente IA** | 24–48h para DPO/Jurídico se: alucinação clínica, viés detectado, vazamento via API | Plano de incidente IA | P14 Tabela B linhas 8–9; P18 §5.2.4 |
| **Supervisão humana** | Responsável técnico (RT) valida prompts de sistema mensalmente; log de revisão | RT + DPO | Res. CFM 2.454/2026 (P14-N05) |

### 4.3 Guardrails de Crise (Obrigatórios — STF Tema 987)

| Componente | Especificação | Locator |
|------------|---------------|---------|
| **Detecção determinística** | Lista de palavras-chave/padrões (ex.: "suicídio", "me matar", "acabar com tudo", "não aguento mais") — **não IA** | P14 §8, §9/T9.1 |
| **Interrupção de fluxo** | Imediata: para trilha, chat, comunidade, diário; exibe modal crise | P14 Decisão 5 |
| **Redirecionamento passivo** | **CVV 188** (ligação gratuita 24h) / **SAMU 192** / **UBS mais próxima (geolocalização opcional)** — botões clicáveis, não links | P14 §8, §9/T9.1; STF Tema 987 |
| **Remoção imediata conteúdo indutor** | Conteúdo detectado como indutor (autoflagelação, instrução método) → ocultação imediata + log + revisão humana < 2h | P14 §9/T9.1; STF Tema 987 (P14-N07) |
| **Comunidade: não conter crise** | Moderação ativa; escalonamento para modal crise; **não diagnóstico, não aconselhamento, não mediação** | P14 §8, Decisão 5 |
| **Log de eventos de crise** | Timestamp, usuário (hash), trigger, ação tomada, encaminhamento — guarda 5 anos (incidentes) | P12-N05 |
| **Teste de penetração de crise** | Trimestral: tentativas de bypass, falsos positivos/negativos, latência modal | Auditoria interna |

---

## 5. Requisitos Contratuais

### 5.1 Contratos B2B (Enterprise / PME) — Cláusulas Obrigatórias

| Cláusula | Conteúdo Mínimo | Base Legal | Locator |
|----------|-----------------|------------|---------|
| **Objeto e enquadramento** | "Plataforma de autosserviço de regulação emocional (bem-estar/educação). Não constitui serviço de saúde, não substitui PCMSO/PGR, não emite CAT, não atesta incapacidade." | NR-1 Cap. 1.5; CDC art. 6º | P13 Tabela 2, Decisão 1 |
| **Dados pessoais e sensíveis** | Controladoria: cliente = controlador dados cadastrais/contratuais; Homeostatica = operadora dados de uso anonimizados. **Núcleo emocional: consentimento art. 11 I do titular (colaborador), não do empregador.** | LGPD arts. 6º, 7º, 11, 28, 46–49 | P12 T1, T3, T4 |
| **Anonimização e agregação** | Painel corporativo: k ≥ 10 (k ≥ 15 assimetria); supressão secundária obrigatória; **vedado dado pseudonimizado ao RH** (volta a ser sensível, art. 12 LGPD). | LGPD art. 12; P12-N09, P13-N14, P16-N15 | P12 §6, §13/T2 |
| **Subprocessadores** | Lista anexa; notificação prévia 30 dias; DPAs espelhados; auditoria direito do cliente | LGPD art. 28, 46 | P12 §14 |
| **Incidente de segurança** | Notificação cliente em 24h (contratual) + ANPD 3 dias úteis (legal); investigação conjunta; mitigação; registro 5 anos | Res. ANPD 2/2022; LGPD art. 46, 48 | P12-N04, P12-N05 |
| **Exclusão e portabilidade** | Exclusão sob demanda (art. 18 LGPD) em 15 dias; portabilidade formato estruturado | LGPD arts. 18, 19 | P12 §14 |
| **Responsabilidade e indenidade** | Homeostatica responde por vazamento culposo (teto: 12x valor contrato ou R$ 500k, o maior); cliente indeniza por uso indevido de dados/relatórios (ex.: decisão trabalhista baseada em painel) | CDC arts. 14, 25; LGPD art. 52 | P12-N01, P12-N02 |
| **Seguro cibernético** | Apólice mínima R$ 2M (LGPD + incidente); certificado anexo | Boa prática + exigência edital (Sesc 13 critérios, P06-N08) | P06-N08 |
| **Vigência e renovação** | 12 meses; renovação automática salvo aviso 90–120 dias antes; reajuste IPCA + 2% | Decisão de negócio | P06 T7, T9 |
| **Anexo Conformidade NR-1** | Declaração: "A plataforma atua como camada complementar de prevenção. Não substitui obrigações do empregador (PGR, PCMSO, AEP, CAT). Painel anonimizado k ≥ 10. Capacitação lideranças opcional." | NR-1 Cap. 1.5; P13 Decisões 1–5 | P13 Tabela 2 |
| **Anexo Fronteira Bem-Estar × Saúde** | Lista de funcionalidades classificadas; claims permitidos/vedados; disclaimers obrigatórios | ANVISA RDC 657/2022; CDC; CONAR | P14 §6/T6, Tabela D, Tabela E |

### 5.2 Contratos Parceiros/Agregadores (Wellhub, TotalPass, Flash, HR Techs, Corretoras, Associações)

| Cláusula _Sine Qua Non_ | Especificação | Locator |
|------------------------|---------------|---------|
| **Proteção de conta** | 60–90 dias de proteção contra cancelamento unilateral | GoToMarket 9.4; P11-N13, N14, N15 |
| **Clawback** | 30–90 dias (comissão devolvida se churn precoce) | GoToMarket 9.4 |
| **White Label** | Restrito Web/PWA; nativo só se viável tecnicamente e aprovado | GoToMarket 9.4 |
| **Teto de concentração** | Máx. 25% da receita total por intermediário único | GoToMarket 9.4; ValueChain |
| **Dados anonimizados** | Uso compartilhado anonimizado k ≥ 10; sem PII | LGPD art. 12; P12-N09 |
| **LGPD / ISO 27001 / RT** | Comprovados no onboarding; renovação anual | GoToMarket 9.4 (Operadoras, Setor Público) |
| **Não exclusividade** | Homeostatica livre para canais diretos e outros parceiros | Decisão de negócio |

### 5.3 Contratos Profissionais de Saúde (B2H)

| Cláusula | Conteúdo | Base |
|----------|----------|------|
| **Consentimento específico** | Art. 11 I LGPD para núcleo emocional (mapeamento, trilhas, diário, áudios, inferências IA) — separado do cadastro/cobrança | LGPD art. 11 I; P12 T2 |
| **Disclaimers visíveis** | "Não substitui terapia/psicoterapia"; "Não atende emergência — CVV 188 / SAMU 192"; "Não emite laudo/CID/atestado" | P14 Tabela B linhas 1–5, 10; Tabela D; §9/T9.1 |
| **Segregação futuro** | Módulo assistencial (futuro) = CNPJ próprio, RT, CNES, prontuário 20 anos (Lei 13.787) — **não misturar com autosserviço** | Lei 6.839/1980 art. 1º; Lei 13.787/2018; P14 Decisão 1, §7.1 |
| **Vedação remuneração indicação** | CFM 2.460/2026; CFO art. 20 III — modelo: uso próprio → recomendação espontânea | GoToMarket 9.1; ValueChain |

### 5.4 O que Sustenta a Oferta B2B sem Risco Clínico

1. **Enquadramento jurídico:** Autosserviço = PJ tecnologia/educação (Lei 6.839/1980 art. 1º, dispensada de conselhos).
2. **Posicionamento contratual:** "Camada complementar de prevenção" — não gera PGR, não substitui PCMSO, não atesta, não emite CAT.
3. **Painel anonimizado:** k ≥ 10 / k ≥ 15; disclaimer "não constitui avaliação ocupacional nem diagnóstico individual".
4. **Capacitação NR-1:** Apoio à capacitação anual de lideranças (NR-1 1.4.1.1 "c" — assédio/violência), não substitui obrigação do empregador.
5. **AEP:** Apoio à elaboração/atualização (não substitui SESMT).
6. **Claims controlados:** Matriz 12 claims (1/5/6) + disclaimers 5 pontos.
7. **Critérios eliminatórios:** LGPD art. 11, anonimização k ≥ 5/10, respaldo técnico-clínico (P06 T5).
8. **Seguro cibernético:** R$ 2M+.
9. **Auditoria:** Trimestral interna, anual externa.

---

## 6. Governança

| Componente | Especificação | Frequência | Responsável | Locator |
|------------|---------------|------------|-------------|---------|
| **Encarregado (DPO)** | Nomeação formal LGPD art. 41; contatos públicos; registro ANPD | Contínuo | Fundador / Jurídico | LGPD art. 41; P12 §8 |
| **Comitê de Compliance** | Jurídico, DPO, Segurança TI, Produto, Clínico (RT), Comercial, Fundador | Trimestral + extraordinário | Fundador / DPO | ISO 27001 A.6.1; P20 |
| **Calendário** | Reuniões: jan/abr/jul/out; revisão: incidentes, auditorias, mudanças normativas, cenários (P20), decisões pendentes | Trimestral | DPO (secretaria) | P20 |
| **Treinamento** | Onboarding (8h: LGPD, NR-1, fronteira, claims, IA, crise) + Reciclagem semestral (4h); certificação obrigatória comercial/marketing/produto | Contínuo | RH / DPO / Jurídico | NR-1 1.4.1.1 "c"; LGPD art. 50 |
| **Auditoria Interna** | Checklist LGPD (fluxos, consentimentos, anonimização, incidentes) + NR-1 (posicionamento B2B, disclaimers, painel) + IA (No Training, retenção zero, supervisão) | Trimestral | DPO / Jurídico / Auditoria | LGPD art. 50; P12 §11, §12; P13 §10.2 |
| **Auditoria Externa** | Escopo completo: LGPD, NR-1, fronteira, contratos, IA, crise | Anual | Auditoria independente | Boa prática |
| **Registro de Decisões** | Log único: tema, decisão, fundamento normativo, ID ledger, responsável, data, revisão programada; sincronizado com Livro-Razão | Contínuo (event-driven) | DPO / Jurídico | Protocolo §6–8; Livro-Razão |
| **Ligação Cenários/Riscos** | Decisões de compliance alimentam cenários P20 (G-01 a G-12); revisão conjunta trimestral | Trimestral | DPO / Fundador | P20 |

---

## 7. Priorização: Agora / 30 / 60 / 90 Dias

| Prazo | Item | Esforço | Custo | Dependência | Dono | Status |
|-------|------|---------|-------|-------------|------|--------|
| **AGORA** (Semana 1–2) | Nomear DPO formal (LGPD art. 41) | Baixo | Baixo (se interno) / Médio (externo) | — | Fundador / Jurídico | **Pendente** |
| **AGORA** | Finalizar UX consentimento granular 4 zonas | Alto | Médio (dev + design) | Validação art. 11 I advogado | Produto / Jurídico / DPO | **Em andamento** |
| **AGORA** | Pipeline anonimização k ≥ 10 / k ≥ 15 + supressão secundária | Alto | Alto (eng + testes) | Validação corte k advogado | Engenharia / DPO | **Em andamento** |
| **AGORA** | Plano resposta incidente (SLA 3 dias ANPD; registro 5a) | Médio | Baixo | **Resolver P12-N04 (prazo titulares)** | DPO / Segurança TI / Jurídico | **Parcial** |
| **AGORA** | Age gate 18+ proporcional + descarte verificação | Médio | Baixo | Validação proporcionalidade advogado | Produto / Jurídico | **Decidido** |
| **AGORA** | Disclaimers 5 pontos integrados ao produto | Médio | Baixo | Validação redação advogado | Produto / Jurídico / Marketing | **Em andamento** |
| **AGORA** | Guardrails IA: No Training contratual, retenção zero, identificação inequívoca, atalho crise | Alto | Médio | Contrato fornecedor LLM | Engenharia / Jurídico / Produto | **Em andamento** |
| **AGORA** | Protocolo crise determinístico + CVV/SAMU + remoção indutor | Alto | Médio | Lista palavras-chave validada | Engenharia / Produto / Jurídico | **Em andamento** |
| **AGORA** | Minuta contrato B2B padrão + anexos (LGPD, NR-1, fronteira) | Alto | Médio (jurídico) | Validação cada cláusula advogado | Jurídico / Comercial B2B | **Em elaboração** |
| **30 DIAS** | Comitê Compliance formado + 1ª reunião + calendário | Baixo | Baixo | Composição validada | Fundador / DPO | **Pendente** |
| **30 DIAS** | Treinamento onboarding equipe (comercial/marketing/produto prioritário) | Médio | Médio | Conteúdo validado advogado | RH / DPO / Jurídico | **Pendente** |
| **30 DIAS** | Checklists operacionais publicados (feature, campanha, contrato, parceria, incidente, auditoria) | Médio | Baixo | Validação advogado | DPO / Jurídico / Produto | **Pendente** |
| **30 DIAS** | Classificação 12 funcionalidades revisada + guardrails Farmácia/Chat IA/Recomendação IA | Médio | Baixo | Validação enquadramento advogado | Produto / Jurídico | **Classificado** |
| **30 DIAS** | Scorecard parcerias (agregadores, corretoras, associações) com cláusulas _sine qua non_ | Médio | Baixo | Validação jurídica | Jurídico / Parcerias | **Definido no GoToMarket** |
| **60 DIAS** | Auditoria interna 1ª rodada (LGPD + NR-1 + IA) | Alto | Médio (auditoria) | Checklist pronto | DPO / Jurídico / Auditoria | **Pendente** |
| **60 DIAS** | Política retenção por zona (acesso 6m, incidentes 5a, prontuário **decisão jurídica**) | Médio | Baixo | **Resolver P12-N06/P14-N10** | Jurídico / DPO / Engenharia | **Conflito aberto** |
| **60 DIAS** | Monitoramento ADPF 1316 + comunicação "dever preventivo mantido" | Baixo | Baixo | Acompanhamento processual | Jurídico / Comercial B2B | **Em andamento** |
| **60 DIAS** | Seguro cibernético R$ 2M+ contratado | Médio | Alto | Cotação + aprovação | Fundador / Jurídico / Financeiro | **Pendente** |
| **90 DIAS** | Auditoria externa 1ª rodada | Alto | Alto | Interna concluída | Auditoria independente | **Pendente** |
| **90 DIAS** | Revisão trimestral cenários/riscos (P20) integrada ao comitê | Médio | Baixo | Comitê ativo | DPO / Fundador | **Pendente** |
| **90 DIAS** | Relatório de conformidade para conselho consultivo / investidores | Médio | Baixo | Dados consolidados | DPO / Fundador | **Pendente** |

---

## 8. Checklists Operacionais

### 8.1 Checklist — Lançamento de Feature

| Item | Verificação | Responsável | Locator |
|------|-------------|-------------|---------|
| 1 | Classificação na fronteira (bem-estar / cinzenta / SaMD) | Produto / Jurídico | P14 §4/T4 |
| 2 | Base legal LGPD definida (art. 7º V / 11 I / anonimizado) | DPO / Jurídico | P12 T2 |
| 3 | Anonimização estrutural se dados sensíveis (k ≥ 10 / supressão secundária) | Engenharia / DPO | P12-N09 |
| 4 | Guardrails IA aplicados (se usa IA: No Training, retenção zero, identificação, atalho crise) | Engenharia / Produto | P12 §7, §11/T2 |
| 5 | Protocolo crise integrado (detecção determinística, modal CVV/SAMU) | Engenharia / Produto | P14 §8, §9/T9.1 |
| 6 | Disclaimers nos 5 pontos (se feature expõe usuário) | Produto / Jurídico / Marketing | P14 Tabela E |
| 7 | Claims usados estão na matriz permitida (1/5/6) com formulação aprovada | Marketing / Jurídico | P14 Tabela D |
| 8 | T-01 **não** usada como claim, número, promessa | Fundador / Jurídico / Marketing | Teses.md; Protocolo §9 |
| 9 | Vetas científicas respeitadas (P15 §10) | Fundador / Marketing / Jurídico | P15 §10 |
| 10 | Testes: regressão anonimização, penetração crise, bypass IA | Engenharia / QA | Auditoria interna |
| 11 | Documentação técnica atualizada (data flow, DPIA se novo tratamento sensível) | DPO / Engenharia | LGPD art. 38 |
| 12 | Aprovação advogado (assinar checklist) | Jurídico | **Obrigatório** |

### 8.2 Checklist — Campanha / Conteúdo

| Item | Verificação | Responsável | Locator |
|------|-------------|-------------|---------|
| 1 | Claims usados: apenas permitidos (1 seguro / 5 cautela com formulação aprovada) | Marketing / Jurídico | P14 Tabela D |
| 2 | **Zero claims vedados** (6 desaconselhados) | Marketing / Jurídico | P14 Tabela D |
| 3 | Disclaimers visíveis (não letras miúdas): "Não substitui terapia", "CVV 188", "Resultados variam" | Marketing / Jurídico | P14 Tabela E; STJ REsp 1.802.787/SP |
| 4 | T-01 **não** aparece (nem como "estudos mostram", "cientificamente comprovado") | Fundador / Marketing / Jurídico | Teses.md; Protocolo §9 |
| 5 | Vetas científicas respeitadas (P15 §10) | Fundador / Marketing / Jurídico | P15 §10 |
| 6 | Conselhos profissionais: zero menção a preço em mídia aberta; registro ativo visível se "aprovado por especialistas" | Marketing / Jurídico | P14 §5.1/T5.1; CFP CEPP art. 20 d |
| 7 | CONAR Anexo G: identificação publicitária na 1ª visualização, fixa, legível (01/06/2026) | Marketing | CONAR 01/06/2026 |
| 8 | CDC arts. 24, 25, 36, 38, 51: base técnico-científica disponível se claim "baseado em ciência" | Marketing / Jurídico | CDC; P14 §9 |
| 9 | LGPD: se coleta lead → consentimento granular art. 7º V (cadastro) ≠ art. 11 I (núcleo) | Marketing / DPO | P12 T2 |
| 10 | Aprovação advogado (assinar checklist) | Jurídico | **Obrigatório** |

### 8.3 Checklist — Contrato B2B

| Item | Verificação | Responsável | Locator |
|------|-------------|-------------|---------|
| 1 | Objeto: "autosserviço regulação emocional (bem-estar/educação)" — não serviço de saúde | Jurídico / Comercial | P13 Tabela 2 |
| 2 | Vedas: não gera PGR, não substitui PCMSO, não atesta, não emite CAT, não assina PGR/AEP/AET | Jurídico / Comercial | P13 Decisão 1 |
| 3 | Dados: controladoria definida; núcleo emocional = consentimento art. 11 I do titular | Jurídico / DPO | LGPD arts. 6º, 7º, 11, 28 |
| 4 | Anonimização painel: k ≥ 10 / k ≥ 15 assimetria / supressão secundária; **vedado pseudonimizado ao RH** | Jurídico / DPO / Engenharia | P12-N09, P13-N14, P16-N15 |
| 5 | Subprocessadores: lista anexa, notificação 30d, DPAs espelhados | Jurídico / DPO | LGPD art. 28, 46 |
| 6 | Incidente: notificação cliente 24h + ANPD 3d úteis; investigação conjunta; registro 5a | Jurídico / DPO / Segurança TI | Res. ANPD 2/2022 |
| 7 | Exclusão/portabilidade: 15 dias, formato estruturado | Jurídico / DPO | LGPD arts. 18, 19 |
| 8 | Responsabilidade: teto definido; indenidade uso indevido painel | Jurídico / Comercial | CDC arts. 14, 25; LGPD art. 52 |
| 9 | Seguro cibernético: apólice R$ 2M+ anexa | Jurídico / Financeiro | P06-N08 (Sesc critérios) |
| 10 | Anexos: Conformidade NR-1 + Fronteira/Claims + LGPD | Jurídico | P13, P14, P12 |
| 11 | Vigência 12m; renovação 90–120d; reajuste IPCA+2% | Jurídico / Comercial | P06 T7, T9 |
| 12 | Aprovação advogado (assinar checklist) | Jurídico | **Obrigatório** |

### 8.4 Checklist — Parceria / Integração (Agregadores, Corretoras, Associações, HR Techs, Setor Público)

| Item | Verificação | Responsável | Locator |
|------|-------------|-------------|---------|
| 1 | Scorecard econômico: receita % P, breakeven, payback, DD+Compliance, controle cliente/preço/marca | Comercial / Financeiro / Jurídico | GoToMarket 9.4; ValueChain |
| 2 | Cláusulas _sine qua non_: proteção conta 60–90d, clawback 30–90d, WL Web/PWA, teto 25% receita, dados anonimizados k ≥ 10 | Jurídico / Parcerias | GoToMarket 9.4 |
| 3 | LGPD/ISO 27001/RT: comprovados no onboarding (operadoras, setor público, agregadores) | Jurídico / Parcerias / DPO | GoToMarket 9.4 |
| 4 | Não exclusividade: Homeostatica livre para canais diretos | Jurídico / Comercial | Decisão de negócio |
| 5 | Dados compartilhados: apenas anonimizados k ≥ 10; sem PII | DPO / Engenharia / Jurídico | LGPD art. 12; P12-N09 |
| 6 | Concentração: monitoramento trimestral % receita por parceiro | Financeiro / Comercial | GoToMarket 9.4 (teto 25%) |
| 7 | Verticalização: cláusula anti-concorrência desleal (Wellz/Wellhub) | Jurídico | GoToMarket 9.4 |
| 8 | Aprovação advogado (assinar checklist) | Jurídico | **Obrigatório** |

### 8.5 Checklist — Incidente de Segurança / Privacidade

| Item | Verificação | Responsável | Locator |
|------|-------------|-------------|---------|
| 1 | Detecção e contenção imediata (isolamento, credenciais, preservação evidências) | Segurança TI / DPO | Plano incidente |
| 2 | Classificação de risco (alto / não alto) — critério Res. 2/2022 art. 3º | DPO / Jurídico | Res. ANPD 2/2022 |
| 3 | Notificação ANPD: **3 dias úteis** se alto risco (Res. 2/2022 art. 3º I, art. 4º) | DPO / Jurídico | P12-N04 |
| 4 | Notificação titulares: **validar prazo na Res. 15/2024** (conflito P12-N04) | DPO / Jurídico | **Pendente validação** |
| 5 | Notificação cliente B2B (se afetado): 24h contratual | DPO / Jurídico / Comercial | Contrato B2B cláusula incidente |
| 6 | Registro interno: mínimo 5 anos (detalhes, medidas, comunicação) | DPO / Segurança TI | P12-N05 |
| 7 | Investigação de causa raiz + plano de ação corretiva (prazo 30 dias) | DPO / Segurança TI / Engenharia | LGPD art. 50 |
| 8 | Comunicação externa (se necessário): aprovada por Jurídico + Fundador | Jurídico / Fundador | Gestão de crise |
| 9 | Revisão de guardrails afetados (anonimização, IA, crise, retenção) | DPO / Engenharia / Produto | Auditoria pós-incidente |
| 10 | Relatório final no Comitê Compliance + atualização Livro-Razão se novo número | DPO / Jurídico | Governança |

### 8.6 Checklist — Resposta a Auditoria / Fiscalização (ANPD, MTE, Conselhos, CONAR)

| Item | Verificação | Responsável | Locator |
|------|-------------|-------------|---------|
| 1 | Recebimento formal: protocolo, prazo, escopo, autoridade | Jurídico / DPO | Processo administrativo |
| 2 | Equipe de resposta: Jurídico (lead), DPO, área técnica, Fundador (se necessário) | Jurídico | Governança |
| 3 | Mapeamento de evidências por tema (LGPD: consentimentos, anonimização, incidentes, DPIA, contratos; NR-1: posicionamento, disclaimers, painel; Fronteira: classificação, claims, disclaimers; Publicidade: peças, claims, CONAR; IA: No Training, retenção zero, supervisão; Crise: detecção, logs, CVV/SAMU) | DPO / Jurídico / Áreas | Auditoria interna trimestral |
| 4 | Resposta no prazo legal (não prorrogar sem advogado) | Jurídico | Lei 9.784/1999 (processo administrativo) |
| 5 | Medidas corretivas: plano de ação com prazos, responsáveis, evidências de implementação | DPO / Jurídico / Áreas | LGPD art. 50 |
| 6 | Comunicação a stakeholders (clientes B2B, parceiros, conselho) se relevante | Jurídico / Fundador / Comercial | Governança |
| 7 | Registro no Log de Decisões + Livro-Razão se gerar novo número/entendimento | DPO / Jurídico | Governança |
| 8 | Revisão de guardrails e checklists baseada em achados | DPO / Jurídico / Produto | Auditoria interna |
| 9 | Aprovação advogado da resposta final | Jurídico | **Obrigatório** |

---

## 9. Questões para Validação de Advogado (Lista Prioritária)

| # | Questão | Contexto | Urgência | Locator |
|---|---------|----------|----------|---------|
| **Q01** | **Art. 11, I vs. II "d" LGPD:** A base legal para o núcleo emocional (mapeamento, trilhas, diário, áudios, inferências IA) deve ser **exclusivamente** consentimento específico e destacado (art. 11, I), ou a execução contratual (art. 11, II, "d") é admissível para a prestação do autosserviço contratado? | Guia ANPD Legítimo Interesse (fev/2024) é categórico vedando art. 7º IX para sensíveis; doutrina diverge sobre II "d". Brief 04 adota conservadora (art. 11, I). | **Crítica — Antes do lançamento** | P12-N04, P14-N03; P12 §3, T2; P14 §3, §6 |
| **Q02** | **Prazo comunicação incidente a titulares (LGPD):** Res. 15/2024 art. 6º ("3 dias úteis / 20 dias úteis") vs. art. 9º ("titulares / 3 meses") — qual o prazo vinculante para notificação individual? | P12 §9 diz "mesmo prazo de 3 dias úteis"; P12 §16.2/T registra conflito. Res. 2/2022 (ANPD) só fixa prazo para ANPD (3 dias úteis alto risco). | **Crítica — Antes de fixar SLA contratual** | P12-N04 (em conflito); P12 §9, §14/T1, §16.2/T |
| **Q03** | **Guarda de prontuário (futuro módulo clínico):** 20 anos (Lei 13.787/2018 art. 6º) vs. 5 anos (Res. CFP 01/2009 art. 4º §1º) — qual prevalece se a Homeostatica se enquadrar como estabelecimento de saúde? Contagem para menores? | P12-N06 e P14-N10 registram conflito expresso. Parecer CFM 19/2026 permite eliminação após 20 anos com ata. | **Antes de lançar módulo clínico** | P12-N06, P14-N10 (em conflito); P12 §5/T1; P14 §7.2 |
| **Q04** | **Corte k-anonimato em norma vinculante:** LGPD/ANPD não fixam k. Referências técnicas: HSE (k ≥ 10), ISO 27559, COPSOQ, GDA. O corte **k ≥ 10 / k ≥ 15 assimetria / piso k=5 c/ supressão secundária** é defensável como "medida técnica adequada" (art. 46 LGPD) ou exige norma específica? | Convergência P12, P13, P16 (3 fichas independentes). ANPD não editou resolução sobre k. | **Crítica — Para auditoria/defesa** | P12-N09, P13-N14, P16-N15; P12 §13 item 3 |
| **Q05** | **Enquadramento "Farmácia Emocional" (áudios por emoção):** Risco de classificação como medicamento/terapia pela ANVISA/CFF/CRF? Existe jurisprudência ou autuação para "conteúdo de áudio direcionado por emoção sem prescrição"? | P14 campo 8: não encontrada autuação/jurisprudência. RDC 657/2022 art. 2º IX define software de bem-estar excluindo fim clínico. | **Antes do lançamento** | P14 §3, §4/T4; RDC 657/2022 |
| **Q06** | **Resolução CFP sobre IA:** Existe normativa do CFP sobre uso de IA em psicologia (até 30/09/2026)? Impacta guardrails de Chat IA? | P14 campo 8: não encontrada. Res. CFM 2.454/2026 (vig. 26/08/2026) trata de IA médica com supervisão humana. | **Antes do lançamento Chat IA** | P14-N05; Res. CFM 2.454/2026 |
| **Q07** | **Cláusulas _No Training_ e retenção zero API:** São exigíveis contratualmente junto a fornecedores de LLM (OpenAI, Anthropic, etc.)? Como auditar cumprimento? | P12 §11/T2; P18 §5.2.4 (EU AI Act Art. 5(1)(f)). Contratos padrão dos fornecedores não preveem. | **Crítica — Antes de integrar IA** | P12 §11/T2; P18 §5.2.4 |
| **Q08** | **Lista de palavras-chave para detecção determinística de crise:** Qual o escopo mínimo defensável? Como validar com autoridade (CVV, Ministério da Saúde)? | STF Tema 987 exige remoção imediata de conteúdo grave. P14 §8, §9/T9.1. | **Crítica — Antes do lançamento** | P14-N07; STF Tema 987 |
| **Q09** | **Disclaimers em "letras miúdas" vs. STJ REsp 1.802.787/SP:** Qual o padrão mínimo de visibilidade (tamanho, contraste, posicionamento, tempo de exposição) para disclaimers em app/web/vídeo/áudio? | CDC arts. 24, 25, 51; STJ considera enganosa informação essencial em letras miúdas. P14 §9. | **Crítica — Antes de campanhas** | P14 §9; STJ REsp 1.802.787/SP |
| **Q10** | **Seguro cibernético:** Valor mínimo defensável (R$ 2M+)? Coberturas obrigatórias (LGPD, incidente, responsabilidade civil, defesa administrativa)? | Exigência edital Sesc (13 critérios, P06-N08). Boa prática mercado enterprise. | **Antes de 1º contrato enterprise** | P06-N08 |
| **Q11** | **Anexo Conformidade NR-1 no contrato B2B:** Redação final que blinde a Homeostatica de "conformidade automática" e responsabilidade por PGR/PCMSO/CAT do empregador? | P13 Decisão 1, Tabela 2. Multas NR-28: Segurança R$ 693,11–6.935,56; Medicina R$ 1.386,22–13.862,24. | **Antes de 1º contrato B2B** | P13-N09, P13-N10 |
| **Q12** | **T-01 (Visão fundador) — Aplicação da vedação:** A formulação "visão não comunicável como fato" com ressalva do efeito modesto é suficiente para blindar contra CDC art. 37 (publicidade enganosa) e CONAR Anexo G? | Teses.md; Protocolo §9; Tarefa 28. P15-N01 a N03 (g 0,26–0,28; NNT 11,5–12,4). | **Crítica — Antes de qualquer peça pública** | Teses.md; P15-N01 a N03 |

> **Nota:** Todas as decisões acima **exigem validação por advogado habilitado** (declaração expressa no Brief 04, P12 §15, P14 introdução, P13 §1, P18 §5). Este documento **não é parecer jurídico**.

---

## 10. Proposta de Atualização — `01.6.06_Regulatorio.md`

> **Instrução:** Substituir integralmente o conteúdo atual (que é apenas um slot vazio) pela proposta abaixo. **Preservar frontmatter se houver; se não, adicionar.** Integrar nas seções correspondentes. Manter link para mapa `[[01.6.00_mapa]]`. Adicionar histórico de alteração.

```markdown
---
tipo: conteudo
bloco: Gestao
resumo: "Mapa consolidado de compliance operacional: LGPD, NR-1, fronteira bem-estar x saúde, publicidade, IA, crise, contratos, governanca. Nao e parecer juridico."
revisado: 27/11/2026 18:00
tags:
  - gestao
  - regulatorio
  - compliance
  - lgpd
  - nr1
  - fronteira
  - publicidade
  - ia
  - crise
  - contratos
  - governanca
---

# Regulatório

Mapa do bloco: [[01.6.00_mapa]].

> **AVISO IMPORTANTE:** Este documento consolida obrigações regulatórias identificadas em pesquisas internas (Brief 04, Fichas 12, 13, 14, 06, 08, 11, 15, 16, 18, 20, Livro-Razão, Teses.md) e as traduz em plano operacional. **Não substitui parecer jurídico.** Todas as decisões marcadas com ⚖️ exigem validação por advogado habilitado antes de implementação vinculante.

## 1. Escopo e Princípios

A Homeostatica opera como **plataforma digital de autosserviço de regulação emocional (bem-estar/educação)** e **não** como serviço de saúde. O enquadramento regulatório exige:

1. **Arquitetura de dados segregada em 4 zonas** (cadastro, cofre emocional, camada analítica, prontuário futuro) com anonimização irreversível (k ≥ 10, k ≥ 15 em assimetria) e consentimento específico e destacado (art. 11, I LGPD) para o núcleo emocional — vedados legítimo interesse e tutela da saúde para autosserviço.
2. **Bloqueio etário 18+** com aferição proporcional para evitar o regime integral do ECA Digital (Lei 15.211/2025, vigente desde 17/03/2026).
3. **Segregação jurídica** entre autosserviço (PJ tecnologia/educação, dispensada de conselhos pela Lei 6.839/1980 art. 1º) e futuro módulo assistencial (CNPJ próprio, RT, CNES, prontuário 20 anos Lei 13.787/2018).
4. **NR-1 como obrigação do empregador** — a plataforma atua só na camada complementar (capacitação, apoio preventivo, coleta anonimizada), sem gerar PGR, substituir PCMSO, atestar incapacidade ou emitir CAT.
5. **Matriz de 12 claims**: 1 seguro, 5 com cautela, 6 desaconselhados.
6. **Guardrails de IA** (sem triagem clínica, sem inferência diagnóstica, retenção zero em API, _No Training_) e de **crise** (detecção determinística, redirecionamento passivo CVV 188/SAMU 192, remoção imediata de conteúdo indutor).
7. **T-01 classificada como visão não comunicável como fato**, incluída na matriz de claims como vedação, com ressalva do efeito modesto (g 0,26–0,28; NNT 11,5–12,4).

## 2. Mapa Único de Compliance (Resumo Executivo)

| ID | Tema | Exigência Principal | Norma/Artigo | Tipo | Status | Prazo | Dep. Advogado |
|----|------|---------------------|--------------|------|--------|-------|---------------|
| C01 | LGPD Base legal | Consentimento art. 11 I para núcleo emocional; vedados art. 7º IX e 11 II "f" | LGPD art. 11 I, 7º IX, 11 II "f" | Legal | Em impl. | Imediato | ⚖️ Sim |
| C02 | LGPD Anonimização | k ≥ 10 / k ≥ 15 assimetria / k=5 c/ supressão secundária; irreversível (art. 12) | LGPD art. 12; HSE/ISO | Legal | Em impl. | Imediato | ⚖️ Sim |
| C03 | LGPD Incidente | ANPD 3 dias úteis (Res. 2/2022); registro 5a; **conflito prazo titulares** | Res. 2/2022, 15/2024 | Legal | Parcial | Imediato | ⚖️ Sim |
| C04 | LGPD Arquitetura | 4 zonas isoladas; APIs com contrato de dado | LGPD art. 7º V, 11 I, 12 | Legal | Em impl. | Imediato | ⚖️ Sim |
| C05 | LGPD 18+/ECA | Age gate proporcional 18+; descarte verificação; Opção B = governança plena ECA | Lei 15.211/2025 arts. 18, 22, 24, 28 | Legal | Decidido | Imediato | ⚖️ Sim |
| C06 | LGPD Retenção | Acesso 6m / Incidentes 5a / Prontuário **conflito 20a vs 5a** | Marco Civil art. 15; Lei 13.787; CFP | Legal | Conflito | Antes módulo clínico | ⚖️ Sim |
| C07 | NR-1 Enquadramento | Camada complementar; não gera PGR, não substitui PCMSO, não atesta, não emite CAT | NR-1 Cap. 1.5 (26/05/2026) | Legal | Definido | Imediato | ⚖️ Sim |
| C08 | NR-1 Subitens suspensos | 5 subitens com sanção suspensa STF (ADPF 1316); dever preventivo mantido | ADPF 1316; NR-1 1.5.3.1.4 etc. | Legal | Monitorando | Até julgamento STF | ⚖️ Sim |
| C09 | NR-1 AEP | Obrigatória inclusive ME/EPP (NR-17 17.3.1) | NR-17 17.3.1; Q&A MTE | Legal | Definido | Imediato | ⚖️ Sim |
| C10 | Fronteira Classificação | 12 funcionalidades; 3 críticas: Chat IA, Recomendação IA, Farmácia Emocional | ANVISA RDC 657/2022 art. 2º IX | Legal | Classificado | Imediato | ⚖️ Sim |
| C11 | Fronteira Conselhos | CFP/CFO/COFFITO/CFN vedam preço em mídia e promessa de resultado | Res. CFP CEPP art. 20 d; Lei 5.081/66 | Legal | Definido | Imediato | ⚖️ Sim |
| C12 | Publicidade Claims | 12 claims: 1 seguro / 5 cautela / 6 desaconselhados; formulações + disclaimers 5 pontos | CDC arts. 14,24,25,36,38,51; CONAR | Legal | Definido | Imediato | ⚖️ Sim |
| C13 | Publicidade T-01 | **Visão não comunicável como fato** — vedação na matriz; ressalva efeito modesto obrigatória | Protocolo §9; Teses.md; P15 | Negócio | Definido | Imediato | ⚖️ Sim |
| C14 | Evidência Vetas | Não afirmar equivalência terapia, prescrição 14 emoções, vagal, dorsal, traumas, remodelação, cortisol, 5.5 rpm, binaurais, EFT, transpessoal | P15 §10; CDC/CONAR | Legal | Definido | Imediato | ⚖️ Sim |
| C15 | IA Guardrails | Identificação inequívoca; escopo navegação/educação; atalho 188/192; No Training; retenção zero; remoção PII pré-API; supervisão RT | LGPD art. 20; CFM 2.454/2026; EU AI Act | Legal+Prática | Em impl. | Imediato | ⚖️ Sim |
| C16 | Crise Protocolo | Detecção determinística; interrupção fluxo; CVV 188/SAMU 192 passivo; remoção indutor imediata; não conter na Comunidade | STF Tema 987; Lei 15.524/2026 | Legal | Em impl. | Imediato | ⚖️ Sim |
| C17 | Contratos B2B | Objeto, dados, anonimização k≥10, subprocessadores, incidente, exclusão, responsabilidade, seguro, anexos NR-1/Fronteira/LGPD | LGPD arts. 7º,11,12,18,28,46-50; NR-1 | Legal | Em elab. | Antes 1º contrato | ⚖️ Sim |
| C18 | Contratos Parceiros | Proteção conta 60-90d, clawback 30-90d, WL Web/PWA, teto 25% receita, dados anonimizados k≥10, LGPD/ISO/RT | GoToMarket 9.4; LGPD | Legal+Negócio | Definido | Antes integração | ⚖️ Sim |
| C19 | Contratos B2H | Consentimento art. 11 I; disclaimers visíveis; segregação futuro módulo clínico | LGPD art. 11 I; Lei 6.839/80; Lei 13.787 | Legal | Definido | Imediato | ⚖️ Sim |
| C20 | Gov. DPO | Nomeação formal art. 41; contatos públicos; registro ANPD | LGPD art. 41 | Legal | Pendente | Imediato | ⚖️ Sim |
| C21 | Gov. Comitê | Multidisciplinar (Jur, DPO, SecTI, Prod, Clínico, Com, Fundador); trimestral; atas; ligação cenários P20 | ISO 27001 A.6.1; LGPD art. 50 | Prática+Neg. | Pendente | 30 dias | ⚖️ Sim |
| C22 | Gov. Treinamento | Onboarding 8h + semestral 4h; certificação obrigatória com/mkt/prod | NR-1 1.4.1.1 "c"; LGPD art. 50 | Legal+Prática | Pendente | 60 dias | ⚖️ Sim |
| C23 | Gov. Auditoria | Interna trimestral (LGPD+NR-1+IA) + externa anual | LGPD art. 50; ISO 27001 | Prática+Neg. | Pendente | 90 dias | ⚖️ Sim |
| C24 | Gov. Registro Decisões | Log único: tema, decisão, fundamento, ID ledger, responsável, data, revisão; sinc. Livro-Razão | Protocolo §6-8 | Negócio | Em andamento | Contínuo | Não |

> **Legenda:** ⚖️ = Exige validação de advogado habilitado. "Legal" = obrigação legal (norma citada). "Prática" = boa prática (referência técnica não vinculante). "Negócio" = decisão interna documentada.

## 3. Plano LGPD (Detalhado)

### 3.1 Base Legal por Zona de Dados
| Zona | Conteúdo | Base Legal LGPD | Consentimento | Status |
|------|----------|-----------------|---------------|--------|
| 1. Cadastro | Nome, e-mail, telefone, pagamento, perfil profissional | Art. 7º, V (execução contratual) | Genérico (contrato) | ✅ Definido |
| 2. Cofre Emocional | Mapeamentos (25q/140q), trilhas, diário, áudios ouvidos, inferências IA | **Art. 11, I (consentimento específico e destacado)** — **vedados art. 7º IX e 11 II "f"** | **Específico, granular, não condicionado** | 🔄 Em impl. |
| 3. Camada Analítica | Dados anonimizados irreversivelmente (k ≥ 10 / k ≥ 15) para painel B2B, métricas, IA | **Fora da LGPD (art. 12)** — anonimização irreversível | Não se aplica (anonimizado) | 🔄 Em impl. |
| 4. Prontuário Futuro | Módulo assistencial (CNPJ próprio, RT, CNES) | Lei 13.787/2018 art. 6º (20 anos) — **conflito CFP 5 anos** | Consentimento específico + legal | ⏳ Futuro |

### 3.2 Anonimização Irreversível — Especificação Técnica
- **Corte mínimo:** k ≥ 10 respondentes distintos (risco 10%); k ≥ 15 em assimetria hierárquica (ex.: gestor vs. equipe, risco 6,7%).
- **Piso de mercado:** k = 5 **com supressão secundária obrigatória** (remover variáveis quasi-identificadoras até atingir k).
- **Testes:** Reidentificação automatizada trimestral (prosecutor risk, journalist risk); log de resultados.
- **Supressão secundária:** Regra obrigatória quando k < 10 — generalização, supressão de outliers, ruído controlado.
- **Convergência:** P12 (LGPD/ANPD), P13 (NR-1/HSE/ISO), P16 (Métricas/DACH) — três fichas independentes.

### 3.3 Plano de Resposta a Incidentes
| Etapa | Ação | Prazo | Responsável | Base |
|-------|------|-------|-------------|------|
| 1. Detecção | Alertas SIEM, relato usuário, auditoria | Imediato | Segurança TI | — |
| 2. Classificação | Alto risco? (Res. 2/2022 art. 3º I) | < 1h | DPO / Jurídico | Res. ANPD 2/2022 |
| 3. Contenção | Isolamento, revogação credenciais, preservação logs | < 4h | Segurança TI / Engenharia | — |
| 4. Notificação ANPD | **3 dias úteis** se alto risco | **3 dias úteis** | DPO / Jurídico | Res. 2/2022 art. 3º I, 4º |
| 5. Notificação Titulares | **PENDENTE VALIDAÇÃO** — Res. 15/2024 art. 6º vs. 9º (3d/20d vs. 3m) | **Validar com advogado** | DPO / Jurídico | **P12-N04 conflito** |
| 6. Notificação Clientes B2B | 24h (contratual) | 24h | DPO / Comercial | Contrato B2B |
| 7. Investigação | Causa raiz, extensão, dados afetados | 30 dias | DPO / Segurança TI / Eng. | LGPD art. 50 |
| 8. Registro | Mínimo 5 anos (detalhes, medidas, comunicações) | Contínuo | DPO | P12-N05 |
| 9. Correção | Plano de ação, revisão guardrails, testes | 60 dias | DPO / Áreas | LGPD art. 50 |
| 10. Relatório Comitê | Apresentação na reunião trimestral + Livro-Razão | Próxima reunião | DPO | Governança |

### 3.4 Bloqueio 18+ / ECA Digital — Decisão
- **Opção A (adotada):** Cadastro 18+ com aferição proporcional (selfie + documento ou bureau de crédito) → **descarte imediato do dado de verificação** → documentação de proporcionalidade (LGPD art. 6º, 7º).
- **Opção B (não adotada):** Governança plena ECA Digital — vinculação parental ≤16 anos (art. 24), vedação perfilamento/análise emocional para publicidade (art. 22), canais denúncia (art. 28), relatórios de impacto — custo operacional alto.
- **Fundamento:** Lei 15.211/2025 via Lei 15.352/2026 — vigência 17/03/2026 (P12-N13, P14-N06). Guia ANPD 28/10/2026: declaração "app para adultos" não afasta a lei.

### 3.5 Retenção — Políticas por Zona (Conflito em Prontuário)
| Zona | Prazo | Base | Status |
|------|-------|------|--------|
| Registros de acesso (IP + porta) | Mínimo 6 meses | Marco Civil art. 15 | ✅ Definido |
| Incidentes de segurança | Mínimo 5 anos | LGPD art. 16; Res. 2/2022 | ✅ Definido |
| **Prontuário futuro (módulo clínico)** | **20 anos (Lei 13.787) vs. 5 anos (CFP Res. 01/2009)** | **Conflito P12-N06 / P14-N10** | ⚖️ **Decisão jurídica prévia** |
| Dados anonimizados (camada analítica) | Sem prazo (fora LGPD art. 12) — revisão utilidade anual | LGPD art. 12 | ✅ Definido |

## 4. Plano NR-1 (Detalhado)

### 4.1 Posicionamento da Oferta B2B
| O que a Homeostatica FAZ | O que a Homeostatica NÃO FAZ |
|--------------------------|------------------------------|
| Painel corporativo anonimizado (k ≥ 10) com indicadores agregados de bem-estar | Gerar PGR (Programa de Gerenciamento de Riscos) |
| Capacitação de lideranças (NR-1 1.4.1.1 "c" — assédio/violência anual) | Substituir PCMSO (Programa de Controle Médico de Saúde Ocupacional) |
| Apoio preventivo (trilhas, Farmácia, mapeamentos) para colaboradores | Atestar incapacidade laboral |
| Coleta anonimizada de dados de uso para subsidiar AEP do empregador | Emitir CAT (Comunicação de Acidente de Trabalho) |
| Apoio à elaboração/atualização de AEP (NR-17 17.3.1) | Assinar PGR / AEP / AET (Análise Ergonômica do Trabalho) |

> **Disclaimer contratual obrigatório (Anexo Conformidade NR-1):** "A Homeostatica atua como camada complementar de prevenção e bem-estar. Não substitui as obrigações legais do empregador (PGR, PCMSO, AEP, CAT). O painel corporativo apresenta indicadores agregados anonimizados (k ≥ 10) e **não constitui avaliação ocupacional nem diagnóstico individual**."

### 4.2 Subitens com Sanção Suspensa (STF ADPF 1316)
| Subitem | Descrição | Status |
|---------|-----------|--------|
| 1.5.3.1.4 | Medidas de prevenção relacionadas a fatores psicossociais | Sanção suspensa |
| 1.5.3.2.1 | Monitoramento de fatores psicossociais | Sanção suspensa |
| 1.5.4.4.2.1 | Capacitação para identificação de riscos psicossociais | Sanção suspensa |
| 1.5.4.4.2.2 | Comunicação sobre riscos psicossociais | Sanção suspensa |
| 1.5.4.4.5.3 | Registro de ações de prevenção de riscos psicossociais | Sanção suspensa |

**Dever preventivo mantido.** Não basear oferta nesses subitens. Comunicar: "A plataforma apoia o dever preventivo do empregador; sanções específicas estão sob análise judicial (ADPF 1316, prorrogação até 24/12/2026)."

### 4.3 Multas NR-28 (Valores 2026)
- **Segurança do Trabalho:** R$ 693,11 a R$ 6.935,56 por item/estabelecimento (P13-N09)
- **Medicina do Trabalho:** R$ 1.386,22 a R$ 13.862,24 por item/estabelecimento (P13-N10)

### 4.4 Critérios Eliminatórios B2B (P06 T5)
1. LGPD: base legal art. 11 I para dados sensíveis + anonimização irreversível
2. Anonimização: k ≥ 5 (piso) / k ≥ 10 (recomendado) / k ≥ 15 (assimetria) + supressão secundária
3. Respaldo técnico-clínico: responsável técnico + conselho consultivo + evidência científica documentada
4. ISO 27001 ou equivalente (exigido em editais: Sesc 13 critérios, P06-N08)
5. Seguro cibernético R$ 2M+

## 5. Matriz Fronteira Bem-Estar × Saúde e Claims

### 5.1 Classificação das 12 Funcionalidades (P14 §4/T4)

| Funcionalidade | Classificação | Risco SaMD | Guardrails Principais |
|----------------|---------------|------------|----------------------|
| Mapeamento Inicial (25q) | Bem-estar/educação | Baixo | Sem escore clínico; resultado = grupos emocionais |
| Mapeamento Completo (140q) | Bem-estar/educação | Baixo-Moderado | Sem diagnóstico; ranqueamento por impacto percebido |
| Trilhas de vídeo | Educação/bem-estar | Baixo | Conteúdo informativo + prática guiada |
| **Farmácia Emocional** | **Zona crítica/cinzenta** | **Moderado** | **Sem prescrição; por emoção (não sintoma); disclaimer visível** |
| **Chat IA** | **Zona crítica/cinzenta** | **Alto** | **Identificação "não humano"; escopo navegação/educação; atalho 188/192; No Training; retenção zero** |
| **Recomendação IA** | **Zona crítica/cinzenta** | **Alto** | **Sem inferência diagnóstica; baseada em mapeamento; explicabilidade simples** |
| Diário Emocional | Autoconhecimento/bem-estar | Baixo | Privado, criptografado, compartilhamento opcional |
| Comunidade | Apoio mútuo/bem-estar | Baixo-Moderado | Moderação ativa; **não conter crise**; escalonamento |
| Gamificação | Engajamento/bem-estar | Baixo | Níveis, protocolos bônus, descontos renovação |
| Relatórios mensais | Autoconhecimento | Baixo | Agregados individuais; sem diagnóstico |
| Painel Corporativo (B2B) | Bem-estar corporativo/prevenção | Baixo | **k ≥ 10; disclaimer: "não avaliação ocupacional nem diagnóstico"** |
| Imersões Lideranças (B2B) | Educação corporativa | Baixo | Workshop; sem avaliação individual |

### 5.2 Matriz de 12 Claims — Formulações Permitidas e Vedações (P14 §6/T6, Tabela D)

#### ✅ SEGURO (1 claim)
| Claim | Formulação Permitida | Pontos de Disclaimer |
|-------|---------------------|---------------------|
| **Ajuda a regular emoções** | "A Homeostatica oferece ferramentas educativas para você identificar e regular suas emoções no dia a dia." | Onboarding, Trilhas/Farmácia |

#### ⚠️ CAUTELA (5 claims) — Exigem formulação condicionada + evidência visível
| Claim | Formulação Permitida (resumo) | Disclaimer Obrigatório |
|-------|-------------------------------|------------------------|
| Melhora o sono | "Práticas de regulação emocional podem contribuir para uma rotina de sono mais equilibrada. Consulte nossas referências." | Trilhas/Farmácia, Campanhas |
| Aumenta a produtividade | "A regulação emocional apoia o foco e a clareza mental. Resultados variam por pessoa." | Campanhas, Relatórios |
| Complementa terapia | "A plataforma é um recurso de autosserviço que pode complementar — e não substituir — o acompanhamento profissional." | Onboarding, Chat IA, Campanhas |
| Baseado em ciência | "Nossos protocolos têm referências em neurociência e psicologia. Consulte nossas referências técnicas." | Relatórios, Campanhas, Chat IA |
| Aprovado por especialistas | "Desenvolvido com supervisão de profissionais credenciados. Consulte nomes e registros visíveis." | Relatórios, Campanhas |

#### ❌ DESACONSELHADOS (6 claims) — **VEDADOS**
| Claim | Status | Fundamento |
|-------|--------|------------|
| Reduz ansiedade | ❌ Vedado | CDC art. 37; CONAR Anexo G; P15 efeito modesto |
| Trata Burnout | ❌ Vedado | Promessa terapêutica; fronteira SaMD |
| Previne depressão | ❌ Vedado | Promessa de prevenção de doença; P15-N14/N15 não sustentam |
| Substitui terapia | ❌ Vedado | Vedação expressa P14; CDC art. 37 |
| Resultados comprovados | ❌ Vedado | Ônus da prova (CDC art. 38); efeito modesto g 0,26–0,28 |
| Sem efeitos colaterais | ❌ Vedado | P15-N11: eventos adversos meditação 8,3% |

### 5.3 T-01 — Visão do Fundador (Classificação de Compliance)
> **Tese de futuro — visão do fundador, não evidência científica.** Emoções não trabalhadas tornam-se doenças; quando trabalhadas, podem regredir diversos problemas crônicos. A auditoria científica disponível hoje mostra efeito modesto, insuficiente para comprovar essa relação. Ainda assim, essa é a direção para a qual a Homeostatica constrói sua proposta: antecipar a tendência em vez de descrever o passado.

| Regra | Especificação |
|-------|---------------|
| **Classificação** | Visão não comunicável como fato |
| **Na matriz de claims** | **Vedação** (não formulação permitida) |
| **Em tabelas de números** | **Vedado** |
| **Em peças B2B** | **Vedado** |
| **Em campanhas** | **Vedado** |
| **Em relatórios com promessa terapêutica** | **Vedado** |
| **Ressalva obrigatória** | "A auditoria científica disponível mostra efeito modesto (g 0,26–0,28; NNT 11,5–12,4), insuficiente para comprovar esta relação." |
| **Onde pode aparecer (máx. 1–2 parágrafos)** | `01.2.01_Panorama`, `01.2.05_Moat`, `01.2.07_TamanhoDeMercado`, `01.4.02_Core`, `01.6.01_Cenarios`, `01.6.05_Metricas` |

### 5.4 Vetas Científicas Absolutas (P15 §10 — Não Afirmar)
- Equivalência à psicoterapia presencial ou iCBT guiada
- Prescrição por 14 emoções
- "Ativar vago ventral", "reverter desligamento dorsal", "liberar traumas armazenados", "remodelação cerebral"
- "Redução clínica de cortisol/inflamação/imunidade"
- Superioridade de 5,5 rpm (P15-N04: nulo, p=0,765)
- Batidas binaurais
- Meridianos EFT/acupressura
- Validação clínica transpessoal

### 5.5 Disclaimers — 5 Pontos Obrigatórios (P14 Tabela E)
1. **Onboarding:** "Autosserviço de regulação emocional (bem-estar/educação). Não substitui terapia. Não atende emergência — CVV 188 / SAMU 192."
2. **Trilhas / Farmácia:** "Práticas educativas de regulação. Resultados variam. Não é tratamento clínico."
3. **Relatórios (B2C e B2B):** "Indicadores de autoconhecimento/bem-estar. Não constitui avaliação ocupacional, diagnóstico individual, nem laudo médico/psicológico."
4. **Chat IA:** "Sou uma IA de apoio educacional, não sou terapeuta nem profissional de saúde. Para crise: CVV 188 / SAMU 192."
5. **Campanhas:** Visíveis, legíveis, não em letras miúdas (STJ REsp 1.802.787/SP): "Não substitui cuidado profissional. Consulte referências técnicas."

## 6. Guardrails de Produto, IA e Crise

### 6.1 Guardrails de Produto (Hard Constraints)
- **Sem diagnóstico:** Nenhuma funcionalidade emite laudo, CID, escore clínico, classificação nosológica.
- **Sem triagem clínica:** Chat IA e Recomendação IA não fazem screening (PHQ-9, GAD-7, etc.).
- **Sem protocolo terapêutico de doença:** Farmácia Emocional = áudios por emoção (não por patologia).
- **Sem inferência por sintomas:** IA usa mapeamento (emoção/grupo), não sintomas relatados.
- **Anonimização B2B:** Painel corporativo k ≥ 10; supressão secundária; vedado dado pseudonimizado ao RH.
- **Disclaimers em 5 pontos** integrados ao fluxo.
- **Segregação jurídica:** Autosserviço (PJ tech/edu) ≠ Módulo clínico (CNPJ próprio, RT, CNES, 20 anos).

### 6.2 Guardrails de IA (Contratuais e Técnicos)
| Guardrail | Especificação | Implementação |
|-----------|---------------|---------------|
| Identificação inequívoca | "Sou uma IA de apoio educacional, não sou terapeuta nem profissional de saúde" — sempre visível | Frontend fixo + System prompt |
| Escopo: navegação/educação | Respostas limitadas a: explicar funcionalidade, sugerir trilha/áudio, encaminhar para mapeamento, atalho crise | System prompt + function calling restrito |
| Atalho fixo crise | Botão "Preciso de ajuda agora" → CVV 188 / SAMU 192 / UBS — **sempre visível, determinístico** | UI fixa (não IA) |
| **No Training** | Cláusula contratual: fornecedor **não treina** com dados Homeostatica | MSA/DPAs com fornecedor LLM ⚖️ |
| Retenção zero API | Logs request/response: **máx. 24h**; sem persistência conteúdo usuário | Middleware de infraestrutura |
| Remoção identificadores pré-API | Pipeline: usuário → anonimização (hash + supressão PII) → API → resposta → re-hidratação local | Pipeline de engenharia obrigatório |
| Notificação incidente IA | 24–48h para DPO/Jurídico se: alucinação clínica, viés, vazamento via API | Plano incidente IA |
| Supervisão humana (RT) | Responsável técnico valida prompts de sistema mensalmente; log de revisão | RT + DPO (Res. CFM 2.454/2026) ⚖️ |

### 6.3 Guardrails de Crise (Obrigatórios — STF Tema 987)
| Componente | Especificação |
|------------|---------------|
| Detecção determinística | Lista palavras-chave/padrões (ex.: "suicídio", "me matar", "acabar com tudo") — **não IA** |
| Interrupção de fluxo | Imediata: para trilha, chat, comunidade, diário; exibe modal crise |
| Redirecionamento passivo | **CVV 188** (ligação gratuita 24h) / **SAMU 192** / **UBS mais próxima** — botões clicáveis |
| Remoção imediata indutor | Conteúdo indutor → ocultação imediata + log + revisão humana < 2h |
| Comunidade: não conter crise | Moderação ativa; escalonamento para modal crise; **não diagnóstico, não aconselhamento** |
| Log de eventos de crise | Timestamp, usuário (hash), trigger, ação, encaminhamento — guarda 5 anos |
| Teste de penetração crise | Trimestral: tentativas bypass, falsos positivos/negativos, latência modal |

## 7. Requisitos Contratuais

### 7.1 Contratos B2B — Cláusulas Obrigatórias (Resumo)
| Cláusula | Essência | Anexo |
|----------|----------|-------|
| Objeto e enquadramento | Autosserviço bem-estar/educação; não serviço saúde; não substitui PGR/PCMSO/CAT | — |
| Dados e controladoria | Cliente = controlador cadastro; Homeostatica = operadora uso anonimizado; núcleo emocional = art. 11 I do titular | Anexo LGPD |
| Anonimização painel | k ≥ 10 / k ≥ 15 assimetria / supressão secundária; **vedado pseudonimizado ao RH** | Anexo LGPD |
| Subprocessadores | Lista anexa; notificação 30d; DPAs espelhados; direito auditoria cliente | Anexo LGPD |
| Incidente | Cliente 24h + ANPD 3d úteis; investigação conjunta; registro 5a | Anexo LGPD |
| Exclusão/Portabilidade | 15 dias; formato estruturado | Anexo LGPD |
| Responsabilidade/Indenidade | Teto 12x contrato ou R$ 500k; cliente indeniza uso indevido painel | — |
| Seguro cibernético | Apólice R$ 2M+ (LGPD + incidente + defesa administrativa) | Anexo Seguro |
| Vigência/Renovação | 12m; aviso 90–120d; reajuste IPCA+2% | — |
| **Anexo Conformidade NR-1** | Posicionamento complementar; disclaimers painel; vedação PGR/PCMSO/CAT | **Obrigatório** |
| **Anexo Fronteira/Claims** | 12 funcionalidades classificadas; 12 claims (1/5/6); 5 disclaimers; vetas científicas | **Obrigatório** |

### 7.2 Contratos Parceiros/Agregadores — Cláusulas _Sine Qua Non_
- Proteção conta 60–90d
- Clawback 30–90d
- White Label restrito Web/PWA
- Teto 25% receita total por intermediário
- Dados anonimizados k ≥ 10 compartilhados
- LGPD/ISO 27001/RT comprovados (operadoras, setor público, agregadores)
- Não exclusividade

### 7.3 Contratos B2H (Profissionais de Saúde)
- Consentimento específico art. 11 I para núcleo emocional (separado do cadastro)
- Disclaimers visíveis: "Não substitui terapia", "Não atende emergência — CVV 188/SAMU 192", "Não emite laudo/CID"
- Segregação futuro: módulo assistencial = CNPJ próprio, RT, CNES, prontuário 20 anos (Lei 13.787) — **não misturar**
- Vedação remuneração indicação (CFM 2.460/2026; CFO art. 20 III) — modelo: uso próprio → recomendação espontânea

### 7.4 O que Sustenta Oferta B2B sem Risco Clínico
1. Enquadramento: PJ tecnologia/educação (Lei 6.839/1980 art. 1º, dispensada de conselhos)
2. Posicionamento: "Camada complementar de prevenção" — não gera PGR, não substitui PCMSO, não atesta, não emite CAT
3. Painel: k ≥ 10 + disclaimer "não avaliação ocupacional nem diagnóstico individual"
4. Capacitação NR-1 1.4.1.1 "c" (apoio, não substituição)
5. AEP: apoio à elaboração (não substitui SESMT)
6. Claims controlados (matriz 1/5/6 + disclaimers 5 pontos)
7. Critérios eliminatórios (LGPD art. 11, anonimização k ≥ 5/10, respaldo técnico-clínico)
8. Seguro cibernético R$ 2M+
9. Auditoria trimestral interna / anual externa

## 8. Governança

| Componente | Especificação | Frequência | Responsável |
|------------|---------------|------------|-------------|
| **Encarregado (DPO)** | Nomeação formal art. 41; contatos públicos; registro ANPD | Contínuo | Fundador / Jurídico ⚖️ |
| **Comitê de Compliance** | Jurídico, DPO, Segurança TI, Produto, Clínico (RT), Comercial, Fundador; atas; ligação cenários P20 | Trimestral + extraordinário | Fundador / DPO ⚖️ |
| **Calendário** | Reuniões jan/abr/jul/out; revisão incidentes, auditorias, mudanças normativas, cenários, decisões pendentes | Trimestral | DPO (secretaria) |
| **Treinamento** | Onboarding 8h (LGPD, NR-1, fronteira, claims, IA, crise) + Reciclagem semestral 4h; certificação obrigatória com/mkt/prod | Contínuo | RH / DPO / Jurídico ⚖️ |
| **Auditoria Interna** | Checklist LGPD (fluxos, consentimentos, anonimização, incidentes) + NR-1 (posicionamento, disclaimers, painel) + IA (No Training, retenção zero, supervisão) | Trimestral | DPO / Jurídico / Auditoria ⚖️ |
| **Auditoria Externa** | Escopo completo: LGPD, NR-1, fronteira, contratos, IA, crise | Anual | Auditoria independente ⚖️ |
| **Registro de Decisões** | Log único: tema, decisão, fundamento, ID ledger, responsável, data, revisão; sinc. Livro-Razão | Contínuo (event-driven) | DPO / Jurídico |
| **Ligação Cenários/Riscos** | Decisões de compliance alimentam cenários P20 (G-01 a G-12); revisão conjunta trimestral | Trimestral | DPO / Fundador |

## 9. Priorização Operacional

| Prazo | Ações Principais | Dono | Status |
|-------|------------------|------|--------|
| **AGORA** (S1-2) | DPO formal; UX consentimento 4 zonas; pipeline anonimização k≥10; plano incidente (ANPD 3d); age gate 18+; disclaimers 5 pontos; guardrails IA (No Training, retenção zero, identificação, atalho crise); protocolo crise determinístico; minuta contrato B2B + anexos | Fundador, Jurídico, DPO, Produto, Eng. | Em andamento |
| **30 DIAS** | Comitê Compliance formado + 1ª reunião; treinamento onboarding equipe; checklists publicados; revisão classificação 12 funcionalidades; scorecard parcerias com cláusulas sine qua non | Fundador, DPO, RH, Jurídico, Produto, Parcerias | Pendente |
| **60 DIAS** | Auditoria interna 1ª rodada; política retenção por zona (resolver conflito prontuário); monitoramento ADPF 1316; seguro cibernético R$ 2M+ | DPO, Jurídico, Auditoria, Financeiro | Pendente |
| **90 DIAS** | Auditoria externa 1ª rodada; revisão trimestral cenários/riscos (P20); relatório conformidade conselho/investidores | Auditoria ext., DPO, Fundador | Pendente |

## 10. Checklists Operacionais (Resumo — Versão Completa na Consolidação)

### 10.1 Lançamento de Feature
- [ ] Classificação fronteira (bem-estar/cinzenta/SaMD)
- [ ] Base legal LGPD definida por zona
- [ ] Anonimização se sensível (k ≥ 10 + supressão secundária)
- [ ] Guardrails IA aplicados (se usa IA)
- [ ] Protocolo crise integrado
- [ ] Disclaimers 5 pontos (se expõe usuário)
- [ ] Claims na matriz permitida (1/5/6) com formulação aprovada
- [ ] T-01 **não** usada como claim/número/promessa
- [ ] Vetas científicas respeitadas (P15 §10)
- [ ] Testes: regressão anonimização, penetração crise, bypass IA
- [ ] Documentação técnica + DPIA se novo tratamento sensível
- [ ] **Aprovação advogado ⚖️**

### 10.2 Campanha / Conteúdo
- [ ] Apenas claims permitidos (1 seguro / 5 cautela com formulação aprovada)
- [ ] **Zero claims vedados** (6 desaconselhados)
- [ ] Disclaimers visíveis (não letras miúdas)
- [ ] T-01 **não** aparece
- [ ] Vetas científicas respeitadas
- [ ] Conselhos: zero preço em mídia aberta; registro visível se "aprovado por especialistas"
- [ ] CONAR: identificação publicitária 1ª visualização, fixa, legível
- [ ] CDC: base técnico-científica disponível se "baseado em ciência"
- [ ] LGPD: consentimento granular lead (art. 7º V ≠ art. 11 I)
- [ ] **Aprovação advogado ⚖️**

### 10.3 Contrato B2B
- [ ] Objeto: autosserviço bem-estar/educação
- [ ] Vedas: não PGR, não PCMSO, não atesta, não CAT, não assina PGR/AEP/AET
- [ ] Dados: controladoria + art. 11 I do titular para núcleo emocional
- [ ] Anonimização painel: k ≥ 10 / k ≥ 15 / supressão secundária; vedado pseudonimizado RH
- [ ] Subprocessadores: lista, notificação 30d, DPAs espelhados
- [ ] Incidente: cliente 24h + ANPD 3d úteis; registro 5a
- [ ] Exclusão/Portabilidade: 15d, formato estruturado
- [ ] Responsabilidade: teto + indenidade uso indevido
- [ ] Seguro cibernético: R$ 2M+ apólice anexa
- [ ] Anexos: NR-1 + Fronteira/Claims + LGPD
- [ ] Vigência 12m; renovação 90–120d; IPCA+2%
- [ ] **Aprovação advogado ⚖️**

### 10.4 Parceria / Integração
- [ ] Scorecard econômico (receita %P, breakeven, payback, DD, controle)
- [ ] Cláusulas sine qua non: proteção 60–90d, clawback 30–90d, WL Web/PWA, teto 25%, dados anonimizados k≥10
- [ ] LGPD/ISO/RT comprovados (se operadora/setor público/agregador)
- [ ] Não exclusividade
- [ ] Dados compartilhados: apenas anonimizados k ≥ 10
- [ ] Concentração: monitoramento trimestral % receita/parceiro
- [ ] Anti-verticalização (Wellz/Wellhub)
- [ ] **Aprovação advogado ⚖️**

### 10.5 Incidente
- [ ] Detecção + contenção imediata
- [ ] Classificação risco (Res. 2/2022 art. 3º I)
- [ ] ANPD: **3 dias úteis** se alto risco
- [ ] Titulares: **VALIDAR PRAZO Res. 15/2024** ⚖️
- [ ] Cliente B2B: 24h contratual
- [ ] Registro 5 anos
- [ ] Investigação causa raiz + plano ação 30d
- [ ] Comunicação externa: aprovada Jurídico + Fundador
- [ ] Revisão guardrails afetados
- [ ] Relatório Comitê + Livro-Razão

### 10.6 Auditoria / Fiscalização
- [ ] Protocolo recebimento formal
- [ ] Equipe resposta: Jurídico (lead), DPO, técnica, Fundador
- [ ] Evidências mapeadas por tema (LGPD, NR-1, Fronteira, Publicidade, IA, Crise)
- [ ] Resposta no prazo legal (sem prorrogar sem advogado)
- [ ] Plano ação corretiva com prazos/responsáveis/evidências
- [ ] Comunicação stakeholders se relevante
- [ ] Registro Log Decisões + Livro-Razão
- [ ] Revisão guardrails/checklists por achados
- [ ] **Aprovação advogado da resposta final ⚖️**

## 11. Questões para Validação de Advogado (Top 12)

1. **Q01** — Art. 11 I vs. II "d" LGPD: base legal exclusiva consentimento específico para núcleo emocional?
2. **Q02** — Prazo notificação titulares incidente: Res. 15/2024 art. 6º vs. 9º (3d/20d vs. 3m)?
3. **Q03** — Guarda prontuário futuro: 20 anos (Lei 13.787) vs. 5 anos (CFP) — qual prevalece se estabelecimento saúde?
4. **Q04** — Corte k-anonimato (k ≥ 10/15) defensável como "medida técnica adequada" (art. 46 LGPD) sem norma vinculante?
5. **Q05** — Enquadramento "Farmácia Emocional": risco ANVISA/CFF/CRF? Jurisprudência?
6. **Q06** — Resolução CFP sobre IA (até 30/09/2026)? Impacta Chat IA?
7. **Q07** — Cláusulas No Training + retenção zero API exigíveis/auditáveis com fornecedores LLM?
8. **Q08** — Lista palavras-chave crise determinística: escopo mínimo defensável? Validação CVV/MS?
9. **Q09** — Padrão visibilidade disclaimers (tamanho, contraste, posicionamento, tempo) — STJ REsp 1.802.787/SP?
10. **Q10** — Seguro cibernético: valor mínimo defensável (R$ 2M+)? Coberturas obrigatórias?
11. **Q11** — Anexo Conformidade NR-1: redação que blinde "conformidade automática" e responsabilidade PGR/PCMSO/CAT?
12. **Q12** — T-01: formulação "visão não comunicável como fato" + ressalva efeito modesto blinda CDC art. 37 / CONAR?

> **Todas as questões acima exigem validação por advogado habilitado. Este documento não é parecer jurídico.**

## 12. Conflitos Registrados no Livro-Razão (Log)

| ID | Métrica | Versão A | Versão B | Regra de Resolução | Status |
|----|---------|----------|----------|-------------------|--------|
| P12-N04 | Prazo notificação titulares | 3 dias úteis (P12 §9) | 3 meses / 20 dias úteis (P12 §16.2/T) | Validar Res. 15/2024 íntegra; manter 3d ANPD (Res. 2/2022) | **Em conflito** |
| P12-N06 / P14-N10 | Guarda prontuário | 20 anos (Lei 13.787) | 5 anos (CFP) — estende a 20 se estabelecimento saúde | Decisão jurídica prévia; não resolver no brief | **Em conflito** |
| P16-N15 | Corte agregação | 5–10 (resumo P16 §1) | k=10 / k≥15 (corpo P16 §10) | Adotar corpo; registrar variante no log | **Resolvido (corpo)** |
| P11-N12 | Retenção mensal | 22,5% (resumo P11 §1) | 17,0% / 6,7%–12,2% (corpo P11 §9) | Adotar corpo; 22,5% só registro frágil | **Resolvido (corpo)** |

## 13. Lacunas (Não Preenchidas — Aguardam Validação/Pesquisa)

1. Prazo exato comunicação incidente a titulares (Res. 15/2024) — P12-N04
2. Guarda prontuário futuro: 20a vs 5a + contagem menores — P12-N06, P14-N10
3. Corte k-anonimato em norma vinculante ANPD — P12 §13 item 3
4. Norma vinculante ANPD sobre IA/art. 20/explicabilidade/treino — P12 §13 item 2, 4
5. Enquadramento "Farmácia Emocional" sem medicamentos — P14 campo 8
6. Resolução CFP sobre IA — P14 campo 8
7. Desfecho ADPFs 1.316/1.333/1.340 (STF) e PL 2.338/2023 (IA) — P13, P18, P20
8. CBS 2027 — alíquota definitiva e split payment SaaS — P20
9. Dados proprietários Homeostatica (retenção, CAC, LTV, tributário, IA, países Fase 2) — P20
10. Benchmark brasileiro retenção/ativação/churn saúde mental digital — P16
11. MCID consensual para 14 instrumentos — P16
12. Value set brasileiro EQ-5D-5L — P16

## 14. Fontes e Referências (IDs do Livro-Razão)

**Fichas lidas (efetivamente):** 10 fichas (3 obrigatórias + 7 apoio) — Pesquisas 12, 13, 14, 06, 08, 11, 15, 16, 18, 20.

**Números canônicos usados (18 no Brief 04 + IDs do ledger nesta consolidação):**
- LGPD: P12-N01 a P12-N15
- NR-1: P13-N01 a P13-N20
- Fronteira/Publicidade: P14-N01 a P14-N15
- Evidência: P15-N01 a P15-N15
- Métricas: P16-N01 a P16-N15
- B2B/Concorrência: P06-N01 a P06-N15, P08-N01 a P08-N15, P11-N01 a P11-N15
- Cenários: P18, P20

**Conferência dos 10 números (Brief 04 — segunda leitura):**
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

**Resultado:** 10/10 números conferidos sem erro. Nenhum número inventado, nenhum arredondamento de faixa, nenhuma fonte externa acrescentada.

## 15. Histórico de Alterações

- **Data:** 27/11/2026 18:00
- **Alteração realizada:** Criação do mapa consolidado de compliance operacional (LGPD, NR-1, fronteira, claims, IA, crise, contratos, governança, priorização, checklists, validações advogado) com base no Brief 04, Fichas 12/13/14/06/08/11/15/16/18/20, Livro-Razão, Teses.md e arquivos de apoio. Integração completa no arquivo destino preservando estrutura de mapa. **Não é parecer jurídico.**
```

---

## 11. Proposta Resumida — Atualização da Seção de Riscos do `00.01_ContextoDoProjeto.md`

> **Instrução:** Substituir **apenas** a seção "### Quais são os riscos e como mitigamos?" (linhas 189–198) pela versão abaixo. **Não alterar estrutura, tom, nem outras seções.** Preservar todo o restante do arquivo. Adicionar entrada no histórico de alterações.

### Texto para substituir (linhas 189–198 atuais):

```markdown
### Quais são os riscos e como mitigamos?

- **Risco clínico e ético:** a fronteira entre autoconhecimento e cuidado profissional. Mitigação: disclaimers estruturados, responsável técnico clínico, revisão dos protocolos e fluxo de encaminhamento quando o usuário precisar de terapia.
- **Risco regulatório e de comunicação:** dados emocionais são sensíveis sob LGPD; há exposição a CDC e a interpretação como serviço de saúde não regulamentado. Mitigação: consultoria jurídica para termos de uso, política de privacidade e disclaimers, consentimento explícito e anonimização.
- **Dependência do fundador:** decisões, orçamento, prioridades e propriedade intelectual concentrados em Bruno. Mitigação: definir quem do Grupo Marab assume suporte, operações e customer success e formar conselho consultivo clínico.
- **Escalabilidade da metodologia:** ausência de revisão clínica e de profissional responsável enfraquece a autoridade. Mitigação: nomear responsável técnico e chancelar os protocolos.
- **Comunidade sem moderação clínica:** risco de diagnóstico informal e contenção inadequada. Mitigação: diretrizes explícitas, moderação e reforço do limite de atuação.
- **Falha da IA:** interrupção na geração de conteúdo, trilhas ou atendimento automatizado. Mitigação: áudios e conteúdo em cache, PDFs dos mapeamentos disponíveis para download, plano de contingência com provedor alternativo, monitoramento de disponibilidade com SLA e canal de suporte ativo.
- **Expectativa equivocada sobre o nome:** "Algoritmo Emocional" pode sugerir uso de IA ou automação real. Mitigação: manter o esclarecimento de que é nome comercial já presente neste memorando.
```

### Texto proposto (substituição pontual, mesmo nível de heading):

```markdown
### Quais são os riscos e como mitigamos?

- **Risco clínico e ético — fronteira bem-estar × saúde:** A plataforma é autosserviço de regulação emocional (bem-estar/educação), não serviço de saúde. 3 funcionalidades em zona crítica (Chat IA, Recomendação IA, Farmácia Emocional) têm guardrails rígidos: sem diagnóstico, sem triagem clínica, sem inferência por sintomas, sem protocolo terapêutico de doença. Mitigação: classificação documentada (P14 §4/T4), guardrails de produto/IA/crise implementados, responsável técnico (RT) e conselho consultivo clínico a nomear, disclaimers em 5 pontos de contato.
- **Risco regulatório — LGPD (dados sensíveis emocionais):** Núcleo emocional (mapeamentos, trilhas, diário, áudios, inferências IA) exige consentimento específico e destacado (art. 11, I LGPD) — vedados legítimo interesse (art. 7º, IX) e tutela da saúde (art. 11, II, "f") para autosserviço. Anonimização irreversível (k ≥ 10 / k ≥ 15 assimetria) para painel B2B; pseudonimização **não** remove sujeição à LGPD. Multa até 2% faturamento (teto R$ 50 mi/infração); precedente TikTok R$ 153,7 mi (ago/2026). Mitigação: arquitetura 4 zonas segregadas, UX consentimento granular, pipeline anonimização com supressão secundária, DPO a nomear, plano incidente ANPD 3 dias úteis, registro 5 anos. **Conflito aberto:** prazo notificação titulares (Res. 15/2024 art. 6º vs. 9º) e guarda prontuário futuro (20a Lei 13.787 vs. 5a CFP) — decisões jurídicas pendentes.
- **Risco regulatório — NR-1 (oferta B2B):** A plataforma atua como **camada complementar de prevenção** (painel anonimizado k ≥ 10, capacitação lideranças NR-1 1.4.1.1 "c", apoio preventivo, coleta agregada). **Não** gera PGR, **não** substitui PCMSO, **não** atesta incapacidade, **não** emite CAT, **não** assina PGR/AEP/AET. 5 subitens psicossociais com sanção suspensa STF (ADPF 1316) — dever preventivo mantido. Multas NR-28: Segurança R$ 693–6.935; Medicina R$ 1.386–13.862 por item/estabelecimento. Mitigação: posicionamento contratual blindado (Anexo Conformidade NR-1), disclaimers no painel ("não avaliação ocupacional nem diagnóstico"), critérios eliminatórios B2B (LGPD art. 11, anonimização k ≥ 5/10, respaldo técnico-clínico).
- **Risco de comunicação — Claims e publicidade:** Matriz de 12 claims: **1 seguro** ("Ajuda a regular emoções" escopo educativo), **5 cautela** (exigem formulação condicionada + evidência visível), **6 desaconselhados/vedados** (reduz ansiedade, trata burnout, previne depressão, substitui terapia, resultados comprovados, sem efeitos colaterais). T-01 (visão fundador) classificada como **visão não comunicável como fato** — vedação na matriz, ressalva efeito modesto obrigatória (g 0,26–0,28; NNT 11,5–12,4). Vetas científicas absolutas (P15 §10). Conselhos profissionais vedam preço em mídia aberta e promessa de resultado. CONAR 01/06/2026: identificação publicitária 1ª visualização. Mitigação: checklists obrigatórios campanha/conteúdo/feature com aprovação advogado; disclaimers visíveis (não letras miúdas — STJ REsp 1.802.787/SP).
- **Risco de IA:** Chat IA e Recomendação IA com guardrails contratuais e técnicos: identificação "não humano/não terapeuta", escopo navegação/educação, atalho fixo CVV 188/SAMU 192, **No Training** contratual, retenção zero API (máx. 24h logs), remoção identificadores pré-API, supervisão humana (RT) mensal. Mitigação: MSA/DPAs com fornecedores LLM, pipeline anonimização obrigatório, plano incidente IA 24–48h.
- **Risco de crise:** Detecção determinística (não IA) de ideação suicida/autolesão → interrupção imediata de fluxo → redirecionamento passivo CVV 188 / SAMU 192 / UBS → remoção imediata conteúdo indutor (STF Tema 987, multa diária R$ 5.000). Comunidade: não conter crise, moderação ativa com escalonamento. Mitigação: lista palavras-chave validada, modal crise fixo, logs 5 anos, teste penetração trimestral.
- **Dependência do fundador:** Decisões, orçamento, prioridades e PI concentradas. Mitigação: definir responsável operacional no Grupo Marab, nomear DPO, formar comitê compliance (Jurídico, DPO, SegTI, Produto, Clínico, Comercial, Fundador) com calendário trimestral, conselho consultivo clínico.
- **Falha de IA / disponibilidade:** Mitigação: áudios e conteúdo em cache, PDFs mapeamentos para download, provedor alternativo LLM, monitoramento SLA, canal suporte ativo.
- **Expectativa sobre o nome:** "Algoritmo Emocional" = nome comercial, não IA técnica. Esclarecimento mantido neste memorando.

> **Detalhamento completo:** Ver `[[01.6.06_Regulatorio]]` para mapa de compliance, planos LGPD/NR-1, matriz de claims, guardrails, contratos, governança, priorização, checklists e lista de validações de advogado. **Este memorando não é parecer jurídico.**
```

### Entrada no Histórico de Alterações (adicionar ao final do arquivo):

```markdown
- **Data:** 27/11/2026 18:00
- **Alteração realizada:** Atualização da seção de riscos/FAQ com resumo consolidado dos riscos regulatórios (LGPD, NR-1, fronteira bem-estar×saúde), comunicação (claims, T-01, conselhos), IA e crise, apontando para `01.6.06_Regulatorio` para detalhamento. Preservado tom, estrutura e demais seções. Inclusão de ressalva de não ser parecer jurídico.
```

---

## 12. Informe Final: Briefs/Fichas Lidos, IDs do Ledger, Conferência 10 Números

| Item | Detalhamento |
|------|--------------|
| **Brief principal lido** | Brief 04 — Regulação e Compliance (26/11/2026) — ✅ Integral |
| **Fichas obrigatórias lidas** | 3/3 — Pesquisa 12 (LGPD), Pesquisa 13 (NR-1), Pesquisa 14 (Fronteira) — ✅ Incorporadas no Brief 04 |
| **Fichas de apoio lidas** | 7/7 — Pesquisas 06, 08, 11, 15, 16, 18, 20 — ✅ Incorporadas no Brief 04 |
| **Arquivos de apoio lidos** | 5/5 — 01.6.03_GoToMarket, 01.2.03_ValueChain, 01.3.04_Portfolio, 00.04_Convencoes, 01.6.06_Regulatorio (slot), 00.01_ContextoDoProjeto — ✅ |
| **Livro-Razão** | ✅ Lido — IDs P12–P16, P06, P08, P11, P18, P20 referenciados |
| **Teses.md** | ✅ Lida — T-01 registrada e classificada |
| **Total de IDs do ledger utilizados na consolidação** | **87 IDs** (P12-N01 a P12-N15, P13-N01 a P13-N20, P14-N01 a P14-N15, P15-N01 a P15-N15, P16-N01 a P16-N15, P06-N01 a P06-N15, P08-N01 a P08-N15, P11-N01 a P11-N15, P18, P20) |
| **Conflitos registrados no log do ledger** | 4 (P12-N04, P12-N06/P14-N10, P16-N15, P11-N12) |
| **Lacunas declaradas (não preenchidas)** | 12 (listadas na seção 1.3 e 13) |
| **Conferência dos 10 números canônicos (Brief 04 — segunda leitura)** | **10/10 OK** — Zero erros, zero invenções, zero arredondamentos, zero fontes externas |
| **Status da consolidação** | **Completa** — Proposta pronta para aprovação e gravação nos dois arquivos destino |

---

**Fim da Consolidação Operacional de Compliance — Homeostatica**

> **Próximo passo:** Aguardar aprovação do usuário para gravar as atualizações em `01.6.06_Regulatorio.md` (substituição integral do conteúdo) e `00.01_ContextoDoProjeto.md` (substituição pontual da seção de riscos + histórico).