# Auditoria deterministica

Roda sobre o vault sem consumir tokens de IA e sem alterar nenhuma nota.

## Como rodar

Na raiz de `02_Homeostatica`:

```sh
python3 auditoria/audit.py
```

Para contar os achados sem gravar arquivos:

```sh
python3 auditoria/audit.py --stdout
```

Para limitar a quantidade de itens por relatorio:

```sh
python3 auditoria/audit.py --top 10
```

## Escopo

- **Integridade estrutural (`checagens/integridade.py`):** links quebrados (preservando ponteiros válidos para `99_Arquivo`), campos obrigatórios ausentes, pastas sem mapa e referências numéricas sem definição.
- **Ambiguidade (`checagens/ambiguidade.py`):** marcadores não resolvidos e valores numéricos divergentes para o mesmo rótulo.
- **Caminhos dos agentes (`checagens/caminhos.py`):** simulação dos Pacotes de Leitura a partir da tabela em `00.01_Agentes.md`, com checagem de isolamento (`99_Arquivo`), separação estratégica e peso do pacote.
- **Acionabilidade (`checagens/acionabilidade.py`):** densidade de afirmações com raiz de execução e apoio de dono, prazo ou número, repetição de texto entre arquivos e frases de enquadramento.
- **Referências científicas (`checagens/referencias.py`):** paridade entre `00_ReferenciasCientificas.md`, catálogo EN e os 15 textos-base de emoções (contagem, desenhos de estudo, palavras e citações Vancouver).

Acionabilidade é uma heurística. O relatório apresenta candidatos com métricas, não decide o que é descartável.

## Scripts adicionais

- **`auditar_conteudo.py`:** valida roteiros de vídeo (`03.2.04`), planejamento (`03.2.06`), livros/eBooks (`03.2.07`), dossiês B2H (`03.2.08`) e `01.06_Portfolio.md` contra travessões, vetos regulatórios/posicionamento, paridade de slides, teto de menções ao dossiê e citações Vancouver. Use `--dossies` para incluir `03.2.03`.
- **`auditar_traducao.py`:** compara os textos-base em inglês (`99_Arquivo/99.4_TextosEmocoesIngles`) com as traduções PT-BR (`03.2.03_TextosDasEmocoes`) verificando fidelidade das referências, paridade de seções/citações, números e vazamento de inglês (retorna código `1` quando há erros).

## Arquivos

- `audit.py`: entrada de linha de comando e orquestração.
- `regras.json`: única fonte de padrões, léxicos, limiares e exclusões.
- `notas.py`: leitura de frontmatter, corpo e índice de wikilinks.
- `checagens/`: uma função `verificar` por categoria, todas com a mesma assinatura (`integridade`, `ambiguidade`, `caminhos`, `acionabilidade`, `referencias`).
- `relatorio.py`: gravação do resumo, de um arquivo por categoria e de `detalhes.csv`.
- `auditar_conteudo.py` e `auditar_traducao.py`: auditores especializados de conteúdo e tradução.

## Saida

Os relatórios são gravados em `99_Arquivo/99.7_RelatoriosAuditoria/`. As pastas `auditoria/` e `99_Arquivo/` são ignoradas pela leitura padrão de `audit.py`, para auditar apenas o cofre ativo.
