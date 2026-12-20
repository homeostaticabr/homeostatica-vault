# Pesquisa 12 — Ficha de Extração

## 1. Cabeçalho

| Campo | Valor |
|---|---|
| Pesquisa | 12 |
| Título | Mapa de Requisitos de LGPD, Riscos e Decisões Pendentes para a Plataforma Homeostatica |
| Arquivo canônico | `Pesquisas Temporárias/Pesquisa 12 — LGPD e dados sensíveis.md` |
| Extensão | 19.535 palavras, 678 linhas (conferida na parametrização; link da sessão na linha 1) |
| Data | 26 de novembro de 2026 (data de consulta e corte normativo do relatório) |
| Brief de destino | Brief 04 — Regulação e Compliance |
| Dono regulatório previsto | `01.6.06` (protocolo §1) |

## 2. Metadados

O relatório é um mapa técnico-regulatório de obrigações de privacidade e Proteção de Dados, com ressalva expressa de que **não é parecer jurídico** e que toda decisão final deve ser validada por advogado (P12 §15). O escopo é estritamente o regime de proteção de dados pessoais no Brasil; ficam fora normas trabalhistas setoriais, a fronteira entre bem-estar e serviços privativos de saúde, regras éticas de divulgação profissional, validação clínica e análise comercial/mercadológica (P12 §15, "Limitações de escopo"). A geografia é Brasil, com referências comparadas explícitas e não vinculantes à União Europeia/EEE, aos EUA e à Rede Ibero-Americana de Proteção de Dados. O período normativo vai da LGPD de 2018 até marcos de 2026: Lei nº 15.352/2026, ECA Digital vigente desde 17/03/2026, Resolução CD/ANPD nº 32/2026, Resolução CFM nº 2.454/2026 e Padrões Ibero-Americanos de 18/11/2026. O método combina leitura de texto legal, regulamentação vinculante, orientações oficialmente publicadas (_soft law_), precedentes de fiscalização e boas práticas de engenharia, com hierarquia de exigências explicitada em P12 §13/T2. As limitações declaradas são três: oito lacunas regulatórias em aberto na data de consulta (P12 §13, "Omissões da LGPD"), sete pontos marcados "a confirmar" (P12 §15) e a ausência de norma vinculante sobre anonimização, IA/art. 20 e enquadramento de dados emocionais. Link da sessão de origem: https://share.gemini.google/TVZXCybqS3yK. A ficha não acrescentou fonte, cálculo ou estudo externo: todos os números abaixo vêm do corpo do relatório.

## 3. Decisões que informa

1. **Política etária efetiva:** fixar bloqueio 18+ com mecanismo de aferição proporcional além da autodeclaração, descartando imediatamente o dado de verificação e guardando apenas indicador booleano (P12 §1, decisão 1; §4; §14/T1, Gate 0.2) — evita o regime integral do ECA Digital para adolescentes.
2. **Base legal do núcleo emocional:** adotar consentimento específico e destacado do art. 11, I separadamente da execução de contrato do art. 7º, V (cadastro/cobrança) e sem legítimo interesse, decidindo explicitamente sobre a corrente que invoca o art. 11, II, "d" (P12 §3, §4, §1 decisão 4).
3. **Arquitetura de dados e painel B2B:** segregar cadastro, cofre emocional, camada analítica e futuro prontuário em quatro zonas; submeter toda métrica corporativa a anonimização irreversível com corte mínimo, supressão secundária e bloqueio de _differencing_ (P12 §2, §6, §14/T1 Gate 0.1 e §14/T2 Gate 1.3).
4. **Geografia de nuvem/IA e contratos de fornecedores:** escolher Brasil ou UE/EEE (Res. 32/2026) ou CPCs integrais da Res. 19/2024, com _No Training_, retenção zero, remoção de identificadores antes da API e notificação de incidente em 24–48 horas (P12 §7, §11/T2, §14/T1 Gate 0.9).
5. **Governança de alto risco desde o lançamento:** nomear DPO e substituto sem conflito, aprovar ROPA/RIPD e Plano de Resposta a Incidentes em 3 dias úteis com registro de cinco anos, isolando desde já o repositório clínico de 20 anos com ICP-Brasil (P12 §9, §10, §14/T1 Gates 0.6 e 0.8, §14/T3 Gate 2.1).

## 4. Números indispensáveis

Legenda nativa preservada: **(a)** dado oficial verificado; **(b)** estimativa de terceiros; **(c)** cálculo próprio; **(d)** hipótese.

