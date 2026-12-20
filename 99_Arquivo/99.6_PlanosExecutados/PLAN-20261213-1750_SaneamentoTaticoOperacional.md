---
tipo: plano
bloco: Infraestrutura
status: validado
resumo: Plano de execução cirúrgico da Fase 4 — saneamento de 02_Tatico, 03_Operacional, consolidação de brand/ e arquivamento de _relatorios/.
revisado: 13/12/2026 17:50
tags:
  - plano
  - fase-4
  - tatico
  - operacional
  - brand
  - saneamento
---

# Plano de Execução — Fase 4: Saneamento de `02_Tatico`, `03_Operacional` e Pastas Externas

> **Protocolo de Execução (Token-Efficient):** Este plano foi desenhado para execução direta por modelo rápido em chat separado. **Proibição absoluta:** nunca abrir ou editar o corpo de texto dos entregáveis validados em `03_Operacional/03.2_ProdutoConteudo/`, `03_Operacional/03.4_Marketing/03.4.01_Sintomas/` e `03_Operacional/03.4_Marketing/03.4.02_Relatos/`. Toda alteração nesses diretórios deve ocorrer exclusivamente via script Python (apenas metadados YAML e mapas-pai). Manter `auditoria/` intacta na raiz (`00.04_Convencoes.md` §2.2).

---

## 1. Objetivo e Escopo Fechado

1. **Regularizar pastas externas na raiz (`brand/` e `_relatorios/`):**
   - Consolidar `brand/brand-bookv2.md` modularmente dentro de `02_Tatico/02.1_DiretrizesEDesign/` (`02.1.01_DiretrizesDeComunicacao.md` e `02.1.02_IdentidadeVisualEDesignSystem.md`), mover os ativos visuais vigentes (`design-tokens.css` e `logos/*.svg`) para `02_Tatico/02.1_DiretrizesEDesign/ativos/`, e arquivar as versões superadas (`brand-book.md`, `brand-bookv2.md`, `brand-book.html`, `preview-identidade.html`) em `99_Arquivo/99.8_MarcaLegada/`.
   - Mover os 11 arquivos de `_relatorios/` para `99_Arquivo/99.7_RelatoriosAuditoria/` via Python (com sobrescrita em caso de colisão), catalogar em `99_Arquivo/99.00_mapa.md`, remover as pastas vazias `brand/` e `_relatorios/` da raiz e apontar a saída padrão de `auditoria/` para `99_Arquivo/99.7_RelatoriosAuditoria/`.
2. **Sanear `02_Tatico/`:**
   - Ajustar `02.1.03_Engajamento.md` (consistência Nível 5 `Homeostático`, travas MGM/CFM/CFO/teto 5 indicações/carência, objetividade da tabela) e `02.1.04_Comunidade.md` (ausência de métricas de ego e SLA `< 2h` de moderação de crise).
   - Aplicar `status: validado` nos arquivos vigentes e mapas (`02.00`–`02.5.00`), corrigir o link legado `[[Pessoal/01.4_Solucao/01.4.00_mapa]]` em `02.1.00_mapa.md`, e classificar os 7 `[Slot]`s restantes entre crítico pré-lançamento (`02.3.03_FornecedoresEParceiros` — parcial tech/pagamentos) e pós-lançamento (`02.2.01`, `02.2.02`, `02.3.01`, `02.3.02`, `02.4.01`, `02.5.01`), adicionando `status: pendente`.
3. **Sanear e mapear `03_Operacional/`:**
   - **Alto volume (`03.2`, `03.4.01`, `03.4.02`):** Rodar script Python determinístico para padronizar `status: validado` em todos os entregáveis concluídos (incluindo criação do YAML ausente em `Luto_Ebook_PublicoGeral.md` e conversão de `consolidado`, `revisao` e `rascunho-validado`), manter `status: pendente` em `Outline_LivroTese.md` e `ResumoContinuo_LivroTese.md`, e criar/atualizar os mapas-pai (`03.2.00`, `03.2.03.00`, `03.2.04.00`, `03.2.07.00`, criar `03.2.08.00`, criar `03.4.01.00`, atualizar `03.4.02.00`, `03.4.00`) sem sub-mapas nas pastas de emoção (`00.04_Convencoes.md` §5.4).
   - **Demais blocos (`03.1`, `03.3`, `03.5`–`03.8`):** Converter o órfão `03.1.08_MensagensPlataforma.md` em `[Slot]` padronizado (`status: pendente`) e indexá-lo em `03.1.00_mapa.md`; corrigir `[[Pessoal/01.4_Solucao/01.4.00_mapa]]` em `03.1.00_mapa.md` e `03.7.00_mapa.md`; aplicar `status: validado` em `03.01_HotStateSnapshots` e `03.1.04`–`03.1.07`; e classificar os `[Slot]`s operacionais (`status: pendente`) distinguindo críticos para a ferramenta online vs. operação pós-MVP vs. onda B2B (`12–24m`).
