# Ficha de Extração — Pesquisa 01

## 1. Cabeçalho

| Campo | Valor |
|---|---|
| Pesquisa | 01 |
| Título | Universo e prevalência por segmento — dimensionamento da população endereçável da Homeostatica no Brasil |
| Arquivo canônico | `Pesquisas Temporárias/Pesquisa 1 — Universo e prevalência por segmento.md` (único; variantes `vAntigravity`/`vGemini` não lidas) |
| Extensão | 13.414 palavras, 801 linhas |
| Data | acesso às fontes 26/11/2026; ano-base 2025 |
| Brief de destino | Brief 01 — Mercado e Demanda |

## 2. Metadados

**Escopo.** Universo e população endereçável em cinco recortes: saúde (9 categorias), público geral adulto, DCNT, executivos e empresas. Fora: preço, concorrência, CAC, canais, regulação, conversão, receita e recomendação de prioridade (P01 §9.5).
**Geografia.** Brasil e Grandes Regiões; abertura por UF completa só para Medicina, Enfermagem, Psicologia e Odontologia (P01 §3.4).
**Período.** Dados até 2026, prioridade 2023–2026; PNS 2019 é a última pesquisa domiciliar com módulo de DCNT/saúde mental; Vigitel 2024 cobre 26 capitais e DF (P01 §10.1).
**Método.** Soma de contagens oficiais, fatores ABEP 2024 × TIC 2025 e PNAD/SIS 2024 sobre RAIS, mais hipóteses declaradas; contas no Apêndice B, divergências no A (P01 §0).
**Limitações.** 15 itens em §10; sem auditoria independente dos 15 números críticos nem extração SIDRA (P01 §A.3).
**Link.** Arquivo local acima; acesso 26/11/2026.

## 3. Decisões que informa

1. **Dimensionar TAM/SAM/SOM:** teto e recorte endereçável em cada recorte (P01 §1, §2.2, §4.8, §6.5, §7.4).
2. **Definir endereçabilidade:** critérios (classe digital, sintomas, porte ≥100, vínculo privado) e exclusões (grupos, vidas únicas, ≥500/≥1.000 privado) (P01 §2.2, §4.3, §5.4).
3. **Testar metas atuais:** comparar metas aos intervalos endereçáveis e à série INSS, com a quebra de definição de 2024 (P01 §6.4, §6.5, §7.4).
4. **Priorizar segmentos:** ordenar por volume, concentração e sobreposição dor×pagamento, sem converter em recomendação (P01 §9.1–9.3).
5. **Calibrar evidência de dor:** onde a dor é medida (INSS, burnout) e onde é hipótese (30%, pirâmide 10/20/70) (P01 §6.3, §8.3, §1).

## 4. Números indispensáveis