| ID | Afirmação | Valor | Unidade | Recorte | Tipo | Confiança | Locator | Caveat |
|---|---|---|---|---|---|---|---|---|
| P12-N01 | Multa administrativa máxima da LGPD | até 2% do faturamento; teto R$ 50 milhões por infração | % / R$ | Brasil, último exercício, excluídos tributos; pessoa jurídica, grupo ou conglomerado | (a) | alta | P12 §9, parágrafo 1 ("Sanções Administrativas..."); P12 §13/T1 | Soma pode superar R$ 50 mi com múltiplas infrações; multa diária tem o mesmo limite; Res. 4/2023 em revisão |
| P12-N02 | Multa recorde aplicada à ByteDance/TikTok | R$ 153,7 milhões | R$ | Brasil, ago/2026; crianças e adolescentes | (a) | alta | P12 §9/T1 (linha "ByteDance (TikTok)"); P12 §2, parágrafo 6; P12 §13/T1 | Maior multa da ANPD; acompanhada de eliminação de dados e plano de conformidade rígido |
| P12-N03 | Atenuantes de dosimetria | até 75% (cessação proativa); até 20% (reversão/mitigação); 5% (cooperação); 25% (renúncia ao recurso e pagamento em 20 dias úteis) | % | Res. CD/ANPD nº 4/2023 | (a) | média | P12 §9, parágrafo 1 | São tetos, não garantias; resolução em revisão nos Circuitos Deliberativos 24/2026 e 31/2026 |
| P12-N04 | Prazo de comunicação de incidente à ANPD | 3 dias úteis (e não 6 dias úteis do agente de pequeno porte) | dias úteis | Alto risco — Res. 2/2022, art. 3º, I e art. 4º | (a) | alta, com divergência | P12 §9, "Critérios de Incidente Relevante...", parágrafo 2; P12 §14/T1 (Gate 0.8) | **CONFLITO:** §9 afirma "mesmo prazo de 3 dias úteis" para titulares (art. 9º), enquanto §16.2/T registra "9º (titulares / 3 meses)" e "6º (3 dias úteis / 20 dias úteis)"; ver campo 7 |
| P12-N05 | Registro interno obrigatório de incidentes | mínimo de 5 anos | anos | Todos os incidentes, inclusive os não comunicados | (a) | alta | P12 §9, "Registro interno obrigatório"; P12 §5/T1 (linha "Registros de incidentes") | Guarda em repositório restrito do DPO/Segurança; revisão anual, descarte após 5 anos se encerrado |
| P12-N06 | Guarda de prontuário | 20 anos (Lei 13.787/2018) **vs.** mínimo 5 anos (Res. CFP nº 01/2009) — 20 anos se enquadrado como estabelecimento de saúde | anos | Módulo futuro com profissionais; último registro | (a) | média | P12 §5/T1 (linhas "Prontuário de paciente" e "Registro documental / prontuário psicológico"); P12 §2/T1 (linha 13); P12 §5, parágrafo 2; P12 §14/T3 (Gate 2.1) | **CONFLITO explícito no relatório**; Manual CFP nov/2025 remete à Lei 13.787/2018; Parecer CFM 19/2026 permite eliminação após 20 anos com ata; contagem para menores "a confirmar" |
| P12-N07 | Guarda de registros de acesso | mínimo de 6 meses | meses | IP, data/hora e porta lógica de origem | (a) | alta | P12 §5/T1 (linha "Registros de acesso..."); P12 §2/T1 (linha 7); P12 §14/T1 (Gate 0.5) | Prorrogação só por ordem judicial (MCI art. 15, § 1º); Decreto nº 12.975/2026, art. 15-A acrescenta a porta lógica |
| P12-N08 | Risco de reidentificação por classe de equivalência | k=1 → 100%; k=2 → 50%; k=3 → 33,3%; k=5 → 20% | % | k-anonimização; Estudos ANPD nov/2023; dados sensíveis | (a)/(c) | alta | P12 §6, "Lacuna normativa e parâmetros técnicos recomendados", parágrafo 1 | Risco base é 1/k; fator VC deve ser majorado quando o RH detém bases auxiliares; inclusão ou exclusão de registro obriga recálculo do RRM |
| P12-N09 | Corte mínimo recomendado de agregação B2B | k ≥ 10 a 15 respondentes únicos ativos → risco de 10% a 6,7% | respondentes / % | Painel corporativo; boa prática não vinculante | (d) | baixa/média | P12 §6, "Lacuna normativa...", parágrafo 1 e item 1; P12 §13/T1; P12 §13/T2 | Relatório diz expressamente que **não foi encontrado** corte numérico único na LGPD ou na ANPD; "a calibrar por estatístico e advogado"; 15 quando houver recorte demográfico; abaixo de 10, só visão trimestral global |
| P12-N10 | Caso 3 do Estudo de Casos da ANPD | RRA = 0,35; RRM = 0,31; risco 1,00 em célula unitária | índice de probabilidade | Anonimização, nov/2023 | (a) | alta | P12 §6, parágrafo 4 ("O Caso 3 do Estudo de Casos..."); P12 §16.4/T (Estudo de Casos) | Estudo orientativo, não vinculante; a média consolidada abaixo do teto não protege a célula com k=1 |
| P12-N11 | Ações fiscalizatórias prioritárias | 40 (direitos dos titulares); 20 (IA e tecnologias emergentes) | ações | Mapa de Temas Prioritários 2026–2027, Res. CD/ANPD nº 30/2025 | (a) | alta | P12 §8, parágrafo 1; P12 §12, item 4 | 40 ações "lideram o planejamento"; 20 estão "previstas"; em 24/11/2026 a fiscalização anunciou foco em "companheiros de IA" para 2027 |
| P12-N12 | Exposição no caso Isac | ~500 mil pacientes; 78.772 menores; 47.921 idosos | pacientes | _Ransomware_, jul/2026, organização social | (a) | baixa/média | P12 §9/T1 (linha "Instituto Saúde e Cidadania (Isac)"); P12 §13/T1 | "~500 mil" é arredondado e o relatório registra "alegação sem prova técnica"; PAS instaurado, não decisão final |
| P12-N13 | Vigência e cronograma do ECA Digital | vigente desde 17/03/2026; guia definitivo previsto para dez/2026; exigibilidade sancionatória sinalizada para jan/2027 | datas | Brasil; crianças e adolescentes | (a)/(d) | alta na vigência, baixa em jan/2027 | P12 §2, "Menores de Idade...", parágrafos 2–3; P12 §13, item 6; P12 §16.1/T (Lei 15.211/2025) | jan/2027 é sinalização condicionada ao fechamento das orientações definitivas; guia definitivo ainda não publicado em 26/11/2026 |
| P12-N14 | Prazo de adequação das Cláusulas-Padrão Contratuais | vencido em 23/08/2025 | data | Res. CD/ANPD nº 19/2024, retificada em 18/08/2025 | (a) | alta | P12 §7, parágrafo 1; P12 §1, parágrafo 1 | SCCs europeias ou cláusulas proprietárias sem mecanismo brasileiro configura irregularidade imediata |
| P12-N15 | Decisão de adequação com a União Europeia/EEE | Res. CD/ANPD nº 32/2026, de 26/01/2026 (DOU 27/01/2026); reciprocidade pela Decisão de Execução (UE) 2026/179 | data | UE, Islândia, Liechtenstein e Noruega | (a) | alta | P12 §7/T1 (linha "Decisão de adequação"); P12 §1, parágrafo 1; P12 §16.2/T | _Onward transfers_ a subprocessadores nos EUA exigem mecanismo próprio; Reino Unido em diálogo, sem decisão em nov/2026 |

