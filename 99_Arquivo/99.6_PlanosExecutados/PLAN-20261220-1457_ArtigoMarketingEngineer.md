---
tipo: plano
bloco: Planos
responsavel: Founder (Bruno) e Escritor do Cofre
status: concluido
resumo: "Plano de execução para arquivar o artigo How to Become a Marketing Engineer traduzido para PT-BR em 99_Arquivo/99.9_DemandasPontuais, com as 9 imagens nomeadas e incorporadas no Markdown."
revisado: 20/12/2026
tags:
  - plano
  - arquivo
  - marketing
  - traducao
---

# Plano de Execução — Artigo Marketing Engineer em PT-BR

## Objetivo e escopo fechado

Arquivar em `99_Arquivo/99.9_DemandasPontuais/` a tradução integral para PT-BR do artigo *How to Become a Marketing Engineer* (Shann³, 10/09/2026), com as 9 imagens originais em pasta de mesmo nome do arquivo e incorporadas no corpo da nota.

## Arquivos a criar ou editar

- Criar: `99_Arquivo/99.9_DemandasPontuais/99.6.05_ArtigoMarketingEngineer.md`
- Criar pasta: `99_Arquivo/99.9_DemandasPontuais/99.6.05_ArtigoMarketingEngineer/` com 9 JPGs renomeados
- Editar: `99_Arquivo/99.9_DemandasPontuais/99.6.00_mapa.md` (Seções 3, 4 e 7)
- Editar: `99_Arquivo/99.00_mapa.md` (Seção 7, histórico)
- Editar: `99_Arquivo/99.6_PlanosExecutados/99.6.00_mapa.md` ao arquivar este plano
- Mover: este plano para `99_Arquivo/99.6_PlanosExecutados/`

## Tarefas numeradas

- [x] 1.1 Extrair o JSON do X Article e as 9 imagens em resolução original via rota gratuita `api.fxtwitter.com` (custo US$ 0,00).
- [x] 1.2 Mapear posição de cada imagem no texto e conferir os 9 arquivos.
- [x] 1.3 Criar este plano em `_planos/`.
- [x] 2.1 Copiar as 9 imagens para `99_Arquivo/99.9_DemandasPontuais/99.6.05_ArtigoMarketingEngineer/` com nomes descritivos em PT-BR.
- [x] 2.2 Salvar `99.6.05_ArtigoMarketingEngineer.md` com frontmatter, síntese decisória, tradução integral, tabelas traduzidas, blocos técnicos preservados e embeds `![[...]]`.
- [x] 3.1 Atualizar `99.6.00_mapa.md` com o novo item nas Seções 3 e 4 e registro na Seção 7, além do histórico de `99.00_mapa.md`.
- [x] 3.2 Rodar `python3 auditoria/audit.py --stdout` e corrigir achados relacionados.
- [x] 4.1 Auditar a entrega com subagente de contexto limpo (fidelidade, imagens, links e frontmatter): aprovada sem divergências, apenas um espaço cosmético em diagrama ASCII já corrigido.
- [x] 4.2 Corrigir divergências apontadas na auditoria.
- [x] 4.3 Arquivar o plano em `99_Arquivo/99.6_PlanosExecutados/` e atualizar o mapa da pasta.
- [x] 4.4 Remover arquivos temporários de captura em `/private/var/folders/.../opencode/marketing-article` e `/marketing-engineer-images`.

## Critério de conclusão

Nota traduzida presente em `99.6.05_ArtigoMarketingEngineer.md`, 9 imagens na pasta homônima e todas incorporadas no Markdown, mapa atualizado, auditoria determinística sem erros novos e auditoria de subagente aprovada.