4. **Propagar e validar:**
   - Sincronizar todos os mapas (`02.00`–`02.5.00`, `03.00`–`03.8.00`, `99.00`), `00_Nucleo/00.03_IndiceDePerguntas.md`, `00_Nucleo/00.06_FluxoDeTrabalhoESkills.md`, `00_Nucleo/00.08_RegistroDeDecisoesADR.md` (`ADR-006`), `auditoria/regras.json`, `auditoria/audit.py`, `auditoria/auditar_traducao.py`, `auditoria/README.md` e `PROJECT_STATE.md`.
   - Rodar `python3 auditoria/audit.py` e `python3 auditoria/auditar_conteudo.py` (0 apontamentos) e arquivar este plano em `99_Arquivo/99.6_PlanosExecutados/`.

---

## 2. Inventário Exato de Arquivos (Leitura / Edição / Criação / Movimentação)

### 2.1. Leitura Obrigatória Inicial da Sessão Executora (Ordem Fixa)
1. `01.0_mapa.md`
2. `00_Nucleo/00.05_Constituicao.md`
3. `00_Nucleo/00.04_Convencoes.md`
4. `00_Nucleo/00.03_IndiceDePerguntas.md`

### 2.2. Arquivos de Origem / Leitura Pontual para Execução
- `brand/brand-bookv2.md` (extração integral para `02.1.01` e `02.1.02`)
- `brand/brand-book.md` (conferência de eventual detalhe v1 antes do arquivamento)
- `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md`
- `02_Tatico/02.1_DiretrizesEDesign/02.1.02_IdentidadeVisualEDesignSystem.md`
- `02_Tatico/02.1_DiretrizesEDesign/02.1.03_Engajamento.md`
- `02_Tatico/02.1_DiretrizesEDesign/02.1.04_Comunidade.md`
- `02_Tatico/02.1_DiretrizesEDesign/02.1.00_mapa.md` a `02_Tatico/02.5_CiclosPDCA/02.5.00_mapa.md` e seus `[Slot]`s (`02.2.01`, `02.2.02`, `02.3.01`, `02.3.02`, `02.3.03`, `02.4.01`, `02.5.01`)
- `03_Operacional/03.00_mapa.md`, `03_Operacional/03.01_HotStateSnapshots.md`
- `03_Operacional/03.1_ProdutoTecnologia/*` (`03.1.00_mapa.md` a `03.1.08_MensagensPlataforma.md`)
- `03_Operacional/03.3_JuridicoCompliance/*`, `03_Operacional/03.4_Marketing/03.4.00_mapa.md`, `03.4.01_CalendarioEditorial.md`, `03.4.02_CampanhasECopys.md`
- `03_Operacional/03.5_VendasEParcerias/*`, `03_Operacional/03.6_Financeiro/*`, `03_Operacional/03.7_AtendimentoEComunidade/*`, `03_Operacional/03.8_PlanosDeExecucao/*`
- `00_Nucleo/00.06_FluxoDeTrabalhoESkills.md`, `00_Nucleo/00.08_RegistroDeDecisoesADR.md`
- `99_Arquivo/99.00_mapa.md` *(leitura autorizada exclusivamente para catalogar novos arquivamentos)*
- `auditoria/audit.py`, `auditoria/auditar_traducao.py`, `auditoria/regras.json`, `auditoria/README.md`
- `PROJECT_STATE.md`

### 2.3. Arquivos a Criar
- `03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies/03.2.08.00_mapa.md` (via script/template padrão 7 seções)
- `03_Operacional/03.4_Marketing/03.4.01_Sintomas/03.4.01.00_mapa.md` (via script/template padrão 7 seções)

### 2.4. Movimentações e Arquivamentos
- **Vigentes `brand/` → `02_Tatico/02.1_DiretrizesEDesign/ativos/`:**
  - `brand/design-tokens.css` → `02_Tatico/02.1_DiretrizesEDesign/ativos/design-tokens.css`
  - `brand/logos/*` (5 SVGs) → `02_Tatico/02.1_DiretrizesEDesign/ativos/logos/`
- **Legados `brand/` → `99_Arquivo/99.8_MarcaLegada/`:**
  - `brand/brand-book.md` → `99_Arquivo/99.8_MarcaLegada/brand-book.md`
  - `brand/brand-bookv2.md` → `99_Arquivo/99.8_MarcaLegada/brand-bookv2.md`
  - `brand/brand-book.html` → `99_Arquivo/99.8_MarcaLegada/brand-book.html`
  - `brand/preview-identidade.html` → `99_Arquivo/99.8_MarcaLegada/preview-identidade.html`
- **Relatórios `_relatorios/` → `99_Arquivo/99.7_RelatoriosAuditoria/` (11 arquivos, com sobrescrita se houver colisão):**
  - `_relatorios/*` → `99_Arquivo/99.7_RelatoriosAuditoria/*`
- **Remoção após movimentação:** remover diretórios vazios `brand/` e `_relatorios/` da raiz.

---

## 3. Tarefas Sequenciais de Execução

### Bloco 1 — Regularização de Pastas Externas (`brand/` e `_relatorios/`) e Núcleo de Comunicação/Design