## 5. Tabelas que importam

**T1 — Inventário e classificação (P12 §2/T1).** Condensada: omitidas as linhas 1 (cadastro), 8 (dispositivo/cookies), 9 (pagamento) e 10 (suporte), por serem dados comuns sem núcleo sensível e já tratados nas seções de retenção e consentimento. Valores das linhas mantidos.

| Categoria | Classificação | Localização alvo | Retenção de referência | Risco crítico |
|---|---|---|---|---|
| 2. Mapeamento emocional | Sensível (saúde — art. 5º, II; art. 11, § 1º) | Cofre lógico pseudonimizado, Brasil | Vigência da conta ou revogação/exclusão | Alta exposição discriminatória; vedado legítimo interesse |
| 3. Trilhas e jornada | Sensível por revelação (art. 11, § 1º) | Cofre emocional segregado, Brasil | Vigência da conta ou revogação/exclusão | O título da trilha já pode revelar sofrimento psíquico |
| 4. Diário e textos livres | Sensível (saúde + religião/vida sexual/opinião) | Cofre criptografado com chave segregada, Brasil | Vigência da conta ou exclusão imediata a pedido | Campo aberto atrai múltiplas categorias e dados de terceiros |
| 5. Áudio/voz | Sensível; potencial biométrico (NT 23/2025) | Processamento efêmero ou cofre criptografado | Efêmero (recomendado) ou vigência da conta | Evitar _voiceprint_ e inferência emocional acústica sem RIPD |
| 6. Dados inferidos por IA | Sensível (art. 12, § 2º; perfilamento) | Cofre segregado; API com retenção zero | Vigência da conta + logs de explicabilidade | Atrai art. 20 e Padrões RIPD §3.1 |
| 7. Uso, telemetria e logs | Pessoal; revela sensível se registrar URL/nome de trilha | Servidor de logs imutável no Brasil | 6 meses (MCI, art. 15) | Decreto 12.975/2026 exige porta lógica associada ao IP |
| 11. Relatórios individuais e B2B | (a) sensível; (b) anonimizado só se irreversível e acima do corte | (a) cofre emocional; (b) camada analítica sem chave de reversão | (b) sem limite LGPD após anonimização irreversível | Se reversível, volta a ser sensível (art. 12) |
| 12. Verificação de idade/menores | Pessoal; sensível se biometria ou menor | Cofre efêmero; descarte imediato após aferição | Efêmero, uso único | Lei 15.211/2025, art. 13 proíbe outra finalidade |
| 13. Prontuário clínico (futuro) | Sensível de saúde sob sigilo | Repositório independente, ICP-Brasil | 20 anos (Lei 13.787/2018) ou 5 anos (CFP — conflito) | Proibido misturar com base comercial/de autosserviço |

**T2 — Finalidade × base legal (P12 §3/T1).** Reproduzidas as 10 linhas; colunas "Requisitos obrigatórios" e "Limites" fundidas em uma coluna-resumo, sem alterar nenhuma base legal.

