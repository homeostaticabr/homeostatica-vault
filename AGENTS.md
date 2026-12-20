---
description: Governança obrigatória do cofre 02_Homeostatica — inicialização enxuta, contrato de leitura em três níveis, governança de edição e protocolo de planos.
---

# Governança Obrigatória do Cofre (`02_Homeostatica`)

> Fonte única de governança do workspace (`.agent/rules/00-governanca-vault.md` atua apenas como gatilho `always_on`).

Cumpra estas instruções antes de consultar, criar ou editar qualquer documento do cofre.

## Inicialização de sessão

Ao iniciar uma sessão, execute a leitura obrigatória nesta ordem:

1. `00_Nucleo/00.00_mapa.md` — Porta de entrada das cinco camadas e estrutura ativa do cofre.
2. `01_Estrategia/01.01_Identidade.md` (somente a seção `## Síntese decisória`, ~40 primeiras linhas) — Contexto enxuto de Nível 1 na operação padrão; leia o arquivo inteiro apenas em tarefas de marca, manifesto ou estratégia.

Antes de buscar um tema específico, consulte `00_Nucleo/00.02_IndiceDePerguntas.md` para localizar o arquivo dono exato.

Sempre que a tarefa exigir papéis específicos de agente, criação ou edição de documentos, leia também:

- `00_Nucleo/00.01_Agentes.md` — Permissões de escrita e Reading Packs por função.
- `00_Nucleo/00.03_Convencoes.md` — Padrões de camadas, nomenclatura, frontmatter YAML, mapas de 3 seções, redação ASD-STE100 e propagação de mudanças.

## Contrato de leitura e acesso

O cofre opera em três níveis progressivos para manter o contexto enxuto e preciso:

- **Nível 1 (Contexto universal enxuto):** Leia a `## Síntese decisória` de `01_Estrategia/01.01_Identidade.md` em toda sessão. Em caso de conflito, prevalece o **arquivo dono do tema**; `01_Estrategia/01.12_Regulatorio.md` rege limites legais e `00_Nucleo/00.03_Convencoes.md` rege normas do cofre.
- **Nível 2 (Reading Pack da função):** Carregue exclusivamente os arquivos e seções indicados para o papel em `00_Nucleo/00.01_Agentes.md`, priorizando a `## Síntese decisória` de arquivos extensos, as diretrizes de `02_Tatico/` e o pacote ativo `PROJ-XX` em `03_Operacional/03.8_PlanosDeExecucao/`.
- **Nível 3 (Consulta pontual):** Para verificar indicadores externos de pesquisa, benchmarks ou travas de referência, consulte apenas a entrada correspondente em `00_Nucleo/00.06_LivroRazao.md` ou delegue a leitura pontual a um subagente isolado.
- **Acesso a `99_Arquivo/`:** Consulte pastas ou arquivos em `99_Arquivo/` exclusivamente mediante autorização expressa do fundador para a tarefa em curso.

## Edição, escrita e lacunas

Toda alteração no cofre segue integralmente `00_Nucleo/00.03_Convencoes.md`. Mantenha cinco diretrizes ativas em qualquer entrega:

- **Dono único:** Concentre cada tema em seu arquivo dono e use wikilink curto (`[[NomeDoArquivo]]`) como referência após o texto explicativo.
- **Estado vigente e escrita positiva:** Redija o corpo dos documentos em português (PT-BR), com estilo ASD-STE100 discursivo e afirmações positivas. Reserve registros de revisões futuras para a seção final `## Histórico de alterações`.
- **Respeito às camadas:** Organize os documentos dentro das cinco camadas oficiais (`00_Nucleo`, `01_Estrategia`, `02_Tatico`, `03_Operacional` e `99_Arquivo`), reservando `_planos/` na raiz apenas para planos ativos de sessão e `02_Tatico/02.09_Brand/` para ativos executáveis de design.
- **Tratamento de lacunas:** Quando faltar uma decisão registrada, sinalize a pendência inline com `[Slot: <descrição>]` e escale o tema ao fundador.
- **Propagação:** Ao criar, renomear, mover ou encerrar arquivos e projetos, sincronize os mapas afetados, `00_Nucleo/00.02_IndiceDePerguntas.md`, `00_Nucleo/00.05_Decisoes.md` e `03_Operacional/03.01_HotStateSnapshots.md` conforme `00_Nucleo/00.03_Convencoes.md`.

## Protocolo de planos de execução

Use este fluxo para qualquer plano de tarefas ou reestruturação multi-etapas:

- **Saída em arquivo:** Salve o plano detalhado em `_planos/PLAN-AAAAMMDD-HHMM_TemaCurto.md`, utilizando data e hora atuais. Responda no chat apenas com um resumo de até 3 linhas e o link para o arquivo criado.
- **Estrutura objetiva:** Inclua objetivo, escopo fechado, lista exata de arquivos a ler ou editar, tarefas numeradas com checkboxes (`- [ ] 1.1`, `- [ ] 1.2`) e critério claro de conclusão para viabilizar execução direta por modelos rápidos.
- **Encerramento e arquivamento:** Marque cada tarefa concluída (`- [x]`) durante a execução. Ao concluir 100% das tarefas, mova o arquivo de `_planos/` para `99_Arquivo/99.6_PlanosExecutados/` e registre a entrada consolidada em `99_Arquivo/99.6_PlanosExecutados/99.6.00_mapa.md` (ou em `[[99.00_mapa]]` conforme `00.03_Convencoes.md`, mediante autorização do fundador para tocar `99_Arquivo/`).