- [x] **1.1. Consolidar `02_Tatico/02.1_DiretrizesEDesign/02.1.01_DiretrizesDeComunicacao.md`** *(promover de `slot` para `tipo: conteudo`, `status: validado`)*:
  - Ler `brand/brand-bookv2.md` e extrair integralmente para `02.1.01_DiretrizesDeComunicacao.md` (em seções numeradas `1.` a `7.`, sem metalinguagem de "Extraído/Proposta Nova" e sem depender de `[[01.3.01_PublicosEVPCBackup]]`):
    1. **Síntese Executiva e Hierarquia da Marca** (Módulo 0.2–0.4 resumido + Módulo 1.1: Grupo Marab invisível, `homeostatica` minúscula, **Algoritmo Emocional** e seus 8 elementos, fronteira anti-interpolação `01.4.06`).
    2. **Posicionamento Tático e Inimigo Comum** (Módulo 1.3 + ponteiro `[[01.3.05_Posicionamento]]`: Analfabetismo Emocional Herdado, "Enxugar Gelo", Supressão Silenciosa; regra de parceria com profissionais de cuidado).
    3. **Fronteira Epistemológica e Matriz de Compliance Verbal** (Módulo 2.2–2.4: Ciência dos Mecanismos vs. Prática Aplicada com postura afirmativa, Tabela Claims 3/4/5, Vocabulário Canônico vs. Proibido, Avisos Legais Obrigatórios por Ponto de Contato com regra STJ).
    4. **Engenharia Verbal, Voz Falsificável e Regras Anti-AI Tells** (Módulo 3.1–3.2: Arquétipo *Cientista Humanizado e Guia Lúcido*, Tabela *Somos / Não Somos*, regras canônicas de escrita e lista objetiva Anti-AI Tells incluindo zero travessões em roteiros/slides).
    5. **Modulação de Voz e Ganchos por Público e Produto** (Módulo 3.3–3.4: B2H, B2C 18+, B2B/NR-1, Executivos/Lideranças, 8 Micro-Audiências, voz interna de Gamificação e Comunidade).
    6. **Guardrails Operacionais por Formato e Conversão** (Módulo 5.1–5.2: matriz executiva para Videoaulas/Slides, Dossiês B2H, eBooks/Livros, Farmácia Emocional/PWA, Redes Sociais/SEO YMYL, Tráfego Pago com travas Meta/Google, B2B/Folhetos CMYK; regras Web/Pix `89%` vs. lojas e MGM).
    7. **Protocolo QA (Portões 1, 2, 3 e 5)** (Módulo 6.1–6.3 & 6.5: checklists eliminatórios antes da entrega + gatilhos de escalonamento ao Founder) + Histórico de alterações.
  - Atualizar frontmatter: `tipo: conteudo`, `bloco: Diretrizes e Design`, `status: validado`, `revisado: <DD/MM/YYYY HH:MM>`, `skill_origem: F3/E8 - diretrizes-de-comunicacao`, `depende_de: ["[[00.05_Constituicao]]", "[[00.09_GlossarioETaxonomia]]", "[[01.3.04_Identidade]]", "[[01.3.05_Posicionamento]]", "[[01.6.06_Regulatorio]]"]`.

- [x] **1.2. Atualizar `02_Tatico/02.1_DiretrizesEDesign/02.1.02_IdentidadeVisualEDesignSystem.md`**:
  - Incorporar o **Módulo 4** e o **Portão 4 (Seção 6.4)** de `brand/brand-bookv2.md`:
    - Manter seções existentes atualizadas e enriquecer com: restrições rígidas de logo (`0.5x` respiro, `16px`/`6mm` mínimo), tabela completa de cores (Brand Core, Dourados, Superfícies, Estado e 5 Grupos Emocionais com HEX/OKLCH/CMYK), diretriz primordial de `Cormorant Garamond`, padrões de layout Web/PWA (`<AppShell>`, `<FocusShell>`, wrappers, raios, sombras, mobile-first), elementos visuais proibidos + anti-"AI slop", **4 Templates de Prompts para Agentes de Design** (Peça Social, Capa/Folheto CMYK, Slide One-Page, Tela Web/PWA) e **Portão 4 — Checklist de QA Visual**.
  - Atualizar todos os caminhos internos de `brand/` para `02_Tatico/02.1_DiretrizesEDesign/ativos/` (`ativos/design-tokens.css`, `ativos/logos/*.svg`) e remover referências ativas a `brand/brand-book.md` / `brand/brand-book.html` (apontando apenas para `[[02.1.01_DiretrizesDeComunicacao]]` e `99_Arquivo/99.8_MarcaLegada/` como referência histórica se citado).
  - Adicionar `status: validado` no frontmatter e atualizar `revisado` e Histórico.