| ID | Afirmação | Valor | Unidade | Recorte | Tipo | Confiança | Locator | Caveat |
|---|---|---|---|---|---|---|---|---|
| N01 | Adultos 18+ (Censo 2022) | 154.309.487 | pessoas | Brasil, 18+ | (a) | Alta | P01 §6.1/T6.1 | faixa 18–19 é diferença calculada (c) |
| N02 | Adultos 18+ projetados, ano-base 2025 | 161.618.602 | pessoas | Brasil, 18+ | (c) | Média | P01 §6.5, parágrafo 1 | 212,7M × 75,984%; sem SIDRA por UF |
| N03 | Adultos digitais A+B / A+B+C1 (2025) | 39.063.216 / 69.841.863 | pessoas | ABEP × TIC 2025 | (c) | Média | P01 §6.5, parágrafos 2–3 | fatores 24,17% e 43,214%; região estimada |
| N04 | Adultos digitais com sintomas | 11.718.965–20.952.559 | pessoas | A+B a A+B+C1, 30% | (c)/(d) | Baixa–Média | P01 §6.5, parágrafo 4 | 30% é hipótese; 25–35%: 9,8–13,7M / 17,5–24,4M |
| N05 | Inscrições ativas, 9 categorias | 6.353.215–6.625.900 | inscrições | 9 conselhos, 2024–2026 | (a)/(c) | Média | P01 §3.1/T3.1 | soma de inscrições, não profissionais únicos |
| N06 | Nível superior foco saúde | 4.030.813 | inscrições | 9 categorias | (c) | Média | P01 §3.2, parágrafo 3 | inclui ~400 mil fisioterapeutas e farmacêuticos |
| N07 | Endereçável — saúde | 2.821.569–3.623.284 | pessoas | 70–80% + 20% técnicos | (c)/(d) | Média | P01 §3.3, parágrafos 1–2 | desconto 20–30% é hipótese (d) |
| N08 | Adultos com ≥1 condição crônica (2025) | 84.041.673 | pessoas | 52,0% da PNS 2019 | (a)/(c) | Média | P01 §7.1/T7.1 | definição ampla; base 2022: 80.240.933 |
| N09 | Endereçável — DCNT | 6.093.862–10.895.331 | pessoas | 22–35% emocional × digital | (c)/(d) | Média/Baixa | P01 §7.5/T7.5 | teto linear; 25,21M no cenário central (30%) |
| N10 | Diretores e gerentes (PNAD/SIS 2024) | 3.530.000 | pessoas | todos os ocupados | (a) | Alta / Baixa no recorte | P01 §5.2, parágrafo 1 | 3,484%; R$ 8.721/mês; inclui informais |
| N11 | Lideranças privado / ≥100 vidas | 1.360.308 / 676.778 | vínculos | RAIS / Transparência | (c) | Média | P01 §5.1/T5.1 | fator PNAD sobre RAIS; não é contagem CBO |
| N12 | C-level / VP | 68–136 mil | pessoas | pirâmide 10/20/70 | (d) | Baixa | P01 §5.1/T5.1 | hipótese; sem contagem oficial |
| N13 | Vínculos formais ativos (RAIS 2024) | 57.132.156 | vínculos | público + privado + ESFL | (a) | Alta | P01 §4.1/T4.1 | privado estrito: 39.040.065 (68,3%) |
| N14 | Estabelecimentos privados ≥100 / vínculos | 54.041 / 19.423.144 | estabelecimentos / vínculos | Transparência, nov/2025 | (a)/(c) | Alta / Média | P01 §4.3/T4.3; §4.8 | 34,0% do total; 49,8% do privado; vínculos ≠ pessoas |
| N15 | Afastamentos INSS por transtornos mentais (2025) | 546.254 | benefícios | CID-10 F00–F99 | (a) | Alta | P01 §6.4/T6.4 | +15,66% like-for-like; série quebra em 2024 |

## 5. Tabelas que importam

**T1 — 9 categorias (P01 §3.1/T3.1).** Omitidas Conselho/ano, Concentração regional e Fonte (em §9.2 e campo 11). Valores preservados.

| Categoria | Inscrições ativas | Cuidado assistencial direto | Classif. |
|---|---|---|---|
| Medicina | 635.706 únicos (2025); 597.428 (dez/2024); 653.945 registros | Não disponível | (a) |
| Enfermagem | 3.025.807 (27 UF) → 3.258.964 (foto: 796.206 / 1.993.171 / 469.587) | Não disponível | (a) |
| Psicologia | 616.817 ativos | ~450.893 (73,1%) — (c) | (a)/(c) |
| Odontologia | 475.086 | Não disponível | (a) |
| Fisioterapia | ~400.000 | Não disponível | (a)/(b) |
| Nutrição | 194.018 | Não disponível | (a) |
| Farmácia | >400.000 | Não disponível | (a)/(b) |
| Terapia Ocupacional | ~17.500–20.000 (ponto 18.750) | Não disponível | (a)/(b) |
| Educação Física | 626.559 ativos; 494.230 plena; 590.407 graduados | Não disponível | (a) |
| TOTAL | 6.353.215–6.625.900; 4.030.813 nível superior | só Psicologia publica fração | (c) |

**T2 — Estabelecimentos por porte (P01 §4.3/T4.3).** Omitida "Escopo / vidas cobertas" (público + privado + ESFL nas 4 primeiras linhas).

