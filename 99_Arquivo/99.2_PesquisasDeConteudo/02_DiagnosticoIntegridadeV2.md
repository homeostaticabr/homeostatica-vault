---
tipo: diagnostico
bloco: Arquivo
revisado: 07/12/2026 09:43
tags: [arquivo, auditoria, integridade, v2, fase-0]
---

# Diagnóstico de Integridade V2 — Fase 0 (15 Emoções)

Gerado deterministicamente em `07/12/2026 09:43` usando `fontes_manifesto.json` (`include: true`) como fonte oficial da verdade.

## 1. Resumo por Emoção

| Emoção | Manifesto | Índice | Sec.8 EN | Sec.8 PT | Órfãs EN/PT | Não citadas EN/PT | Inválidas (abstract) | Paridade Citações EN=PT |
| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |
| Medo (`Medo`) | 24 | 24 | 26 | 26 | 2/2 | 0/0 | 2 | OK |
| Ansiedade (`Ansiedade`) | 24 | 24 | 24 | 24 | 0/0 | 0/0 | 0 | OK |
| Rejeição (`Rejeicao`) | 23 | 23 | 23 | 23 | 0/0 | 0/0 | 0 | OK |
| Abandono (`Abandono`) | 14 | 14 | 14 | 14 | 0/0 | 0/0 | 0 | OK |
| Culpa (`Culpa`) | 26 | 26 | 26 | 26 | 0/0 | 4/4 | 0 | OK |
| Vergonha (`Vergonha`) | 19 | 19 | 19 | 19 | 0/0 | 1/1 | 0 | OK |
| Humilhação (`Humilhacao`) | 21 | 21 | 21 | 21 | 0/0 | 0/0 | 0 | OK |
| Injustiça (`Injustica`) | 21 | 21 | 21 | 21 | 0/0 | 0/0 | 0 | OK |
| Luto (`Luto`) | 25 | 25 | 25 | 25 | 0/0 | 0/0 | 0 | OK |
| Tristeza (`Tristeza`) | 19 | 19 | 19 | 19 | 0/0 | 0/0 | 0 | OK |
| Solidão (`Solidao`) | 13 | 13 | 13 | 13 | 15/15 | 0/0 | 0 | OK |
| Raiva (`Raiva`) | 19 | 19 | 19 | 19 | 0/0 | 0/0 | 0 | DIFF |
| Traição (`Traicao`) | 20 | 20 | 20 | 20 | 0/0 | 1/1 | 0 | OK |
| Burnout (`Burnout`) | 23 | 23 | 23 | 23 | 0/0 | 0/0 | 0 | OK |
| Estresse Clínico (`EstresseClinico`) | 27 | 27 | 27 | 27 | 0/0 | 0/0 | 0 | OK |

## 2. Fontes Inválidas Detectadas (Apenas Abstract / Paywall)

### Medo
- **Ref (3)** `58ad4cdd-c7ce-4949-ae6c-753edc2f4850` — Allostatic interoceptive overload across psychiatric and neurological conditions - PMC (`chars=208421`) — Seção 9 EN: Marcado como landing page/abstract
- **Ref (20)** `99c01b2e-944a-4d99-89cd-693b46d3dd31` — Stress and Heart Rate Variability: A Meta-Analysis and Review of the Literature - PMC (`chars=99069`) — Seção 9 EN: Marcado como landing page/abstract

## 3. Auditoria da Tabela Seção 0 (`00_ReferenciasCientificas.md` e `99.4.00`)

### PT (00_ReferenciasCientificas.md)
- **Medo**: Total na tabela (26) != manifesto (24)
  - Atual: `['26', '4', '1', '3', '3', '1', '13', '1']`
  - Recalculado: `[24, 6, 0, 3, 3, 1, 10, 1]`
- **Culpa**: Soma das 7 colunas (52) != Total (26)
  - Atual: `['26', '1', '5', '4', '9', '7', '0', '26']`
  - Recalculado: `[26, 6, 2, 4, 2, 5, 7, 0]`
- **Injustica**: Valor não numérico em 'Pré-clínicos / Animal': 'Consolidado (EN)'
  - Atual: `['21', '6', '8', '3', '4', '0', '21', 'Consolidado (EN)']`
  - Recalculado: `[21, 2, 0, 7, 4, 7, 1, 0]`
### EN (99.4.00_ReferenciasCientificas.md)
- **Medo**: Total na tabela (26) != manifesto (24)
  - Atual: `['26', '4', '1', '3', '3', '1', '13', '1']`
  - Recalculado: `[24, 6, 0, 3, 3, 1, 10, 1]`
- **Culpa**: Soma das 7 colunas (52) != Total (26)
  - Atual: `['26', '1', '5', '4', '9', '7', '0', '26']`
  - Recalculado: `[26, 6, 2, 4, 2, 5, 7, 0]`
- **Injustica**: Valor não numérico em 'Pré-clínicos / Animal': 'Consolidado (EN)'
  - Atual: `['21', '6', '8', '3', '4', '0', '21', 'Consolidado (EN)']`
  - Recalculado: `[21, 2, 0, 7, 4, 7, 1, 0]`

## 4. Detalhes de Desvios Estruturais / Citações

### Medo (`Medo`)
- Contagem Seção 8 (EN=26, PT=26) diverge do manifesto (24).
- Citações órfãs: EN=[25, 26], PT=[25, 26].
### Culpa (`Culpa`)
- Referências não citadas no corpo: EN=[4, 9, 14, 20], PT=[4, 9, 14, 20].
### Vergonha (`Vergonha`)
- Referências não citadas no corpo: EN=[14], PT=[14].
### Solidão (`Solidao`)
- Citações órfãs: EN=[35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 54], PT=[35, 36, 37, 38, 39, 40, 41, 42, 43, 44, 45, 46, 47, 48, 54].
### Raiva (`Raiva`)
- Paridade de citações EN (535) vs PT (533), delta=-2; só EN=[], só PT=[].
### Traição (`Traicao`)
- Referências não citadas no corpo: EN=[9], PT=[9].