- [x] **1.3. Executar via Python a migração física de `brand/` e `_relatorios/`**:
  - Rodar script Python único para:
    1. Criar `02_Tatico/02.1_DiretrizesEDesign/ativos/logos/`, mover `brand/design-tokens.css` para `02_Tatico/02.1_DiretrizesEDesign/ativos/design-tokens.css` e os 5 SVGs de `brand/logos/` para `02_Tatico/02.1_DiretrizesEDesign/ativos/logos/` (sobrescrevendo se existir).
    2. Criar `99_Arquivo/99.8_MarcaLegada/` e mover `brand/brand-book.md`, `brand/brand-bookv2.md`, `brand/brand-book.html` e `brand/preview-identidade.html` para lá (sobrescrevendo se existir).
    3. Criar `99_Arquivo/99.7_RelatoriosAuditoria/` e mover **todos** os arquivos de `_relatorios/` para lá com sobrescrita (`shutil.move` para caminho completo de destino).
    4. Remover os diretórios vazios `brand/logos`, `brand/` e `_relatorios/` da raiz (`shutil.rmtree` somente se vazios ou após confirmar 100% dos arquivos movidos).
  - **Critério de conclusão:** `brand/` e `_relatorios/` não existem mais na raiz; 5 SVGs + `design-tokens.css` estão em `02_Tatico/02.1_DiretrizesEDesign/ativos/`; 4 arquivos legados estão em `99_Arquivo/99.8_MarcaLegada/`; 11 relatórios estão em `99_Arquivo/99.7_RelatoriosAuditoria/`.

- [x] **1.4. Ajustar configuração de saída em `auditoria/`**:
  - Em `auditoria/audit.py` (linha 62): alterar saída padrão de `raiz / "_relatorios"` para `raiz / "99_Arquivo" / "99.7_RelatoriosAuditoria"` (removendo `"_relatorios"` de `IGNORAR` apenas se necessário, mantendo `"99_Arquivo"` já ignorado por `regras.json`).
  - Em `auditoria/auditar_traducao.py` (linha 30): alterar `DEFAULT_OUT_FILE` para `Path("99_Arquivo/99.7_RelatoriosAuditoria/auditoria_traducao.md")`.
  - Em `auditoria/README.md`: atualizar a menção ao destino padrão dos relatórios para `99_Arquivo/99.7_RelatoriosAuditoria/`.
  - **Critério de conclusão:** Rodar `python3 auditoria/audit.py` depois não recria `_relatorios/` na raiz.

---

### Bloco 2 — Saneamento de `02_Tatico/`

- [x] **2.1. Sanear `02_Tatico/02.1_DiretrizesEDesign/02.1.03_Engajamento.md`**:
  - Adicionar `status: validado` no frontmatter e atualizar `revisado`.
  - Enxugar descrições redundantes da coluna *Finalidade / Regra* na Tabela de Pontuação (§1), mantendo exatamente todos os valores numéricos, conquistas, níveis e protocolos bônus intactos.
  - Corrigir a inconsistência do Histórico (linha 122 mencionava "Consolidador", enquanto a Seção 3 e `02.1.01` usam **Homeostático**) registrando nota esclarecedora no Histórico.
  - Adicionar na Seção 4 (*Indicação entre membros*) e Seção 6 (*Regras de negócio*) as travas operacionais vigentes:
    - Exclusão de benefício/comissão por indicação para médicos e dentistas (vedação CFM 2.460/2026 e CFO);
    - Teto de 5 indicações convertidas/mês por usuário com trava antifraude *server-side*;
    - Crédito dos 200 pontos somente após pagamento confirmado e superada a janela legal de cancelamento/estorno (7 dias).

- [x] **2.2. Sanear `02_Tatico/02.1_DiretrizesEDesign/02.1.04_Comunidade.md`**:
  - Adicionar `status: validado` no frontmatter e atualizar `revisado`.
  - Incluir explicitamente na tabela/texto da Seção 1 e 2: ausência de métricas competitivas de ego (sem contagem pública de seguidores ou ranking de popularidade) e SLA de revisão humana `< 2h` para publicações ocultadas automaticamente por palavras-chave de crise.
  - Substituir *"Volume de encaminhamentos: não mensurado até o momento"* (§3) por ponteiro operacional para `[[03.7.02_ProtocoloDeCrise]]` e `[[01.6.05_Metricas]]`.

- [x] **2.3. Revisar e padronizar todos os `[Slot]`s de `02_Tatico/`**:
  - Em **todos** os 7 slots restantes (`02.2.01`, `02.2.02`, `02.3.01`, `02.3.02`, `02.3.03`, `02.4.01`, `02.5.01`), adicionar `status: pendente` no frontmatter e atualizar `revisado`.
  - Classificar explicitamente a prioridade de ativação em cada arquivo (uma linha objetiva em `## 1. Especificação do slot`, mantendo os 4 campos obrigatórios de `00.04_Convencoes.md` §6.3):
    - **Crítico Pré-Lançamento (Parcial — Stack & Pagamentos):** `02.3.03_FornecedoresEParceiros.md` (consolidar provedores tech, vídeo/áudio, e-mail e gateway Web/Pix antes do MVP; lista de corretoras/parceiros B2B fica para a janela 12–24m).
    - **Pós-Lançamento / Pós-PMF (Trilha 3 de `00.06`):** `02.2.01_OrganogramaETopologia.md`, `02.2.02_OKRsEKPIsCicloAtual.md`, `02.3.01_PortfolioDeIniciativas.md`, `02.3.02_AlocacaoDeProjetosEDACI.md`, `02.4.01_SOP_Template.md`, `02.5.01_PDCA_CicloInicial.md`.