| Faixa | RAIS 2023 | RAIS 2024 | Variação |
|---|---:|---:|---:|
| 100 a 249 | 34.519 | 36.057 | +4,5% |
| 250 a 499 | 10.558 | 11.037 | +4,5% |
| 500 a 999 | 4.632 | 4.913 | +6,1% |
| 1.000 ou mais | 3.039 | 3.228 | +6,2% |
| Subtotal ≥100 | 52.748 | 55.235 | +4,7% |
| Subtotal ≥500 | 7.671 | 8.141 | +6,1% |
| Recorte privado ≥100 (nov/2025) | — | 54.041 (vs. 53.014 no 3º Rel.) | 19.423.144 vínculos |

**T3 — Universos de executivos (P01 §5.1/T5.1).** Reprodução integral.

| Universo | População | Fonte | Tipo | Confiança |
|---|---:|---|---|---|
| Todos os ocupados | 3.530.000 | PNAD/SIS 2024 | (a) | Alta / baixa no recorte |
| Privado formal estrito | 1.360.308 | RAIS × 3,484% | (c) | Média |
| Estabelecimentos ≥100 vidas | 676.778 | Transparência × 3,484% | (c) | Média |
| C-level / VP | ~68 mil a ~136 mil | Pirâmide 10/20/70 | (d) | Baixa |
| Diretores | ~135 mil a ~272 mil | Pirâmide | (d) | Baixa |
| Gerentes | ~474 mil a ~952 mil | Pirâmide | (d) | Baixa |

**T4 — Prevalências (P01 §6.3/T6.3).** Omitida a coluna "Escopo / recortes". O SII é retratado no campo 8; a dor crônica (31%–45%) foi omitida por não sustentar número da ficha. Valores preservados.

| Indicador | Prevalência | Ano | Tipo |
|---|---|---:|---|
| Ansiedade — transtornos (OMS) | 9,3% (~18,6M) | 2017/2022 | (a) |
| Ansiedade — diagnóstico (COVITEL) | 26,8% | 2023 | (b) |
| Depressão — diagnóstico (PNS) | 10,2% (~16,3M); PHQ-9 ~10,7–10,8% | 2019 | (a) |
| Depressão — diagnóstico (COVITEL) | 12,7% | 2023 | (b) |
| Estresse/burnout (ISMA-BR) | ~30% burnout; até ~70% estresse | recentes | (b) |
| Insônia / sono curto (Vigitel) | 31,7% ≥1 sintoma; 20,2% <6h | 2024 | (a)/(b) |

**T5 — Cenários DCNT (P01 §7.4).** Condensação dos bullets; valores preservados.

| Cenário | Adultos com sofrimento | Teto A+B (24,17%) | Teto A+B+C1 (43,214%) |
|---|---:|---:|---:|
| Conservador (22%) | 18.489.168 | 4,47M | 7,99M |
| Central (30%) | 25.212.502 | 6,09M | 10,90M |
| Ampliado (35%) | 29.414.586 | 7,11M | 12,71M |

## 6. Definições e critérios

- **Universo ≠ endereçável ≠ serviceable** (P01 §0); serviceable não é estimado.
- **"Vidas" = vínculos formais RAIS**, não pessoas únicas (P01 §0, §4.3).
- **Inscrições ≠ profissionais únicos**; só Medicina deduplica por CPF (635.706 vs. 653.945; +2,87%) (P01 §3.6).
- **DCNT = definição ampla da PNS 2019**; pode incluir dor crônica e depressão, com risco de dupla contagem (P01 §7.1).
- **30% de sintomas** é hipótese (d), não prevalência (P01 §0, §6.5); 22%–35% no DCNT (P01 §7.3).
- **Fatores digitais:** A+B = 3,1% + 5,0%×98% + 16,5%×98% = 24,17%; A+B+C1 = 24,17% + 20,7%×92% = 43,214% (P01 §B.8).
- **CEMPRE e RAIS não se somam:** organizações, assalariados, pessoal ocupado e vínculos são grandezas distintas (P01 §4.1).
- **"Teto linear"** no DCNT superestima a endereçabilidade: multimorbidade é maior onde a penetração digital é menor (P01 §7.4).

## 7. O que o resumo executivo não conta