| Finalidade | Base legal | Limite/observação |
|---|---|---|
| 1. Serviço em autosserviço | Execução de contrato (art. 7º, V) | Não ampara sensíveis nem usos secundários |
| 2. Núcleo emocional e IA | Consentimento específico e destacado (art. 11, I) | Vedados legítimo interesse e tutela da saúde; vedada autorização genérica |
| 3. Relatórios anonimizados B2B | Consentimento (art. 11, I) na anonimização; fora da LGPD depois (art. 12) | Proibido entregar pseudonimizado ou reidentificável ao RH |
| 4. Marketing | Contrato (transacional); consentimento ou legítimo interesse (comuns); art. 11, I (segmentação emocional) | Sem caixa pré-marcada; proibido condicionar o serviço ao aceite |
| 5. Melhoria/analytics | Legítimo interesse (técnico); consentimento ou anonimização (emocional) | Proibido remeter diário/nomes de trilhas a analytics de terceiros |
| 6. Treinamento de IA | Consentimento opcional (art. 11, I) ou sintéticos/anonimizados | Opt-in separado; RIPD prévio; proibido treino pelo fornecedor |
| 7. Pesquisa e estatística | Consentimento (art. 11, I) ou dados anonimizados; art. 7º, IV/art. 11, II, "c" só em parceria | Homeostatica não é "órgão de pesquisa" (art. 5º, XVIII) |
| 8. Obrigação legal | Art. 7º, II; art. 11, II, "a" | Não pedir consentimento para o que a lei obriga |
| 9. Exercício de direitos/fraude | Art. 7º, VI; art. 11, II, "d"/"g" | Vedada retenção indefinida sob alegação genérica de litígio |
| 10. Sessões com profissionais (futuro) | Tutela da saúde (art. 11, II, "f") + obrigação legal (art. 11, II, "a") | Só com profissional habilitado; sigilo estrito |

**T3 — Temporalidade e retenção (P12 §5/T1).** Condensada: omitidas as linhas "Cadastro de conta ativa", "Áudios de voz", "Inferências e perfis de IA", "Inventário de acessos internos", "Tickets de suporte" e "Backups", cujos prazos são de boa prática ou já reproduzidos em T1/campos 3 e 4.

| Tipo de dado | Prazo | Gatilho | Fundamento |
|---|---|---|---|
| Mapeamento, trilhas, diário, textos livres | Vigência da conta; eliminação a pedido ou inatividade prolongada (12–24 meses — boa prática) | Coleta / última interação / pedido | LGPD arts. 15, 16, 18, VI |
| Registros de acesso (IP, data/hora, porta lógica) | Mínimo 6 meses | Data de cada acesso | MCI art. 15; Decreto 8.771/2016, arts. 13, § 2º e 15-A |
| Logs de prova de consentimento e direitos | 5 anos (boa prática de defesa) | Encerramento ou resposta | LGPD art. 8º, § 2º; CDC art. 27 |
| Incidentes de segurança | Mínimo 5 anos | Data do registro | Res. CD/ANPD 15/2024, art. 10 |
| Faturamento e notas fiscais | 5 anos; Código Civil art. 205 (10 anos) como teto residual "a confirmar" | Exercício seguinte ao fato gerador | CTN arts. 173–174; CDC art. 27 |
| Prontuário médico (futuro) | Mínimo 20 anos | Último registro | Lei 13.787/2018, art. 6º e § 5º; Parecer CFM 19/2026 |
| Prontuário psicológico (futuro) | Mínimo 5 anos (CFP); 20 anos se estabelecimento de saúde | Último registro | Res. CFP 01/2009, art. 4º, § 1º; Manual CFP nov/2025 |

**T4 — Anonimização × pseudonimização (P12 §6/T1).** Transposta; nenhum valor alterado.

| Critério | Anonimização | Pseudonimização |
|---|---|---|
| Definição legal | Perde a associação direta ou indireta por meios técnicos razoáveis (art. 5º, III; art. 12) | Perde a associação salvo por informação adicional mantida separadamente (art. 13, § 4º) |
| Reversibilidade | Irreversível por esforços razoáveis (art. 12, § 1º) | Reversível por quem detém chave/token |
| Incidência da LGPD | Fora da LGPD (salvo reversão ou perfil de pessoa identificada) | Integralmente sujeita à LGPD |
| Papel na Homeostatica | Obrigatória em painéis e estatísticas externas | Recomendada internamente para desacoplar cadastro do cofre |

**T5 — Mecanismos de transferência internacional (P12 §7/T1).** Reproduzidas as seis linhas; coluna de exigências reduzida a frase-chave.

| Mecanismo | Status em 26/11/2026 | Aplicabilidade | Alerta |
|---|---|---|---|
| Adequação (art. 33, I; Res. 32/2026) | UE/EEE desde 27/01/2026 | Alternativa de menor atrito | Checar _onward transfers_; não dispensa base legal nem DPA |
| CPCs (art. 33, II, "b"; Res. 19/2024) | Vigente, com retificação de 18/08/2025 | Obrigatório para EUA e países sem adequação | Adoção integral da Seção II; SCCs europeias não valem isoladas |
| Cláusulas específicas (arts. 21–23) | Sem aprovações reportadas até out/2026 | Casos excepcionais | Exige aprovação prévia da ANPD |
| BCRs (art. 33, II, "c") | Sem aprovações reportadas até out/2026 | Só fluxos intragrupo | Inaplicável a fornecedores externos |
| Consentimento (art. 33, VIII) | Vigente | Casos pontuais | Inadequado para nuvem/API central; revogação interrompe o fluxo |
| Obrigação legal/contrato/direitos (art. 33, IX) | Vigente | Remete ao art. 7º | Não substitui CPCs em processamento recorrente de dados emocionais |

## 6. Definições e critérios