- [x] **2.4. Atualizar todos os mapas de `02_Tatico/` (`02.00` a `02.5.00`)**:
  - Adicionar `status: validado` no frontmatter de todos os 6 mapas (`02.00`, `02.1.00`, `02.2.00`, `02.3.00`, `02.4.00`, `02.5.00`).
  - Em `02.1.00_mapa.md`: mover `[[02.1.01_DiretrizesDeComunicacao]]` e `[[02.1.02_IdentidadeVisualEDesignSystem]]` para **Arquivos vigentes** (esvaziando *Slots previstos*), documentar a subpasta `ativos/` (tokens CSS e SVGs), corrigir o link legado `[[Pessoal/01.4_Solucao/01.4.00_mapa]]` → `[[01.4.00_mapa]]`, atualizar Seção 4 (*Documentos prioritários*) e Seção 7 (*Histórico*).
  - Nos mapas `02.2.00`, `02.3.00`, `02.4.00`, `02.5.00`: sinalizar na Seção 3 a classificação pré-lançamento (`02.3.03`) vs. pós-lançamento dos respectivos slots.

---

### Bloco 3 — Saneamento e Mapeamento de `03_Operacional/`

- [x] **3.1. Executar script Python determinístico nas pastas de alto volume (`03.2_ProdutoConteudo`, `03.4.01_Sintomas`, `03.4.02_Relatos`)**:
  - **Regra inegociável:** O script deve modificar **apenas o bloco frontmatter (`--- ... ---`)** e **apenas arquivos de mapa (`*.00_mapa.md`)**, preservando 100% do conteúdo/prosa dos arquivos de entrega sem ler ou imprimir corpo no chat.
  - Regras exatas do script para frontmatter (`revisado` = data/hora da execução no formato `DD/MM/YYYY HH:MM`):
    1. **`03_Operacional/03.2_ProdutoConteudo/03.2.07_LivrosEEbooks/03.2.07.01_EbooksEmocaoUnica/03_Perda/Luto_Ebook_PublicoGeral.md`** (sem frontmatter): inserir frontmatter YAML no topo (`tipo: conteudo`, `bloco: Produto e Conteudo`, `status: validado`, `resumo: "eBook de emoção única para Público Geral sobre Luto."`, `revisado: <DATA>`, `tags: [ebook, publico-geral, perda, luto]`).
    2. **Slots/Registros pendentes em `03.2`:**
       - `03.2.07_LivrosEEbooks/03.2.07.02_LivroTese/Outline_LivroTese.md` (`tipo: slot`) → `status: pendente`
       - `03.2.07_LivrosEEbooks/03.2.07.02_LivroTese/ResumoContinuo_LivroTese.md` (`tipo: registro`) → `status: pendente` *(aguarda redação dos capítulos do Livro-Tese)*
    3. **Todos os demais arquivos não-mapa de `03.2_ProdutoConteudo/`** (`03.2.01`, `03.2.02`, `03.2.03` + `00_ReferenciasCientificas.md`, `03.2.04.01`, `03.2.04.02` inclusive os 2 `rascunho-validado`, `03.2.04.03`, `03.2.06`, `03.2.07.01`, `03.2.07.03`, `03.2.08` + `03.2.08.01_PlaybookDossies.md`): garantir `status: validado` (substituindo `consolidado`, `rascunho-validado` ou inserindo `status: validado` quando ausente).
    4. **`03.4.01_Sintomas/` (15 arquivos):** substituir `status: consolidado` por `status: validado`.
    5. **`03.4.02_Relatos/` (15 arquivos + `03.4.02.01_PlanoRelatosPessoais.md`):** substituir `status: revisao` por `status: validado` e adicionar `status: validado` em `03.4.02.01_PlanoRelatosPessoais.md`.
    6. **Mapas existentes em `03.2` e `03.4.02`:** garantir `status: validado` no frontmatter de todos os `*_mapa.md`.

