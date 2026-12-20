#!/usr/bin/env python3
"""Auditoria determinística de integridade V2, saneamento de fontes inválidas e recálculo de catálogos.

Por que existe:
    Antes de gastar tokens de LLM ou cota do NotebookLM na auditoria científica,
    é necessário travar a integridade estrutural das 15 pastas científicas a custo zero:
      1. Usa `fontes_manifesto.json` (`include: true`) como fonte oficial da verdade e
         cruza com o `Canonical Vancouver Index` de `fichas_consolidadas.md` e a Seção 8
         dos relatórios EN (`99.4`) e PT (`03.2.03`).
      2. Verifica citações órfãs, referências não citadas e paridade de citações EN vs. PT.
      3. Detecta fontes inválidas (apenas abstract / landing page / paywall) e oferece
         rotina automática de exclusão + renumeração canônica Vancouver (0 cota NotebookLM).
      4. Audita e recalcula a tabela da Seção 0 de `00_ReferenciasCientificas.md` e
         `99.4.00_ReferenciasCientificas.md` a partir dos desenhos de estudo das fichas ativas.

TODO:
    - Fase posterior (após aprovação da auditoria científica): propagar remapeamento de
      citações para os relatórios finais PT-BR e roteiros de vídeo (`03.2.04`).
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
VAULT_ROOT = BASE_DIR.parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
CONFIG_PATH = SCRIPTS_DIR / "config_pastas.json"
EXTRACOES_DIR = BASE_DIR / "extracoes"

CATALOGO_PT = VAULT_ROOT / "03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes/00_ReferenciasCientificas.md"
CATALOGO_EN = VAULT_ROOT / "99_Arquivo/99.4_TextosEmocoesIngles/99.4.00_ReferenciasCientificas.md"
DIAGNOSTICO_OUT = BASE_DIR / "02_DiagnosticoIntegridadeV2.md"

# Padrões de alta precisão para detectar fontes que não tiveram o texto completo ingerido
PADROES_ABSTRACT_ONLY = [
    (re.compile(r"landing\s+pages?\s*(?:/|\()\s*abstract", re.I), "Marcado como landing page/abstract"),
    (re.compile(r"only\s+(the\s+)?(journal\s+)?landing\s+pages?", re.I), "Apenas landing page indexada"),
    (re.compile(r"\babstract[- ]only\b", re.I), "Marcado como abstract-only"),
    (re.compile(r"\bonly\s+(the\s+)?abstract\b", re.I), "Apenas abstract disponível"),
    (re.compile(r"\b(paywall|login[- ]wall)\b", re.I), "Bloqueio por paywall/login-wall"),
    (re.compile(r"full[- ]text\s+(is\s+)?(not\s+available|unavailable|not\s+provided|not\s+indexed|missing)", re.I), "Full-text indisponível"),
    (re.compile(r"(restricted|limited)\s+to\s+(the\s+)?(title,?\s+)?(abstract|summary|metadata)", re.I), "Acesso restrito a resumo/metadados"),
    (re.compile(r"does\s+not\s+contain\s+(the\s+)?full[- ]text", re.I), "Fonte sem corpo integral"),
    (re.compile(r"precluding\s+extraction\s+of\s+full[- ]text", re.I), "Sem extração full-text"),
    (re.compile(r"apenas\s+(o\s+)?(resumo|abstract)", re.I), "Marcado como apenas resumo"),
]

# Categorias oficiais da tabela `## 0.` em ordem exata de colunas
COLUNAS_ESTUDO = [
    "Meta-análises",
    "Revisões Sistemáticas",
    "Ensaios / Lab / fMRI",
    "Coortes Longitudinais",
    "Transversais",
    "Revisões Narrativas / Conceituais",
    "Pré-clínicos / Animal",
]

# Limiar conservador herdado da triagem V2 para sinalizar fontes suspeitas de resumo curto
MIN_CHARS_FULLTEXT = 8000


def carregar_aprovadas(manifesto_path: Path) -> list[dict]:
    """Retorna fontes include=true na ordenação determinística oficial de extrair_por_fonte.py."""
    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    aprovadas = [
        f for f in manifesto.get("fontes", [])
        if f.get("include") is True and f.get("id")
    ]
    return sorted(aprovadas, key=lambda f: (f.get("title") or "").lower())


def ler_indice_consolidado(consolidado_path: Path) -> list[dict]:
    """Lê apenas a tabela `Canonical Vancouver Index (1..N)` no topo de fichas_consolidadas.md.

    Para no primeiro separador `---` para não carregar o corpo das fichas em memória.
    """
    if not consolidado_path.exists():
        return []
    linhas_idx: list[dict] = []
    with consolidado_path.open("r", encoding="utf-8") as fh:
        for linha in fh:
            if linha.strip() == "---":
                break
            m = re.match(r"^\|\s*`?\((\d+)\)`?\s*\|\s*(.+?)\s*\|\s*`?([0-9a-f-]{8,})`?\s*\|", linha)
            if m:
                linhas_idx.append(
                    {
                        "v_num": int(m.group(1)),
                        "title": m.group(2).replace("\\|", "|").strip(),
                        "uuid": m.group(3).strip(),
                    }
                )
    return linhas_idx


def extrair_secao(texto: str, num_secao: int) -> str:
    """Extrai o conteúdo entre `## <num_secao>.` e o próximo cabeçalho `## `."""
    m_ini = re.search(rf"^##\s+{num_secao}\.\s+.*$", texto, flags=re.M)
    if not m_ini:
        return ""
    resto = texto[m_ini.end():]
    m_fim = re.search(r"^##\s+\d+\.", resto, flags=re.M)
    return resto[:m_fim.start()] if m_fim else resto


def extrair_refs_secao8(texto: str) -> dict[int, str]:
    """Mapeia número Vancouver -> linha de referência na Seção 8 de um relatório."""
    sec8 = extrair_secao(texto, 8)
    refs: dict[int, str] = {}
    for linha in sec8.splitlines():
        m = re.match(r"^\s*(?:-\s*)?(?:\((\d+)\)|(\d+)\.)\s+(.+)$", linha)
        if m:
            num = int(m.group(1) or m.group(2))
            refs[num] = m.group(3).strip()
    return refs


def extrair_citacoes_corpo(texto: str) -> Counter[int]:
    """Extrai citações numéricas Vancouver nas seções 0..7 ignorando anos (1900-2030).

    Reconhece padrões como `(1)`, `(1, 2, 5)`, `(3–5)` e `(1, 3-5, 12)`.
    """
    m_sec8 = re.search(r"^##\s+8\.", texto, flags=re.M)
    corpo = texto[:m_sec8.start()] if m_sec8 else texto
    # Remove frontmatter YAML para evitar falsos positivos em datas/metadados
    corpo = re.sub(r"^---\n.*?\n---\n", "", corpo, count=1, flags=re.S)

    contagem: Counter[int] = Counter()
    padrao = re.compile(r"\((\d+(?:\s*[-–]\s*\d+)?(?:\s*,\s*\d+(?:\s*[-–]\s*\d+)?)*)\)")
    for m in padrao.finditer(corpo):
        expr = m.group(1)
        for parte in expr.split(","):
            parte = parte.strip()
            if re.search(r"[-–]", parte):
                a_s, b_s = re.split(r"\s*[-–]\s*", parte, maxsplit=1)
                a, b = int(a_s), int(b_s)
                # Ignora intervalos de anos (ex.: 2020-2025) ou faixas numéricas não-citacionais
                if 1 <= a <= b <= 150 and (b - a) <= 30:
                    for n in range(a, b + 1):
                        contagem[n] += 1
            else:
                n = int(parte)
                if 1 <= n <= 150:
                    contagem[n] += 1
    return contagem


def dividir_celulas_md(linha: str) -> list[str]:
    """Divide linha de tabela Markdown respeitando pipes escapados (`\\|`) em wikilinks."""
    return [c.strip() for c in re.split(r"(?<!\\)\|", linha.strip().strip("|"))]


def detectar_invalidas_emocao(
    slug: str,
    aprovadas: list[dict],
    refs_sec8_en: dict[int, str],
    sec9_en: str,
) -> list[dict]:
    """Detecta fontes aprovadas que na prática têm apenas resumo/landing page/paywall.

    Cruza 4 sinais independentes:
      1. `char_count` abaixo de `MIN_CHARS_FULLTEXT` no manifesto;
      2. Aviso explícito na Seção 8 do relatório EN (ex.: `landing page/abstract`);
      3. Menção explícita a índice `(N)` com restrição de acesso na Seção 9 do relatório EN;
      4. Aviso explícito dentro da ficha individual `fichas/ficha_XX_<uid8>.md` (seções 0/D/cabeçalho).
    """
    fichas_dir = EXTRACOES_DIR / slug / "fichas"
    invalidas: list[dict] = []

    for idx, fonte in enumerate(aprovadas, start=1):
        uid = fonte["id"]
        titulo = fonte.get("title") or "(sem título)"
        chars = fonte.get("char_count")
        evidencias: list[str] = []

        if isinstance(chars, int) and chars < MIN_CHARS_FULLTEXT:
            evidencias.append(f"char_count={chars} (<{MIN_CHARS_FULLTEXT})")

        linha_ref = refs_sec8_en.get(idx, "")
        for rx, desc in PADROES_ABSTRACT_ONLY:
            if rx.search(linha_ref):
                evidencias.append(f"Seção 8 EN: {desc}")
                break

        # Divide a Seção 9 em cláusulas (separadas por `;` ou quebra de linha) para evitar
        # contaminar fontes citadas em cláusulas vizinhas sobre outros problemas (ex.: falta de DOI)
        for linha_s9 in sec9_en.splitlines():
            for clausula in linha_s9.split(";"):
                if re.search(rf"\(\s*(?:[^)]*,\s*)?{idx}(?:\s*,[^)]*)?\s*\)", clausula):
                    for rx, desc in PADROES_ABSTRACT_ONLY:
                        if rx.search(clausula):
                            evidencias.append(f"Seção 9 EN: {desc}")
                            break

        ficha_md = fichas_dir / f"ficha_{idx:02d}_{uid[:8]}.md"
        if ficha_md.exists():
            conteudo_ficha = ficha_md.read_text(encoding="utf-8")
            # Inspeciona metadados iniciais e limitações (Seção D) onde o NotebookLM sinaliza ausência de full-text
            cabecalho_ficha = conteudo_ficha[:2500]
            m_sec_d = re.search(r"###\s*D\..*$", conteudo_ficha, flags=re.S)
            trecho_check = cabecalho_ficha + "\n" + (m_sec_d.group(0)[:2000] if m_sec_d else "")
            for rx, desc in PADROES_ABSTRACT_ONLY:
                if rx.search(trecho_check):
                    evidencias.append(f"Ficha {ficha_md.name}: {desc}")
                    break

        if evidencias:
            invalidas.append(
                {
                    "v_num": idx,
                    "uuid": uid,
                    "title": titulo,
                    "char_count": chars,
                    "evidencias": evidencias,
                }
            )

    return invalidas


def classificar_desenho_estudo(texto_design: str, texto_pop: str = "") -> str:
    """Classifica um estudo em exatamente uma das 7 colunas oficiais da Seção 0.

    Respeita a regra hierárquica de `00_ReferenciasCientificas.md`:
    Meta-análises > Revisões Sistemáticas > Pré-clínicos/Animal (quando estudo primário animal)
    > Ensaios/Lab/fMRI > Coortes Longitudinais > Transversais > Revisões Narrativas/Conceituais.
    """
    d = texto_design.lower()
    p = texto_pop.lower()

    # 1. Meta-análises / Mega-análises (maior nível hierárquico)
    if re.search(r"\b(meta[- ]analys|mega[- ]analys|ipd\s+fmri|umbrella\s+review)", d):
        return "Meta-análises"

    # 2. Revisões Sistemáticas / Estruturadas / PRISMA (excluindo scoping/narrative pura)
    if re.search(r"\b(systematic\s+review|structured\s+literature\s+review|prisma)\b", d):
        return "Revisões Sistemáticas"

    # 3. Revisões Narrativas / Conceituais / Editoriais / Perspectivas / Integrativas
    # Avaliado antes de animal/lab porque revisões narrativas frequentemente mencionam "humans & animal models"
    if re.search(
        r"\b(narrative\s+review|conceptual|theoretical|perspective|editorial|integrative\s+review|"
        r"scoping\s*/\s*narrative|critical\s+review|translational\s+review|literature\s+review|"
        r"review\s+article|scoping\s+review|mini[- ]review|state[- ]of[- ]the[- ]art|commentary)\b",
        d,
    ) and not re.search(r"\b(randomized|rct|cohort|cross[- ]sectional|experiment|empirical)\b", d):
        return "Revisões Narrativas / Conceituais"

    # 4. Pré-clínicos / Modelos Animais (somente estudos empíricos em animais, não revisões)
    if re.search(r"\b(preclinical|animal\s+(model|experiment|study)|rodent|murine|sprague[- ]dawley|wistar|c57bl)\b", d) or (
        re.search(r"\b(rats?|mice|mouse|rodents?|primates?)\b", p)
        and not re.search(r"\b(humans?|adults?|patients?|participants?|students?|workers?|nurses?|physicians?)\b", p)
    ):
        return "Pré-clínicos / Animal"

    # 5. Ensaios Clínicos / Experimentos de Laboratório / Neuroimagem (fMRI/EEG/iEEG)
    if re.search(
        r"\b(rct|randomized|randomised|trial|experiment|lab\s+paradigm|within[- ]subject|"
        r"fmri|eeg|ieeg|neurofeedback|cyberball|tsst|intervention\s+study|quasi[- ]experimental|case[- ]control\s+task)\b",
        d,
    ):
        return "Ensaios / Lab / fMRI"

    # 6. Coortes Longitudinais / Prospectivas / Follow-up / Estudo de diário longitudinal
    if re.search(
        r"\b(longitudinal|prospective|cohort|follow[- ]up|panel\s+study|cross[- ]lagged|multi[- ]wave|birth\s+cohort|ema\b|ecological\s+momentary)\b",
        d,
    ):
        return "Coortes Longitudinais"

    # 7. Transversais / Surveys / Caso-controle observacional / Qualitativos empíricos / MR
    if re.search(
        r"\b(cross[- ]sectional|survey|observational|case[- ]control|correlational|"
        r"mendelian\s+randomization|qualitative|mixed[- ]methods|questionnaire|psychometric|validation\s+study)\b",
        d,
    ):
        return "Transversais"

    # Fallback para revisões genéricas
    if "review" in d:
        return "Revisões Narrativas / Conceituais"

    return "Transversais"


def recalcular_contagem_estudos(slug: str, aprovadas: list[dict], refs_sec8_en: dict[int, str]) -> Counter[str]:
    """Recalcula as 7 colunas de desenho de estudo a partir das fichas ativas (fallback: Seção 8)."""
    fichas_dir = EXTRACOES_DIR / slug / "fichas"
    contagem: Counter[str] = Counter()

    for idx, fonte in enumerate(aprovadas, start=1):
        uid = fonte["id"]
        ficha_md = fichas_dir / f"ficha_{idx:02d}_{uid[:8]}.md"
        design_str = ""
        pop_str = ""

        # Prioriza o rótulo curado entre parênteses da Seção 8 quando disponível,
        # pois já passou pela síntese final, e usa a ficha individual como apoio/fallback.
        linha_ref = refs_sec8_en.get(idx, "")
        m_par = re.search(r"\*\(([^|)]+)(?:\|([^|)]+))?", linha_ref)
        if m_par:
            design_str = m_par.group(1).strip()
            pop_str = (m_par.group(2) or "").strip()

        if not design_str and ficha_md.exists():
            txt = ficha_md.read_text(encoding="utf-8")[:2500]
            m_d = re.search(r"\*\*Study Design:\*\*\s*(.+)", txt)
            m_p = re.search(r"\*\*Population\s*/\s*Sample:\*\*\s*(.+)", txt)
            if m_d:
                design_str = m_d.group(1).strip()
            if m_p:
                pop_str = m_p.group(1).strip()

        cat = classificar_desenho_estudo(design_str, pop_str)
        contagem[cat] += 1

    return contagem


def auditar_tabela_catalogo(catalogo_path: Path, pastas: list[dict], contagens_reais: dict[str, dict]) -> list[dict]:
    """Audita a tabela `## 0.` de um arquivo de catálogo (`00_ReferenciasCientificas.md` ou `99.4.00`)."""
    if not catalogo_path.exists():
        return [{"erro": f"Catálogo ausente: {catalogo_path}"}]

    texto = catalogo_path.read_text(encoding="utf-8")
    sec0 = extrair_secao(texto, 0)
    achados: list[dict] = []

    for linha in sec0.splitlines():
        if not linha.startswith("|") or ":---" in linha or "Meta-análises" in linha:
            continue
        celulas = dividir_celulas_md(linha)
        if len(celulas) < 10:
            continue

        link_col = celulas[1]
        # Identifica o slug pelo nome do arquivo no wikilink (ex.: [[03.2.03.02.04_Injustica|Injustiça]])
        m_slug = re.search(r"_([A-Za-z]+)(?:\\?\||\]\])", link_col)
        if not m_slug:
            continue
        slug_raw = m_slug.group(1)
        pasta = next((p for p in pastas if p["slug"].lower() == slug_raw.lower()), None)
        if not pasta:
            continue
        slug = pasta["slug"]

        total_str = celulas[2]
        cols_str = celulas[3:10]
        problemas: list[str] = []

        if not total_str.isdigit():
            problemas.append(f"Total não numérico: '{total_str}'")
            total_tabela = None
        else:
            total_tabela = int(total_str)

        valores_cols: list[int] = []
        for nome_col, val_s in zip(COLUNAS_ESTUDO, cols_str):
            if not val_s.isdigit():
                problemas.append(f"Valor não numérico em '{nome_col}': '{val_s}'")
            else:
                valores_cols.append(int(val_s))

        if len(valores_cols) == 7 and total_tabela is not None and sum(valores_cols) != total_tabela:
            problemas.append(f"Soma das 7 colunas ({sum(valores_cols)}) != Total ({total_tabela})")

        esperado = contagens_reais.get(slug)
        if not esperado:
            continue
        total_manifesto = esperado.get("total")
        if total_tabela is not None and total_manifesto is not None and total_tabela != total_manifesto:
            problemas.append(f"Total na tabela ({total_tabela}) != manifesto ({total_manifesto})")

        if problemas:
            achados.append(
                {
                    "slug": slug,
                    "linha_atual": celulas[2:10],
                    "recalculado": [total_manifesto] + [esperado["estudos"].get(c, 0) for c in COLUNAS_ESTUDO],
                    "problemas": problemas,
                }
            )

    return achados


def aplicar_correcao_tabela(catalogo_path: Path, pastas: list[dict], contagens_reais: dict[str, dict]) -> int:
    """Reescreve apenas as linhas inconsistentes da tabela `## 0.` com os números recalculados."""
    linhas = catalogo_path.read_text(encoding="utf-8").splitlines()
    alteradas = 0
    dentro_sec0 = False

    for i, linha in enumerate(linhas):
        if linha.startswith("## 0."):
            dentro_sec0 = True
            continue
        if dentro_sec0 and linha.startswith("## "):
            break
        if not dentro_sec0 or not linha.startswith("|") or ":---" in linha or "Meta-análises" in linha:
            continue

        celulas = dividir_celulas_md(linha)
        if len(celulas) < 10:
            continue
        m_slug = re.search(r"_([A-Za-z]+)(?:\\?\||\]\])", celulas[1])
        if not m_slug:
            continue
        pasta = next((p for p in pastas if p["slug"].lower() == m_slug.group(1).lower()), None)
        if not pasta:
            continue
        slug = pasta["slug"]
        esperado = contagens_reais.get(slug)
        if not esperado:
            continue

        # Só reescreve a linha se houver erro estrutural/soma/não-numérico ou divergência no total
        cols_atuais = celulas[2:10]
        invalida = (
            not all(c.isdigit() for c in cols_atuais)
            or int(cols_atuais[0]) != esperado["total"]
            or sum(int(c) for c in cols_atuais[1:]) != int(cols_atuais[0])
        )
        if invalida:
            novos_nums = [str(esperado["total"])] + [str(esperado["estudos"].get(c, 0)) for c in COLUNAS_ESTUDO]
            linhas[i] = "| " + " | ".join([celulas[0], celulas[1], *novos_nums]) + " |"
            alteradas += 1

    if alteradas:
        catalogo_path.write_text("\n".join(linhas) + "\n", encoding="utf-8")
    return alteradas


def excluir_e_renumerar_invalidas(slug: str, emocao: str, invalidas: list[dict], executar: bool) -> dict:
    """Exclui fontes inválidas no manifesto e renumera fichas + fichas_consolidadas.md (0 cota NLM).

    Em dry-run (executar=False), apenas retorna o plano exato de mapeamento `old_num -> new_num`.
    """
    pasta_dir = EXTRACOES_DIR / slug
    manifesto_path = pasta_dir / "fontes_manifesto.json"
    fichas_dir = pasta_dir / "fichas"
    consolidado_path = pasta_dir / "fichas_consolidadas.md"

    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    aprovadas_antes = sorted(
        [f for f in manifesto.get("fontes", []) if f.get("include") is True and f.get("id")],
        key=lambda f: (f.get("title") or "").lower(),
    )
    uuids_excluir = {item["uuid"]: "; ".join(item["evidencias"]) for item in invalidas}

    # Monta mapa de renumeração canônica (old_v_num -> new_v_num ou None se excluída)
    mapa: dict[int, int | None] = {}
    aprovadas_depois: list[dict] = []
    novo_idx = 0
    for old_idx, fonte in enumerate(aprovadas_antes, start=1):
        uid = fonte["id"]
        if uid in uuids_excluir:
            mapa[old_idx] = None
        else:
            novo_idx += 1
            mapa[old_idx] = novo_idx
            aprovadas_depois.append(fonte)

    plano = {
        "slug": slug,
        "total_antes": len(aprovadas_antes),
        "total_depois": len(aprovadas_depois),
        "excluidas": invalidas,
        "mapa_renumeracao": mapa,
    }

    if not executar:
        return plano

    # 1. Atualiza fontes_manifesto.json (include=false + motivo)
    for f in manifesto.get("fontes", []):
        if f.get("id") in uuids_excluir:
            f["include"] = False
            f["motivo"] = f"Excluída na Fase 0 (integridade full-text): {uuids_excluir[f['id']]}"
    manifesto_path.write_text(json.dumps(manifesto, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # 2. Remove fichas das fontes excluídas
    for uid in uuids_excluir:
        for arq in fichas_dir.glob(f"ficha_*_{uid[:8]}.*"):
            arq.unlink()

    # 3. Renomeia e atualiza cabeçalho das fichas remanescentes + regenera fichas_consolidadas.md
    # Passa primeiro por nomes temporários para evitar colisão durante o shift de índices
    temp_pairs: list[tuple[int, dict, Path, Path | None]] = []
    for new_v, fonte in enumerate(aprovadas_depois, start=1):
        uid = fonte["id"]
        mds = sorted(fichas_dir.glob(f"ficha_*_{uid[:8]}.md"))
        if not mds:
            raise FileNotFoundError(f"Ficha ausente para UUID ativo {uid} em {fichas_dir}")
        old_md = mds[0]
        old_json = old_md.with_suffix(".json")
        tmp_md = fichas_dir / f".tmp_{new_v:02d}_{uid[:8]}.md"
        tmp_json = fichas_dir / f".tmp_{new_v:02d}_{uid[:8]}.json"

        conteudo = old_md.read_text(encoding="utf-8")
        conteudo_novo = re.sub(r"^## Source \(\d+\) — ", f"## Source ({new_v}) — ", conteudo, count=1)
        tmp_md.write_text(conteudo_novo, encoding="utf-8")
        old_md.unlink()

        if old_json.exists():
            old_json.replace(tmp_json)
            temp_pairs.append((new_v, fonte, tmp_md, tmp_json))
        else:
            temp_pairs.append((new_v, fonte, tmp_md, None))

    tabela_vancouver: list[str] = []
    fichas_md_list: list[str] = []
    for new_v, fonte, tmp_md, tmp_json in temp_pairs:
        uid = fonte["id"]
        final_md = fichas_dir / f"ficha_{new_v:02d}_{uid[:8]}.md"
        final_json = fichas_dir / f"ficha_{new_v:02d}_{uid[:8]}.json"
        tmp_md.replace(final_md)
        if tmp_json is not None:
            tmp_json.replace(final_json)

        titulo = (fonte.get("title") or "(untitled)").replace("|", "\\|")
        chars = fonte.get("char_count", "?")
        url = fonte.get("url") or "-"
        tabela_vancouver.append(f"| `({new_v})` | {titulo} | `{uid}` | {chars} | {url} |")
        fichas_md_list.append(final_md.read_text(encoding="utf-8"))

    cabecalho = [
        f"# {emocao} ({slug}) — Consolidated Single-Source Fact Sheets (V2)",
        "",
        f"- **Approved full-text sources:** {len(aprovadas_depois)}",
        f"- **Generated at:** {datetime.now().strftime('%d/%m/%Y %H:%M')} (renumerado via auditar_integridade_v2.py)",
        "",
        "## Canonical Vancouver Index (1..N)",
        "",
        "| Vancouver | Source Title | UUID | Chars | URL |",
        "| :---: | :--- | :--- | --: | :--- |",
        *tabela_vancouver,
        "",
        "---",
        "",
    ]
    consolidado_path.write_text("\n".join(cabecalho) + "\n---\n\n".join(fichas_md_list), encoding="utf-8")

    # Salva o mapa de renumeração para uso na fase posterior de propagação para relatórios/roteiros
    mapa_path = pasta_dir / "mapa_renumeracao_v2.json"
    mapa_path.write_text(json.dumps(plano, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return plano


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Auditoria determinística de integridade V2 das 15 emoções (Fase 0, custo zero de tokens)."
    )
    parser.add_argument("--slug", default=None, help="Audita apenas uma emoção específica (ex.: Medo)")
    parser.add_argument(
        "--excluir-invalidas",
        action="store_true",
        help="Simula (ou aplica com --executar) a exclusão e renumeração de fontes só-resumo/paywall.",
    )
    parser.add_argument(
        "--corrigir-tabela",
        action="store_true",
        help="Simula (ou aplica com --executar) a correção da tabela Seção 0 em 00_ReferenciasCientificas.md e 99.4.00.",
    )
    parser.add_argument(
        "--executar",
        action="store_true",
        help="Aplica de fato as alterações solicitadas (--excluir-invalidas / --corrigir-tabela). Sem esta flag roda em dry-run.",
    )
    parser.add_argument(
        "--salvar-relatorio",
        action="store_true",
        help=f"Grava o relatório consolidado em {DIAGNOSTICO_OUT.name}.",
    )
    args = parser.parse_args()

    pastas_todas = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    if args.slug:
        pastas = [p for p in pastas_todas if p["slug"].lower() == args.slug.lower()]
        if not pastas:
            print(f"Erro: slug '{args.slug}' inválido.", file=sys.stderr)
            return 1
    else:
        pastas = pastas_todas

    linhas_md = [
        "---",
        "tipo: diagnostico",
        "bloco: Arquivo",
        f"revisado: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
        "tags: [arquivo, auditoria, integridade, v2, fase-0]",
        "---",
        "",
        "# Diagnóstico de Integridade V2 — Fase 0 (15 Emoções)",
        "",
        f"Gerado deterministicamente em `{datetime.now().strftime('%d/%m/%Y %H:%M')}` usando `fontes_manifesto.json` (`include: true`) como fonte oficial da verdade.",
        "",
        "## 1. Resumo por Emoção",
        "",
        "| Emoção | Manifesto | Índice | Sec.8 EN | Sec.8 PT | Órfãs EN/PT | Não citadas EN/PT | Inválidas (abstract) | Paridade Citações EN=PT |",
        "| :--- | :-: | :-: | :-: | :-: | :-: | :-: | :-: | :-: |",
    ]

    contagens_reais: dict[str, dict] = {}
    todas_invalidas: dict[str, list[dict]] = {}
    detalhes_problemas: list[str] = []

    print(
        f"{'Emoção':<16} {'Manif':>5} {'Idx':>4} {'S8_EN':>5} {'S8_PT':>5} "
        f"{'Orf_E/P':>8} {'NCit_E/P':>9} {'Inval':>5} {'EN=PT':>6}"
    )
    print("-" * 76)

    for p in pastas:
        slug = p["slug"]
        pasta_dir = EXTRACOES_DIR / slug
        aprovadas = carregar_aprovadas(pasta_dir / "fontes_manifesto.json")
        n_manif = len(aprovadas)

        indice = ler_indice_consolidado(pasta_dir / "fichas_consolidadas.md")
        n_idx = len(indice)

        en_path = VAULT_ROOT / p["destino_en"]
        pt_path = VAULT_ROOT / p["destino_pt"]
        en_txt = en_path.read_text(encoding="utf-8") if en_path.exists() else ""
        pt_txt = pt_path.read_text(encoding="utf-8") if pt_path.exists() else ""

        refs_en = extrair_refs_secao8(en_txt)
        refs_pt = extrair_refs_secao8(pt_txt)
        cit_en = extrair_citacoes_corpo(en_txt)
        cit_pt = extrair_citacoes_corpo(pt_txt)

        valid_range = set(range(1, n_manif + 1))
        orfas_en = sorted(n for n in cit_en if n not in valid_range)
        orfas_pt = sorted(n for n in cit_pt if n not in valid_range)
        ncit_en = sorted(n for n in valid_range if n not in cit_en)
        ncit_pt = sorted(n for n in valid_range if n not in cit_pt)
        paridade = (set(cit_en.keys()) == set(cit_pt.keys())) and (sum(cit_en.values()) == sum(cit_pt.values()))

        sec9_en = extrair_secao(en_txt, 9)
        invalidas = detectar_invalidas_emocao(slug, aprovadas, refs_en, sec9_en)
        if invalidas:
            todas_invalidas[slug] = invalidas

        estudos = recalcular_contagem_estudos(slug, aprovadas, refs_en)
        contagens_reais[slug] = {"total": n_manif, "estudos": estudos}

        # Verifica alinhamento UUID entre manifesto e índice consolidado
        uuids_manif = [f["id"] for f in aprovadas]
        uuids_idx = [r["uuid"] for r in indice]
        idx_match = (uuids_manif == uuids_idx)

        print(
            f"{slug:<16} {n_manif:>5} {n_idx:>4} {len(refs_en):>5} {len(refs_pt):>5} "
            f"{len(orfas_en):>3}/{len(orfas_pt):<4} {len(ncit_en):>4}/{len(ncit_pt):<4} "
            f"{len(invalidas):>5} {'OK' if paridade else 'DIFF':>6}"
        )

        linhas_md.append(
            f"| {p['emocao']} (`{slug}`) | {n_manif} | {n_idx}{'' if idx_match else ' ⚠️'} | "
            f"{len(refs_en)} | {len(refs_pt)} | {len(orfas_en)}/{len(orfas_pt)} | "
            f"{len(ncit_en)}/{len(ncit_pt)} | {len(invalidas)} | {'OK' if paridade else 'DIFF'} |"
        )

        # Registra detalhes apenas quando há algum desvio real
        notas_emocao: list[str] = []
        if not idx_match:
            notas_emocao.append(f"Índice de `fichas_consolidadas.md` diverge da ordem/UUIDs do manifesto.")
        if len(refs_en) != n_manif or len(refs_pt) != n_manif:
            notas_emocao.append(f"Contagem Seção 8 (EN={len(refs_en)}, PT={len(refs_pt)}) diverge do manifesto ({n_manif}).")
        if orfas_en or orfas_pt:
            notas_emocao.append(f"Citações órfãs: EN={orfas_en}, PT={orfas_pt}.")
        if ncit_en or ncit_pt:
            notas_emocao.append(f"Referências não citadas no corpo: EN={ncit_en}, PT={ncit_pt}.")
        if not paridade:
            diff_total = sum(cit_pt.values()) - sum(cit_en.values())
            notas_emocao.append(
                f"Paridade de citações EN ({sum(cit_en.values())}) vs PT ({sum(cit_pt.values())}), delta={diff_total:+d}; "
                f"só EN={sorted(set(cit_en) - set(cit_pt))}, só PT={sorted(set(cit_pt) - set(cit_en))}."
            )
        if notas_emocao:
            detalhes_problemas.append(f"### {p['emocao']} (`{slug}`)\n" + "\n".join(f"- {n}" for n in notas_emocao))

    print("\n=== 2. Fontes Inválidas Detectadas (Abstract-only / Paywall / Landing Page) ===")
    linhas_md.extend(["", "## 2. Fontes Inválidas Detectadas (Apenas Abstract / Paywall)", ""])
    if not todas_invalidas:
        print("  Nenhuma fonte inválida detectada.")
        linhas_md.append("Nenhuma fonte inválida detectada.")
    else:
        for slug, itens in todas_invalidas.items():
            print(f"  [{slug}] {len(itens)} fonte(s) sinalizada(s):")
            linhas_md.append(f"### {slug}")
            for it in itens:
                ev = "; ".join(it["evidencias"])
                print(f"    - Ref ({it['v_num']}) [{it['uuid'][:8]}] {it['title'][:65]} | chars={it['char_count']} | {ev}")
                linhas_md.append(
                    f"- **Ref ({it['v_num']})** `{it['uuid']}` — {it['title']} (`chars={it['char_count']}`) — {ev}"
                )

    print("\n=== 3. Auditoria da Tabela Seção 0 (Catálogos de Referências) ===")
    linhas_md.extend(["", "## 3. Auditoria da Tabela Seção 0 (`00_ReferenciasCientificas.md` e `99.4.00`)", ""])
    for rotulo, cat_path in [("PT (00_ReferenciasCientificas.md)", CATALOGO_PT), ("EN (99.4.00_ReferenciasCientificas.md)", CATALOGO_EN)]:
        achados_tab = auditar_tabela_catalogo(cat_path, pastas_todas, contagens_reais)
        print(f"  {rotulo}: {len(achados_tab)} inconsistência(s)")
        linhas_md.append(f"### {rotulo}")
        if not achados_tab:
            linhas_md.append("- Nenhuma inconsistência estrutural encontrada.")
        for a in achados_tab:
            if "erro" in a:
                print(f"    ! {a['erro']}")
                linhas_md.append(f"- {a['erro']}")
                continue
            probs = "; ".join(a["problemas"])
            print(f"    - {a['slug']}: {probs}")
            print(f"      Atual:       {a['linha_atual']}")
            print(f"      Recalculado: {a['recalculado']}")
            linhas_md.append(f"- **{a['slug']}**: {probs}")
            linhas_md.append(f"  - Atual: `{a['linha_atual']}`")
            linhas_md.append(f"  - Recalculado: `{a['recalculado']}`")

    if detalhes_problemas:
        linhas_md.extend(["", "## 4. Detalhes de Desvios Estruturais / Citações", "", *detalhes_problemas])

    # Rotina opcional de exclusão e renumeração de fontes inválidas
    if args.excluir_invalidas:
        modo = "EXECUÇÃO REAL" if args.executar else "DRY-RUN"
        print(f"\n=== Ação: Exclusão e Renumeração de Fontes Inválidas ({modo}) ===")
        if not todas_invalidas:
            print("  Nenhuma fonte inválida para excluir no escopo selecionado.")
        for p in pastas:
            slug = p["slug"]
            if slug not in todas_invalidas:
                continue
            plano = excluir_e_renumerar_invalidas(slug, p["emocao"], todas_invalidas[slug], args.executar)
            print(f"  [{slug}] {plano['total_antes']} -> {plano['total_depois']} fontes:")
            for old_n, new_n in plano["mapa_renumeracao"].items():
                if new_n is None:
                    print(f"    - ({old_n}) -> EXCLUÍDA")
                elif old_n != new_n:
                    print(f"    - ({old_n}) -> ({new_n})")
            if args.executar:
                print(f"    -> Manifesto, fichas/ e fichas_consolidadas.md atualizados (mapa salvo em mapa_renumeracao_v2.json).")
                print(f"    -> Próximo comando (NotebookLM): python3 \"99_Arquivo/99.2_PesquisasDeConteudo/scripts/sincronizar_notebook_v2.py\" {slug} --limpar-excluidas --executar")

    # Rotina opcional de correção da tabela Seção 0
    if args.corrigir_tabela:
        modo = "EXECUÇÃO REAL" if args.executar else "DRY-RUN"
        print(f"\n=== Ação: Correção da Tabela Seção 0 ({modo}) ===")
        if args.executar:
            n_pt = aplicar_correcao_tabela(CATALOGO_PT, pastas_todas, contagens_reais)
            n_en = aplicar_correcao_tabela(CATALOGO_EN, pastas_todas, contagens_reais)
            print(f"  Linhas corrigidas: PT={n_pt}, EN={n_en}.")
        else:
            print("  [DRY-RUN] Use `--corrigir-tabela --executar` para gravar as contagens recalculadas nos 2 catálogos.")

    if args.salvar_relatorio:
        DIAGNOSTICO_OUT.write_text("\n".join(linhas_md) + "\n", encoding="utf-8")
        print(f"\nRelatório salvo em: {DIAGNOSTICO_OUT}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