"Saude" não é definida no texto da LGPD; o art. 11, § 1º estende a proteção a dados que **revelam** dados sensíveis e possam causar dano. Dessa ambiguidade nascem duas correntes: a restritiva (rol do art. 5º, II taxativo; humor cotidiano seria dado comum) e a ampliativa/protetiva (mapeamentos, diários, trilhas e inferências são dados de saúde mental), esta última reforçada por TJUE C-184/20 e C-21/23 e pelos Padrões Ibero-Americanos §§3.1 e 9.3 — todos não vinculantes no Brasil (P12 §2). "Dado anonimizado" (art. 5º, III) difere de "pseudonimizado" (art. 13, § 4º) pela reversibilidade; criptografia e tokens são pseudonimização. RRA é o teto de risco aceitável e RRM o risco mensurado, calculado por `RRM = VC × θ`, em que θ deriva da equivalência de classe (k-anonimização) e VC é majorado quando o destinatário possui bases auxiliares — é essa majoração que torna o RH um observador não neutro (P12 §6). "Alto risco" (Res. 2/2022, art. 3º, I e art. 4º) exige concorrência de critério geral (larga escala ou impacto em direitos fundamentais) e específico (IA, decisão automatizada ou dado sensível); sua presença afasta a dispensa de encarregado e o prazo em dobro das startups com receita até R$ 16 milhões pela LC nº 182/2021 (P12 §10). "Acesso provável", no ECA Digital, é avaliado por atratividade, facilidade de acesso e risco significativo — a declaração de que o app é "para adultos" não afasta a lei (P12 §2; Guia ANPD 28/10/2026). "Controladora singular" opõe-se a controladoria conjunta (art. 42, § 1º, II; Guia ANPD v.2.0) e é a condição para o B2B2C não viciar o consentimento (P12 §11/T1). Por fim, boa prática não é lei: as janelas de 12–24 meses de inatividade, 30–90 dias de exportação e de rotação de backups, 6–12 meses de logs de explicabilidade e 5 anos de prova de consentimento são todas explicitamente rotuladas como recomendações (P12 §5, §13/T2).

## 7. O que o resumo executivo não conta

**(1) A contradição sobre o prazo dado ao titular.** O §1 diz que o alto risco afasta "prazos em dobro para incidentes e titulares", e o §9 afirma comunicação aos titulares no "mesmo prazo de 3 dias úteis"; porém o quadro de fontes do §16.2 registra a Res. 15/2024 como "6º (3 dias úteis / 20 dias úteis), 9º (titulares / 3 meses)". Isso muda o SLA de comunicação individual e a exposição em caso de incidente no cofre emocional — a ficha não escolheu entre as versões.

**(2) A divergência doutrinária do art. 11.** O resumo é categórico ao dizer que não há legítimo interesse nem execução de contrato autônoma para sensíveis, mas omite que parte da doutrina lê o art. 11, II, "d" ("exercício regular de direitos, inclusive em contrato") como base para executar a prestação contratada, enquanto a corrente conservadora o restringe a disputas e cobranças, exigindo o art. 11, I. É exatamente essa dúvida que define a base legal do núcleo emocional (P12 §3, "Divergência Interpretativa Crítica").

**(3) O risco unitário que o agregado esconde.** O resumo pede "anonimização estatística auditável", mas não mostra o Caso 3 da ANPD: com k=1 o risco individual é 1,00 mesmo quando a média do conjunto está abaixo do RRA de 0,35. Tampouco descreve o ataque por diferenciação (15 respondentes em abril, 14 em maio) ou a reconstrução por subtração do total — são os vetores que derrubam um painel "anonimizado" na prática (P12 §6).

**(4) Os atenuantes quantificados e sua instabilidade.** O resumo não traz os tetos de 75%, 20%, 5% e 25% da Res. 4/2023, nem que essa resolução está em revisão nos Circuitos 24/2026 e 31/2026. Isso importa porque a dosimetria é uma das poucas alavancas financeiras quantificáveis diante de uma multa de 2% do faturamento.

**(5) O que o Sandbox e a fiscalização de 2026 acrescentaram.** O §12 registra que o 1º Sandbox (05/11/2026) concluiu que documentos formais bastam menos do que testes empíricos do comportamento real, que a pseudonimização "reduz riscos, mas não substitui a supervisão humana", e que a Anvisa sinalizou enquadramento como SaMD para IA de apoio diagnóstico. Em 24/11/2026, a fiscalização anunciou investigação de "companheiros de IA" em 2027 — o resumo fala em _circuit breaker_, mas não nesse alvo nem no risco sanitário.

**(6) A mosqueira de "a confirmar".** O §15 lista sete pontos sem definição final, incluindo a numeração exata dos incisos dos arts. 5º–7º da Res. CFM 2.454/2026 no DOU e a contagem do prazo de 20 anos para pacientes menores. O resumo trata esses prazos como requisitos fechados.

## 8. Lacunas e "não encontrado"