- [x] **3.2. Criar e atualizar os mapas-pai em `03.2` e `03.4` (seguindo `00.04_Convencoes.md` §5 e §5.4 — 7 seções fixas, sem sub-mapas nas pastas de emoção)**:
  - **Criar `03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies/03.2.08.00_mapa.md`:**
    - Padrão de 7 seções fixas + `status: validado`, indexando na Seção 3: `[[03.2.08.01_PlaybookDossies]]` primeiro e em seguida todos os 14 dossiês (`[[Abandono]]`, `[[Ansiedade]]`, `[[Medo]]`, `[[Rejeicao]]`, `[[Culpa]]`, `[[Humilhacao]]`, `[[Injustica]]`, `[[Vergonha]]`, `[[Luto]]`, `[[Solidao]]`, `[[Tristeza]]`, `[[Raiva]]`, `[[Traicao]]`, `[[EstresseClinico]]`) agrupados por `01_Ameaca`..`05_Estresse`.
  - **Atualizar `03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.00_mapa.md`:**
    - Adequar às 7 seções fixas + `status: validado` e indexar diretamente na Seção 3: `[[03.2.04.01.00_mapa]]` + os 14 roteiros `*_ProfissionaisSaude` (`03.2.04.02`) + os 14 roteiros `*_PublicoGeral` (`03.2.04.03`) agrupados por grupo emocional (preservando matriz/regras existentes nas seções apropriadas ou sintetizadas sem perda).
  - **Atualizar `03_Operacional/03.2_ProdutoConteudo/03.2.07_LivrosEEbooks/03.2.07.00_mapa.md`:**
    - Adicionar na Seção 3 (subseção `03.2.07.01_EbooksEmocaoUnica`) os links diretos de todos os 15 eBooks (`*_Ebook_PublicoGeral`) agrupados por grupo emocional, mantendo `Outline_LivroTese`, `ResumoContinuo_LivroTese` e `Outline_LivroCases`.
  - **Atualizar `03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/03.2.03.00_mapa.md`:**
    - Adequar às 7 seções fixas + `status: validado` e converter os 17 wikilinks com caminho completo (`[[03_Operacional/.../03.2.03.01.01_Medo]]`, `[[99_Arquivo/.../99.2.00_mapa]]`, `[[03_Operacional/.../03.2.04.00_mapa]]`) para wikilinks curtos (`[[03.2.03.01.01_Medo]]`, `[[99.2.00_mapa]]`, `[[03.2.04.00_mapa]]`).
  - **Atualizar `03_Operacional/03.2_ProdutoConteudo/03.2.00_mapa.md`:**
    - Remover escapes `\` nos wikilinks da tabela e incluir `[[03.2.08.00_mapa]]` (*Dossiês Científicos B2H*) na Seção 3 e Seção 4.
  - **Criar `03_Operacional/03.4_Marketing/03.4.01_Sintomas/03.4.01.00_mapa.md`:**
    - Padrão de 7 seções fixas + `status: validado`, indexando na Seção 3 todos os 15 arquivos (`[[03.4.01.01.01_Medo]]`..`[[03.4.01.05.02_EstresseClinico]]`) agrupados por `03.4.01.01_Ameaca`..`05_Estresse`, com relação para `[[03.4.00_mapa]]`, `[[03.2.03.00_mapa]]`, `[[02.1.01_DiretrizesDeComunicacao]]`.
  - **Atualizar `03_Operacional/03.4_Marketing/03.4.00_mapa.md`:**
    - Incluir `[[03.4.01.00_mapa]]` (Sintomas por Emoção) e `[[03.4.02.00_mapa]]` (Relatos Pessoais) na Seção 3 (*Subáreas de ativo e conteúdo de marketing*) e Seção 4.

- [x] **3.3. Atualizar `auditoria/regras.json` (`prefixos_sem_mapa`)**:
  - Incluir em `prefixos_sem_mapa` as pastas-pai cujas subpastas de grupo emocional / subprodutos são indexadas pelo mapa-pai (`00.04_Convencoes.md` §5.4):
    - `"03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.02_ProfissionaisSaude"`
    - `"03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo/03.2.04.03_PublicoGeral"`
    - `"03_Operacional/03.2_ProdutoConteudo/03.2.07_LivrosEEbooks"`
    - `"03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies"`
    - `"03_Operacional/03.4_Marketing/03.4.01_Sintomas"`
    - `"03_Operacional/03.4_Marketing/03.4.02_Relatos"`
    - `"_planos"` *(staging temporário de planos)*

- [x] **3.4. Regularizar o órfão `03.1.08_MensagensPlataforma.md` e arquivos vigentes de `03.1` e `03.01`**:
  - Converter `03_Operacional/03.1_ProdutoTecnologia/03.1.08_MensagensPlataforma.md` em `[Slot]` oficial (`tipo: slot`, `bloco: Produto e Tecnologia`, `status: pendente`, `skill_origem: "F4/E13 - executora-de-projetos-e-tarefas"`, `depende_de: ["[[00.05_Constituicao]]", "[[02.1.01_DiretrizesDeComunicacao]]", "[[03.1.06_MapaDoSite]]"]`) com os 4 campos padronizados de `00.04_Convencoes.md` §6.3 para armazenar as 365 mensagens aleatórias do topo do Dashboard.
  - Indexar `[[03.1.08_MensagensPlataforma]]` em `03_Operacional/03.1_ProdutoTecnologia/03.1.00_mapa.md` (subseção *Slots previstos*) e em `00_Nucleo/00.03_IndiceDePerguntas.md`.
  - Adicionar `status: validado` no frontmatter de `03.01_HotStateSnapshots.md`, `03.1.04_LogicaDosQuestionarios.md`, `03.1.05_TechStack.md`, `03.1.06_MapaDoSite.md` e `03.1.07_Permissoes.md`.
  - Corrigir o link legado `[[Pessoal/01.4_Solucao/01.4.00_mapa]]` → `[[01.4.00_mapa]]` em `03.1.00_mapa.md` (linha 62) e `03.7.00_mapa.md` (linha 55).

- [x] **3.5. Revisar e classificar todos os `[Slot]`s operacionais (`03.1`, `03.3`, `03.4`, `03.5`, `03.6`, `03.7`, `03.8`)**:
  - Adicionar `status: pendente` no frontmatter de todos os 17 `[Slot]`s operacionais abaixo + `03.1.08`, registrando em `## 1. Especificação do slot` sua onda/prioridade:
    - **Críticos Pré-Lançamento (Ferramenta Online MVP B2H+B2C):**
      - `03.1.01_PRD.md`, `03.1.02_Specs.md`
      - `03.3.01_TermosEPrivacidade.md`, `03.3.03_ChecklistsCompliance.md`
      - `03.4.02_CampanhasECopys.md`
      - `03.7.01_ScriptsDeSuporte.md`, `03.7.02_ProtocoloDeCrise.md`, `03.7.03_GuiaDeModeracao.md`
      *(Nota: também registrar em `03.2.05.00_mapa.md` que os roteiros de áudio da Farmácia Emocional são críticos para o MVP.)*
    - **Pós-Lançamento / Operação Contínua (Pós-MVP imediato):**
      - `03.1.03_Logs.md`, `03.1.08_MensagensPlataforma.md` (ou pré-lançamento opcional), `03.4.01_CalendarioEditorial.md`, `03.6.01_FluxoDeCaixaOperacional.md`, `03.6.02_FinOpsIA.md`, `03.8.01_PROJ-01_Modelo.md`.
    - **Onda B2B (12–24 meses, Pós-PMF):**
      - `03.3.02_AnexoConformidadeNR1.md`, `03.5.01_PlaybookComercialB2B.md`, `03.5.02_CalculadoraROI.md`, `03.5.03_PipelineParcerias.md`.
      *(Observação para decisão do Founder na execução: se preferir ocultar B2B de `03_Operacional` até atingir PMF, mover `03.3.02` e `03.5.01`–`03.5.03` para `99_Arquivo/99.6_DemandasPontuais/`; por padrão deste plano, mantê-los como `status: pendente` marcados como `Onda B2B (12–24m)` por constarem na Constituição `00.05` §3 e §7.)*