1. **INSS:** o §1 não diz que "+68% vs. 2023" estava errado (correto: +63,5%) nem que a mudança de definição em 2024 invalida a comparação; só 2024→2025 (+15,66%) é like-for-like (P01 §6.4; §A.2.1). Metas podem usar taxa inválida.
2. **Definição ampla de DCNT:** o §1 repete 52,0% sem a ressalva de autorrelato e risco de dupla contagem da depressão (P01 §7.1; §A.2.6). 84,0M é o teto do TAM do subsegmento.
3. **Os 54.041 e as 19,42M:** o §1 fala em "empresas e vidas licenciáveis"; o corpo diz que são estabelecimentos CNPJ-14 (não grupos) e vínculos (não pessoas) (P01 §4.3). Sem clientes/pessoas únicas no SOM.
4. **Endereçável DCNT é teto:** o §1 omite o gradiente inverso (multimorbidade 44,8% sem instrução vs. 25,7% com superior) que reduz pagamento (P01 §7.2, §7.4). Maior necessidade ≠ maior pagamento.
5. **Evidência e consolidação:** o §1 não diz que não há inquérito probabilístico de burnout (variação 5,0%–61,7%) nem que a versão Antigravity foi adotada sem auditoria independente e sem extração SIDRA (P01 §8.1–8.4; §A.3). Afeta claims de dor.

**Conferência:** todos os números do §1 aparecem no corpo (§3.2–3.3, §6.1/§6.5, §7.1/§7.4/§7.5, §5.1–5.2, §4.1/§4.3/§4.8, §9.2). Nenhum órfão.

## 8. Lacunas e "não encontrado"

- Cuidado assistencial direto para 8 das 9 categorias; só Psicologia publica 73,1% (P01 §3.6).
- Abertura por UF não encontrada para 5 categorias: Fisioterapia, Nutrição, Farmácia, Terapia Ocupacional, Educação Física (P01 §3.6).
- Grupos econômicos únicos (CNPJ raiz) não disponíveis em tabela aberta (P01 §4.3).
- Cortes privados ≥500 e ≥1.000 não encontrados; a RAIS publica só o total com público e ESFL (P01 §4.3, §4.7).
- Cruzamento região × porte × setor exige microdados, não disponível (P01 §4.7, §10.4).
- Contagem por subgrupo CBO (`1210`, `122/123`, `141/142`) e inquérito de burnout executivo não encontrados (P01 §5.4); na população geral, não há inquérito oficial probabilístico — ISMA-BR é não probabilística (P01 §6.6).
- Módulo populacional de SII ausente na PNS; 10%–17% vêm de amostras urbanas (P01 §6.6).
- DCNT por UF e núcleo estrito (sem dor crônica/depressão) não isolados (P01 §7.6).
- Estudo nacional probabilístico de burnout em saúde inexistente; faltam estudos robustos para 7 categorias (P01 §8.4).
- Tabela exata de 18+ por UF do SIDRA não extraída (P01 §6.2).

## 9. Números frágeis

| Número | Locator | Motivo |
|---|---|---|
| 30% de sintomas (N04) | P01 §6.5 | Hipótese (d); sensibilidade 25%–35% |
| C-level 68–136 mil (N12) | P01 §5.1/T5.1 | Hipótese (d); sem contagem CBO |
| 52,0% com ≥1 DCNT (N08) | P01 §7.1/T7.1 | Definição ampla; risco de dupla contagem |
| 4.030.813 de nível superior (N06) | P01 §3.2 | Soma com ~800 mil arredondados (fisio + farmácia) |
| 19.423.144 / 54.041 (N14) | P01 §4.3, nota; §4.8 | Vínculos ≠ pessoas; estabelecimentos ≠ grupos |

## 10. Citações-âncora