O relatório registra como não encontradas, até 26/11/2026: norma ou guia vinculante da ANPD que demarque a fronteira entre humor/bem-estar e dado de saúde do art. 5º, II (P12 §2; §13, item 8); resolução vinculante sobre anonimização e pseudonimização, com a resolução prevista para o fim da Agenda 2025–2026 ainda sem publicação confirmada no DOU (P12 §6; §13, item 3); corte numérico mínimo único para relatórios B2B em lei ou norma da ANPD (P12 §6); norma vinculante da ANPD sobre decisões automatizadas, explicabilidade e treino de IA, apesar da NT 12/2025 e do Sandbox (P12 §12; §13, item 2); resolução definitiva sobre prazos e ritos de direitos além do art. 19, inclusive portabilidade (P12 §13, item 1); guia definitivo de aferição etária sob o ECA Digital, previsto para dezembro de 2026 (P12 §13, item 6); aprovações de cláusulas contratuais específicas e BCRs até outubro de 2026 (P12 §7/T1); resolução autônoma de RIPD e critérios gerais de alto risco (P12 §13, item 4). O PL nº 2.338/2023 não é lei vigente, aguarda parecer na Comissão Especial da Câmara e tem 45 proposições apensadas (P12 §12; §13, item 7). A data exata da Nota Técnica nº 4 (caso Educação do Paraná) também ficou "a confirmar" (P12 §3). A ficha preenche nenhuma dessas lacunas com estimativa própria.

## 9. Números frágeis

| ID | Número | Motivo da fragilidade | Conferência necessária |
|---|---|---|---|
| P12-N04 | 3 dias úteis (titulares) | Divergência interna direta com §16.2/T ("titulares / 3 meses") e com "20 dias úteis" do art. 6º | Confirmar na íntegra da Res. 15/2024 e na versão consolidada do portal ANPD |
| P12-N06 | 20 anos vs. 5 anos | Divergência interna registrada pelo próprio relatório; depende do enquadramento como estabelecimento de saúde | Decisão jurídica prévia; confirmar contagem para menores |
| P12-N09 | k ≥ 10–15 → 10%–6,7% | Hipótese de boa prática, sem norma; "a calibrar por estatístico e advogado" | Validar com estatístico e advogado antes de virar parâmetro de produto |
| P12-N12 | ~500 mil / 78.772 / 47.921 | Arredondamento agressivo no total e "alegação sem prova técnica" no relatório | Conferir nos autos do PAS nº 00261.003381/2026-55 antes de citar |
| P12-N13 | jan/2027 | Data futura e "sinalizada", condicionada a orientações definitivas ainda não publicadas | Reconferir guia definitivo e cronograma da ANPD |

## 10. Citações-âncora

1. "Regra legal expressa: o legítimo interesse (art. 7º, IX) NÃO pode ser utilizado para tratar dados pessoais sensíveis, por não constar no rol taxativo do art. 11 — posição reafirmada de forma categórica no Guia Orientativo de Legítimo Interesse da ANPD (fevereiro de 2024)." (P12 §3, parágrafo 1)
2. "Dados pseudonimizados continuam sendo dados pessoais sensíveis sujeitos integralmente à LGPD; apenas dados efetivamente anonimizados ficam fora do escopo da lei (art. 12)." (P12 §6, parágrafo 1)
3. "Como a base central da Homeostatica contém dados pessoais sensíveis (além de credenciais, dados financeiros e, futuramente, registros sob sigilo profissional), praticamente qualquer acesso não autorizado, exfiltração ou ransomware atingindo o cofre emocional configurará incidente de risco relevante de notificação compulsória." (P12 §9, "Critérios de Incidente Relevante...", parágrafo 2)

## 11. Índice de fontes usadas