- [x] **3.6. Atualizar todos os demais mapas de `03_Operacional/` (`03.00`, `03.1.00`, `03.3.00`, `03.5.00`, `03.6.00`, `03.7.00`, `03.8.00`)**:
  - Adicionar `status: validado` no frontmatter de cada mapa, atualizar `revisado` e refletir as classificações dos slots e remoção de links legados na Seção 3 e Seção 7.

---

### Bloco 4 — Sincronização Final, Auditoria Determinística e Fechamento

- [x] **4.1. Atualizar `99_Arquivo/99.00_mapa.md`**:
  - Catalogar as novas entradas `99.7_RelatoriosAuditoria/` (11 relatórios consolidados de `_relatorios/`) e `99.8_MarcaLegada/` (4 arquivos superados de `brand/`) e atualizar `revisado` + Histórico.

- [x] **4.2. Sincronizar `00_Nucleo/00.03_IndiceDePerguntas.md`, `00.06_FluxoDeTrabalhoESkills.md` e `00.08_RegistroDeDecisoesADR.md`**:
  - Em `00.03_IndiceDePerguntas.md`:
    - Verificar linha de `[[02.1.01_DiretrizesDeComunicacao]]` (agora vigente);
    - Na Seção 9 (*Camada Operacional*), adicionar/atualizar ponteiros para `[[03.1.08_MensagensPlataforma]]`, `[[03.2.05.00_mapa|Farmácia Emocional]]`, `[[03.2.08.00_mapa|Dossiês Científicos B2H]]`, `[[03.4.01.00_mapa|Sintomas por Emoção]]` e `[[03.4.02.00_mapa|Relatos Pessoais]]`.
  - Em `00.06_FluxoDeTrabalhoESkills.md`:
    - Na Trilha 1 (§2) e Tabela (§3), remover referência de pendência de `02.1.01` (já entregue) e atualizar caminho de `design-tokens.css` para `02_Tatico/02.1_DiretrizesEDesign/ativos/design-tokens.css`.
  - Em `00.08_RegistroDeDecisoesADR.md`:
    - Registrar **`ADR-006`** (`13/12/2026 | Vault v2.0 (Fase 4)`): consolidação de `brand/` em `02.1.01` + `02.1.02` + `02.1_DiretrizesEDesign/ativos/`, arquivamento de `_relatorios/` e marca legada em `99_Arquivo`, padronização de `status:` em `02_Tatico` e `03_Operacional`, formalização de mapas-pai sem sub-mapas de emoção (`03.2.04`, `03.2.07`, `03.2.08`, `03.4.01`) e priorização dos `[Slot]`s pré-lançamento vs. pós-lançamento.