1. "Os 30% de sintomas emocionais e a pirâmide 10/20/70 dos executivos são hipóteses (d), não dados medidos. Não use os números endereçáveis como metas sem antes calibrar a conversão com dados da Homeostatica." (P01 §1; negrito omitido)
2. "Os 54.041 são estabelecimentos (CNPJ de 14 dígitos), não grupos econômicos únicos (CNPJ raiz de 8 dígitos). O número de grupos únicos não está disponível em tabela aberta." (P01 §4.3, nota)
3. "A multiplicação linear pelas frações ABEP A+B/C1 funciona como teto, pois a prevalência bruta de multimorbidade é maior em adultos com menor escolaridade (44,8% sem instrução vs. 25,7% com superior) e em idosos 60+ (faixa com menor penetração digital), parcialmente compensado por maior taxa de diagnóstico formal entre detentores de plano de saúde. O número endereçável real pode ser menor que o teto." (P01 §7.4)

## 11. Índice de fontes usadas

Fontes dos números da ficha (IDs do relatório, §11):

| ID | Fonte | Link |
|---|---|---|
| F1 | IBGE Censo 2022, Tabela 9514 (SIDRA) | https://sidra.ibge.gov.br/tabela/9514 |
| F5 | IBGE Projeções da População (Revisão 2024) | https://www.ibge.gov.br/estatisticas/sociais/populacao/9109-projecao-da-populacao.html |
| F26 / F27 | ABEP Critério 2024 / CETIC.br TIC Domicílios 2025 | https://www.abep.org/criterio-brasil · https://cetic.br/pt/pesquisa/domicilios/ |
| F18–F25 | FMUSP/AMB/MS, Cofen, CFP, CFO, COFFITO, CFN, CFF, CONFEF | https://bvsms.saude.gov.br/bvs/publicacoes/demografia_medica_brasil_2025.pdf · https://enfermagememnumeros.cofen.gov.br/ · https://www2.cfp.org.br/infografico/quantos-somos/ · https://website.cfo.org.br/estatisticas/quantidade-geral-de-profissionais-e-entidades-ativas-por-localidade/ · https://www.coffito.gov.br · https://www.cfn.org.br · https://site.cff.org.br/estatistica · https://www.confef.org.br |
| F2 | IBGE/MS — PNS 2019 | https://www.ibge.gov.br/estatisticas/sociais/saude/9160-pesquisa-nacional-de-saude.html |
| F33 | Read et al. 2017 (RR = 2,13) | https://pubmed.ncbi.nlm.nih.gov/28628766/ |
| F6 | IBGE SIS 2024, 54ª ed. | https://www.ibge.gov.br/estatisticas/sociais/saude/9221-sintese-de-indicadores-sociais.html |
| F7 | MTE/PDET — RAIS 2024 | https://www.gov.br/trabalho-e-emprego |
| F8 | MTE — 4º Relatório de Transparência Salarial (nov/2025) | https://www.gov.br/mulheres/pt-br/assuntos/plano-nacional-de-igualdade-salarial-e-laboral/relatorios-nacionais-de-transparencia-salarial |
| F9 | Ministério da Previdência / INSS | https://www.gov.br/previdencia |
| F16 / F12 / F10 | OMS / COVITEL 2023 / Vigitel 2006–2024 | https://www.who.int · https://observatoriosaudepublica.com.br/covitel/ · https://www.gov.br/saude/pt-br/centrais-de-conteudo/publicacoes/svsa/vigitel/vigitel-brasil-2006-2024.pdf/view |
| F34 / F35 | Azi et al. 2025 / Santin Júnior et al. 2026 | https://pubmed.ncbi.nlm.nih.gov/39964994/ · https://doi.org/10.1590/ce.v31i0.99103pt |

## 12. Bloco para o livro-razão

IDs canônicos no formato `P{NN}-N{YY}`, carregados no livro-razão na tarefa B3. Arquivo dono `01.2.07`, a confirmar no Brief 01; status `reservado` até a consolidação 25.