| ID | Fonte (ID do relatório §16) | Sustenta | Link |
|---|---|---|---|
| S1 | Lei nº 13.709/2018 — LGPD (§16.1) | N01, N03–N14; definições | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13709.htm |
| S2 | Lei nº 12.965/2014 — MCI (§16.1) | N07 | https://www.planalto.gov.br/ccivil_03/_ato2011-2014/2014/lei/l12965.htm |
| S3 | Decreto nº 8.771/2016 (§16.1) | N07 | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2016/decreto/d8771.htm |
| S4 | Decreto nº 12.975/2026 (§16.1) | N07 | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/decreto/d12975.htm |
| S5 | Lei nº 8.078/1990 — CDC (§16.1) | N01, N03; campo 6 | https://www.planalto.gov.br/ccivil_03/leis/l8078compilado.htm |
| S6 | Lei nº 5.172/1966 — CTN (§16.1) | T3 (5 anos fiscais) | https://www.planalto.gov.br/ccivil_03/leis/l5172compilado.htm |
| S7 | Lei nº 10.406/2002 — Código Civil (§16.1) | T3 (teto 10 anos); campo 6 | https://www.planalto.gov.br/ccivil_03/leis/2002/l10406compilada.htm |
| S8 | Lei nº 13.787/2018 — Prontuário eletrônico (§16.1) | N06 | https://www.planalto.gov.br/ccivil_03/_ato2015-2018/2018/lei/l13787.htm |
| S9 | Lei nº 14.063/2020 — Assinaturas (§16.1) | Decisão 5; T3 | https://www.planalto.gov.br/ccivil_03/_ato2019-2022/2020/lei/l14063.htm |
| S10 | Lei nº 15.211/2025 — ECA Digital (§16.1) | N13 | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2025/lei/l15211.htm |
| S11 | Lei nº 15.352/2026 — ANPD agência (§16.1) | N13 (vigência 17/03/2026) | https://www.planalto.gov.br/ccivil_03/_ato2023-2026/2026/lei/l15352.htm |
| S12 | Res. CD/ANPD nº 2/2022 (§16.2) | N04; campo 6 | https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd/resolucao-cd-anpd-no-2-de-27-de-janeiro-de-2022?query-41-page=3 |
| S13 | Res. CD/ANPD nº 4/2023 — Dosimetria (§16.2) | N01, N03 | https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-4-de-24-de-fevereiro-de-2023-466146077 |
| S14 | Res. CD/ANPD nº 15/2024 — Incidentes (§16.2) | N04, N05 | https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-15-de-24-de-abril-de-2024-556243024 |
| S15 | Res. CD/ANPD nº 18/2024 — DPO (§16.2) | Decisão 5 | https://www.in.gov.br/en/web/dou/-/resolucao-cd/anpd-n-18-de-16-de-julho-de-2024-572632074 |
| S16 | Res. CD/ANPD nº 19/2024 + retif. 18/08/2025 (§16.2) | N14, N15; T5 | https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd |
| S17 | Res. CD/ANPD nº 30/2025 — Mapa de Temas (§16.2) | N11 | https://www.gov.br/anpd/pt-br/acesso-a-informacao/institucional/atos-normativos/regulamentacoes_anpd |
| S18 | Res. CD/ANPD nº 32/2026 — Adequação UE/EEE (§16.2) | N15 | https://www.in.gov.br/en/web/dou/-/resolucao-n-32-de-26-de-janeiro-de-2026-683334547 |
| S19 | Res. CFM nº 1.821/2007; Parecer CFM nº 19/2026; Res. CFM nº 2.454/2026 (§16.3) | N06; campo 7 | https://portal.cfm.org.br/wp-content/uploads/2026/06/19_2026.pdf ; https://portal.cfm.org.br/noticias/regras-sobre-uso-da-ia-na-medicina-entram-em-vigor-no-dia-26-de-agosto/ |
| S20 | Res. CFP nº 01/2009 e nº 09/2024; Manual CFP nov/2025 (§16.3) | N06 | https://site.cfp.org.br/wp-content/uploads/2009/04/resolucao2009_01.pdf ; https://www.legisweb.com.br/legislacao/?id=462577 |
| S21 | Estudos Técnicos ANPD nov/2023 — 3 volumes (§16.4) | N08, N09, N10 | https://www.gov.br/anpd/pt-br/centrais-de-conteudo/documentos-tecnicos-orientativos/estudo_de_casos_sobre_anonimizacao_de_dados_na_lgpd_.pdf/@@display-file/file |
| S22 | Guia Legítimo Interesse fev/2024; Guia Cookies out/2022; Guia Fornecedores ECA 28/10/2026; Orientações etárias 20/03/2026 (§16.4) | N13; citação 1; campo 6 | https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia_legitimo_interesse.pdf/@@display-file/file ; https://www.gov.br/anpd/pt-br/centrais-de-conteudo/materiais-educativos-e-publicacoes/guia-fornecedores-de-produtos-ou-servicos-de-tecnologia-da-informacao.pdf |
| S23 | Precedentes ANPD: TikTok, Isac, Telekall, Meta, Worldcoin, RaiaDrogasil, Discord, Ministério da Saúde (§16.4) | N02, N12, N03 | https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-multa-tiktok-em-r-153-7-milhoes-por-falhas-na-protecao-de-dados-de-criancas-e-adolescentes ; https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-instaura-processo-de-sancao-contra-organizacao-social-por-falha-na-protecao-de-dados-de-500-mil-pacientes-de-unidades-publicas-de-saude |
| S24 | Sandbox ANPD 05/11/2026; NT 12/2025; NT 23/2025; Padrões Ibero-Americanos 18/11/2026 (§16.4/§16.5) | Campo 7; T1 (voz) | https://www.gov.br/anpd/pt-br/assuntos/noticias/anpd-conclui-1a-edicao-de-sandbox-de-ia-e-anuncia-2a-edicao-voltada-a-jogos-digitais-para-criancas-e-adolescentes ; https://www.redipd.org/documento/estandares-iberoamericanos-sobre-uso-de-datos-personales-en-sistemas-ia.pdf |
| S25 | PL nº 2.338/2023; TJUE C-184/20 e C-21/23; EDPB 05/2020 e Opinion 28/2024 (§16.5) | Campo 6; campo 8 | https://www.camara.leg.br/proposicoesWeb/fichadetramitacao?idProposicao=2487262 ; https://www.turing.law/data-sharing-by-drugstores-in-light-of-lindenapotheke/ |

## 12. Bloco para o livro-razão