- [x] **4.3. Atualizar `PROJECT_STATE.md`**:
  - Seção 2: remover `_relatorios/` e registrar `99_Arquivo/99.7_RelatoriosAuditoria/`.
  - Seção 3: atualizar link de `design-tokens.css` para `02_Tatico/02.1_DiretrizesEDesign/ativos/design-tokens.css` e `02.1.01_DiretrizesDeComunicacao.md`.
  - Seção 4: registrar entrega integral da **Fase 4** e definir o **próximo passo exato** (Execução dos entregáveis críticos pré-lançamento — Trilha 1 de `00.06`: roteiros de áudio da Farmácia Emocional `03.2.05`, fornecedores tech/pagamentos `02.3.03`, PRD/Specs `03.1.01`–`03.1.02`, Termos/Protocolo de Crise `03.3.01`/`03.7.02` e build web).

- [x] **4.4. Rodar Auditoria Determinística (Critério de Aceite Final)**:
  - Executar no terminal:
    - `python3 auditoria/audit.py` → verificar **0** `LINK_QUEBRADO`, **0** `MAPA_AUSENTE`, **0** `CAMPO_AUSENTE` e confirmar que `_relatorios/` **não** foi recriado na raiz.
    - `python3 auditoria/auditar_conteudo.py` → verificar **0 apontamentos** (confirmando que os textos de `03.2` não sofreram alteração).
    - Script rápido Python de conferência: verificar 0 arquivos sem `status:` válido (`validado`, `rascunho`, `pendente`, `obsoleto`) em `02_Tatico` e `03_Operacional`.

- [x] **4.5. Arquivar este plano executado (`AGENTS.md` §4.3)**:
  - Marcar todos os checkboxes `- [x]` deste plano;
  - Mover este arquivo de `_planos/PLAN-20261213-1750_SaneamentoTaticoOperacional.md` para `99_Arquivo/99.6_PlanosExecutados/PLAN-20261213-1750_SaneamentoTaticoOperacional.md`;
  - Registrar a entrada na tabela de `99_Arquivo/99.00_mapa.md`.

---

## 4. Script Python de Referência para o Bloco 3 (Tarefas 3.1 e 3.2)

> Executar em etapa única na Fase 4 para tratar as 132 notas das pastas de alto volume sem carregar textos no chat. Revisar a saída resumida no terminal (apenas contagens e caminhos) e conferir o `git diff` ou amostra de cabeçalho YAML.

```python
#!/usr/bin/env python3
"""Padroniza status no frontmatter de 03.2, 03.4.01 e 03.4.02 sem tocar no corpo dos arquivos."""
import re
from datetime import datetime
from pathlib import Path

AGORA = datetime.now().strftime("%d/%m/%Y %H:%M")

PENDENTES_032 = {
    "Outline_LivroTese.md",
    "ResumoContinuo_LivroTese.md",
}

def atualizar_frontmatter(path: Path, novo_status: str, padrao_luto: bool = False) -> str:
    texto = path.read_text(encoding="utf-8")
    if not texto.startswith("---\n"):
        if padrao_luto:
            fm = (
                "---\n"
                "tipo: conteudo\n"
                "bloco: Produto e Conteudo\n"
                f"status: {novo_status}\n"
                'resumo: "eBook de emoção única para Público Geral sobre Luto."\n'
                f"revisado: {AGORA}\n"
                "tags:\n"
                "  - ebook\n"
                "  - publico-geral\n"
                "  - perda\n"
                "  - luto\n"
                "---\n\n"
            )
            path.write_text(fm + texto.lstrip(), encoding="utf-8")
            return "FM_CRIADO"
        return "SEM_FM_IGNORADO"

    fim = texto.find("\n---\n", 4)
    if fim < 0:
        fim = texto.find("\n---", 4)
    if fim < 0:
        return "FM_INVALIDO"

    bloco_fm = texto[4:fim]
    resto = texto[fim:]

    if re.search(r"^status:\s*.*$", bloco_fm, flags=re.M):
        novo_fm = re.sub(r"^status:\s*.*$", f"status: {novo_status}", bloco_fm, count=1, flags=re.M)
    elif re.search(r"^bloco:\s*.*$", bloco_fm, flags=re.M):
        novo_fm = re.sub(r"^(bloco:\s*.*)$", rf"\1\nstatus: {novo_status}", bloco_fm, count=1, flags=re.M)
    else:
        novo_fm = bloco_fm + f"\nstatus: {novo_status}"

    if novo_fm != bloco_fm:
        path.write_text("---\n" + novo_fm + resto, encoding="utf-8")
        return f"ATUALIZADO->{novo_status}"
    return "INALTEIRADO"

bases = [
    Path("03_Operacional/03.2_ProdutoConteudo"),
    Path("03_Operacional/03.4_Marketing/03.4.01_Sintomas"),
    Path("03_Operacional/03.4_Marketing/03.4.02_Relatos"),
]

contagem = {}
for base in bases:
    for f in sorted(base.rglob("*.md")):
        if f.name in PENDENTES_032:
            st = "pendente"
        else:
            st = "validado"
        res = atualizar_frontmatter(f, st, padrao_luto=(f.name == "Luto_Ebook_PublicoGeral.md"))
        contagem[res] = contagem.get(res, 0) + 1

print("Resumo atualizacao frontmatter:", contagem)
```