| ID | Métrica | Valor canônico | Faixa | Recorte | Base/ano | Tipo | Confiança | Ficha e locator | Arquivo dono | Status | Última revisão |
|---|---|---|---|---|---|---|---|---|---|---|---|
| P01-N01 | Adultos 18+ | 154.309.487 | — | Brasil | 2022 | a | alta | P01 §6.1/T6.1 | 01.2.07 | reservado | — |
| P01-N02 | Adultos 18+ projetados | 161.618.602 | — | Brasil | 2025 | c | média | P01 §6.5 | 01.2.07 | reservado | — |
| P01-N03 | Adultos digitais A+B / A+B+C1 | 39.063.216 / 69.841.863 | — | ABEP × TIC | 2025 | c | média | P01 §6.5 | 01.2.07 | reservado | — |
| P01-N04 | Adultos digitais com sintomas | 11,72–20,95M | 9,8–13,7M / 17,5–24,4M | 30% (25–35%) | 2025 | c/d | baixa/média | P01 §6.5 | 01.2.07 | reservado | — |
| P01-N05 | Inscrições ativas, 9 categorias | 6,35–6,63M | — | 9 conselhos | 2024–2026 | a/c | média | P01 §3.1/T3.1 | 01.2.07 | reservado | — |
| P01-N06 | Nível superior foco saúde | 4.030.813 | — | 9 categorias | 2024–2026 | c | média | P01 §3.2 | 01.2.07 | reservado | — |
| P01-N07 | Endereçável saúde | 2,82–3,62M | — | 70–80% + técnicos | 2025 | c/d | média | P01 §3.3 | 01.2.07 | reservado | — |
| P01-N08 | Adultos com ≥1 condição crônica | 84.041.673 | 80,24–84,04M | definição ampla | 2019/2025 | a/c | média | P01 §7.1/T7.1 | 01.2.07 | reservado | — |
| P01-N09 | Endereçável DCNT | 6,09–10,90M | — | 22–35% × digital | 2025 | c/d | média/baixa | P01 §7.5/T7.5 | 01.2.07 | reservado | — |
| P01-N10 | Diretores e gerentes (PNAD) | 3.530.000 | — | todos ocupados | 2024 | a | alta/baixa | P01 §5.2 | 01.2.07 | reservado | — |
| P01-N11 | Lideranças privado / ≥100 vidas | 1.360.308 / 676.778 | — | RAIS / Transparência | 2024/2025 | c | média | P01 §5.1/T5.1 | 01.2.07 | reservado | — |
| P01-N12 | C-level / VP | 68–136 mil | — | pirâmide 10/20/70 | 2025 | d | baixa | P01 §5.1/T5.1 | 01.2.07 | reservado | — |
| P01-N13 | Vínculos formais ativos | 57.132.156 | — | público+privado+ESFL | 2024 | a | alta | P01 §4.1/T4.1 | 01.2.07 | reservado | — |
| P01-N14 | Estabelecimentos privados ≥100 / vínculos | 54.041 / 19.423.144 | — | privado ≥100 | 2025 | a/c | alta/média | P01 §4.3/T4.3; §4.8 | 01.2.07 | reservado | — |
| P01-N15 | Afastamentos INSS (CID F00–F99) | 546.254 | — | temporária >15 dias | 2025 | a | alta | P01 §6.4/T6.4 | 01.2.07 | reservado | — |

**Conflito no Brief 01:** N08 depende da definição ampla de DCNT; com núcleo estrito, o valor muda. N05/N06 vs. ~5,45M foi resolvido no Apêndice A.1.

## 13. Autoavaliação

- **Extensão:** 2.200 palavras de texto corrido (3.021 contando as tabelas); faixa 1.500–2.200 de texto corrido, com tabelas à parte.
- **Números:** 15 no campo 4, todos com locator, tipo e confiança; 5 frágeis no campo 9.
- **Tabelas:** 5 no campo 5 (T1/T4 com omissões declaradas; T5 condensada), com locator.
- **Campo 7:** 5 itens ausentes do resumo (mínimo 3).
- **Resumo × corpo:** 100% dos números do §1 no corpo; nenhum órfão.
- **Segunda leitura (10 números):** 4.030.813 (105/724), 2.821.569 (111/726), 3.623.284 (112/727), 161.618.602 (370/404/731), 39.063.216 (405/732), 69.841.863 (406/733), 11.718.965 (407/734), 20.952.559 (407/734), 84.041.673 (426/459/739), 19.423.144 (223/287). **10/10 corretos.**
- **Conformidade:** sem número inventado, recomendação ou cruzamento entre pesquisas; T-01 não atribuída ao relatório.