| ID | Métrica | Valor canônico | Faixa | Recorte | Base/ano | Tipo | Confiança | Ficha e locator | Arquivo dono | Status | Última revisão |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P12-N01 | Multa LGPD | 2% / R$ 50 mi | até 2%; teto R$ 50 mi por infração | Brasil, último exercício | 2018/2026 | a | alta | P12 §9, parágrafo 1; §13/T1 | 01.6.06 | reservado | 26/11/2026 |
| P12-N02 | Multa TikTok | R$ 153,7 mi | — | Brasil, ago/2026 | 2026 | a | alta | P12 §9/T1; §2, parágrafo 6 | 01.6.06 | reservado | 26/11/2026 |
| P12-N03 | Atenuantes Res. 4/2023 | 75% / 20% / 5% / 25% | até 75%; até 20% | Dosimetria ANPD | 2023 | a | média | P12 §9, parágrafo 1 | 01.6.06 | em revisão | 26/11/2026 |
| P12-N04 | Prazo de notificação de incidente | 3 dias úteis | 3 dias úteis / 6 dias úteis / 3 meses (conflito) | Alto risco | 2024 | a | alta | P12 §9, parágrafo 2; §14/T1; §16.2/T | 01.6.06 | em conflito | 26/11/2026 |
| P12-N05 | Guarda de registro de incidentes | 5 anos | mínimo 5 anos | Todos os incidentes | 2024 | a | alta | P12 §9; §5/T1 | 01.6.06 | reservado | 26/11/2026 |
| P12-N06 | Guarda de prontuário | 20 anos | 5 anos (CFP) – 20 anos (Lei 13.787) | Módulo clínico futuro | 2009/2018 | a | média | P12 §5/T1; §2/T1; §14/T3 | 01.6.06 | em conflito | 26/11/2026 |
| P12-N07 | Guarda de registros de acesso | 6 meses | mínimo 6 meses | IP + porta lógica | 2014/2026 | a | alta | P12 §5/T1; §2/T1; §14/T1 | 01.6.06 | reservado | 26/11/2026 |
| P12-N08 | Risco de reidentificação 1/k | 100% / 50% / 33,3% / 20% | k=1, 2, 3, 5 | Estudo ANPD nov/2023 | 2023 | a/c | alta | P12 §6, parágrafo 1 | 01.6.06 | reservado | 26/11/2026 |
| P12-N09 | Corte mínimo B2B | k ≥ 10–15 | 10% – 6,7% de risco | Painel corporativo | 2026 | d | baixa/média | P12 §6, parágrafo 1, item 1; §13/T2 | 01.6.06 | em revisão | 26/11/2026 |
| P12-N10 | Caso 3 ANPD (RRA/RRM) | RRA 0,35 / RRM 0,31 / risco 1,00 | — | Célula unitária | 2023 | a | alta | P12 §6, parágrafo 4; §16.4/T | 01.6.06 | reservado | 26/11/2026 |
| P12-N11 | Ações prioritárias ANPD | 40 / 20 | — | Mapa 2026–2027 | 2025/2026 | a | alta | P12 §8, parágrafo 1; §12, item 4 | 01.6.06 | reservado | 26/11/2026 |
| P12-N12 | Caso Isac — pacientes expostos | ~500 mil | 78.772 menores; 47.921 idosos | Ransomware, jul/2026 | 2026 | a | baixa/média | P12 §9/T1; §13/T1 | 01.6.06 | em revisão | 26/11/2026 |
| P12-N13 | ECA Digital — marcos | 17/03/2026; dez/2026; jan/2027 | jan/2027 sinalizado | Menores | 2025/2026 | a/d | alta/baixa | P12 §2, parágrafos 2–3; §13, item 6 | 01.6.06 | em revisão | 26/11/2026 |
| P12-N14 | Prazo das CPCs | 23/08/2025 | — | Transferência internacional | 2024/2025 | a | alta | P12 §7, parágrafo 1; §1 | 01.6.06 | reservado | 26/11/2026 |
| P12-N15 | Adequação UE/EEE | Res. 32/2026, 26/01/2026 | DOU 27/01/2026 | UE/EEE | 2026 | a | alta | P12 §7/T1; §16.2/T | 01.6.06 | reservado | 26/11/2026 |

**Notas de conversão:** não houve legenda nativa diversa da canônica nesta ficha; `(a)–(d)` são preservados sem conversão. O arquivo dono `01.6.06` segue o protocolo §1 e é provisório até confirmação no Brief 04. `P12-N04` e `P12-N06` entram `em conflito` para resolução no brief; `P12-N03`, `P12-N09`, `P12-N12` e `P12-N13` entram `em revisão` por fragilidade documentada no campo 9.

## 13. Autoavaliação

Texto corrido (campos 2, 3, 6, 7, 8, 10 e notas): 1.984 palavras, medidas no arquivo gravado com as linhas de tabela excluídas; dentro da faixa de 1.500 a 2.200. Números: 15 (P12-N01 a P12-N15), todos com locator, tipo e confiança. Tabelas: 5 reproduzidas ou condensadas, com locator e omissões declaradas. Campo 7: 6 itens que o resumo executivo não traz. Números frágeis: 5. Citações-âncora: 3, literais. **Segunda leitura:** sorteados N01, N02, N04, N06, N07, N08, N10, N11, N12 e N14 — 10 de 10 conferidos contra o relatório sem erro; incluí checagem ampliada de N13 e N15. Conflitos registrados: N04 (3 dias úteis vs. 3 meses/20 dias úteis no §16.2) e N06 (20 anos vs. 5 anos), ambos mantidos com as duas versões. Nenhum número inventado, nenhuma recomendação estratégica e nenhuma fonte externa acrescentada. T-01 não aparece: é diretriz do fundador registrada no protocolo §9 e não foi atribuída a nenhuma fonte do relatório.
