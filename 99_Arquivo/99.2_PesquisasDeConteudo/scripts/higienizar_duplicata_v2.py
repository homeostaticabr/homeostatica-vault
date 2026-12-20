#!/usr/bin/env python3
"""Higieniza e renumera fontes duplicadas ou fora de escopo no pipeline V2.

Por que existe: garante que a remoção de fontes duplicadas/não utilizadas
(neste caso, Ref 16 duplicata de 7 e Ref 9 não citada em Traição) ocorra de
forma 100% determinística (0 tokens de IA), aplicando exatamente o mesmo
mapeamento numérico no manifesto, nas fichas, nos relatórios EN e PT-BR e nos
catálogos centralizados, e gerando um relatório linha-a-linha auditável.
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from datetime import datetime
from pathlib import Path

BASE = Path("/Users/brunoblanco/Obsidian Vault/Grupo Marab/02_Homeostatica")
PESQ_DIR = BASE / "99_Arquivo" / "99.2_PesquisasDeConteudo"
EXT_DIR = PESQ_DIR / "extracoes" / "Traicao"

EN_PATH = BASE / "99_Arquivo" / "99.4_TextosEmocoesIngles" / "99.4.04_Conflito" / "99.4.04.02_Traicao.md"
PT_PATH = BASE / "03_Operacional" / "03.2_ProdutoConteudo" / "03.2.03_TextosDasEmocoes" / "03.2.03.04_Conflito" / "03.2.03.04.02_Traicao.md"
CAT_EN_PATH = BASE / "99_Arquivo" / "99.4_TextosEmocoesIngles" / "99.4.00_ReferenciasCientificas.md"
CAT_PT_PATH = BASE / "03_Operacional" / "03.2_ProdutoConteudo" / "03.2.03_TextosDasEmocoes" / "00_ReferenciasCientificas.md"

# Fontes removidas em Traição:
# - (9) SciELO Mexico (0 citações no corpo; escopo tangencial)
# - (16) Brooks et al. 2014 PMC4104264 (duplicata exata de (7))
REMOVE_UUIDS = {
    "801e761f-0940-432c-b16f-be0d1b40b850": "Removida na higienização V2: 0 citações no texto e escopo tangencial (SciELO Mexico 2022)",
    "345b7eb5-95de-4b02-8e7a-a641455ea4f7": "Duplicata exata da fonte (7) (Brooks et al., 2014 — MIDUS)",
}

# Mapeamento explícito 1..20 -> 1..18 (9 removida, 16 mesclada em 7)
REMAP: dict[int, int] = {
    1: 1,
    2: 2,
    3: 3,
    4: 4,
    5: 5,
    6: 6,
    7: 7,
    8: 8,
    # 9 removida (0 citações)
    10: 9,
    11: 10,
    12: 11,
    13: 12,
    14: 13,
    15: 14,
    16: 7,   # mesclada na fonte (7)
    17: 15,
    18: 16,
    19: 17,
    20: 18,
}

CIT_PATTERN = re.compile(r"\((\d+(?:\s*,\s*\d+)*)\)")


def remapear_grupo_vancouver(match: re.Match[str], contagem_antes: Counter[int], contagem_depois: Counter[int]) -> str:
    """Remapeia números dentro de `(a, b, c)` preservando ordenação e unicidade."""
    partes = [p.strip() for p in match.group(1).split(",")]
    nums = [int(p) for p in partes]
    # Ignora parênteses que não sejam citações (ex.: valores > 20 ou 0)
    if any(n < 1 or n > 20 for n in nums):
        return match.group(0)

    novos: list[int] = []
    for n in nums:
        contagem_antes[n] += 1
        if n not in REMAP:
            raise ValueError(f"Referência removida ({n}) ainda aparece citada no texto: {match.group(0)}")
        novo_n = REMAP[n]
        if novo_n not in novos:
            novos.append(novo_n)

    novos.sort()
    for novo_n in novos:
        contagem_depois[novo_n] += 1
    return "(" + ", ".join(str(x) for x in novos) + ")"


def transformar_relatorio(texto: str, is_en: bool, agora: str) -> tuple[str, Counter[int], Counter[int], list[tuple[int, str, str]]]:
    """Aplica remapeamento idêntico em frontmatter, corpo, Seção 8, Seção 9 e Seção 10."""
    linhas_orig = texto.splitlines()
    linhas_novas: list[str] = []
    contagem_antes: Counter[int] = Counter()
    contagem_depois: Counter[int] = Counter()

    secao_atual = "frontmatter"
    em_yaml = False
    yaml_fechou = False

    for idx, linha in enumerate(linhas_orig):
        nova = linha

        if idx == 0 and linha.strip() == "---":
            em_yaml = True
            linhas_novas.append(nova)
            continue
        if em_yaml and not yaml_fechou:
            if linha.strip() == "---":
                yaml_fechou = True
                em_yaml = False
                secao_atual = "header"
            elif linha.startswith("fontes_cientificas:"):
                nova = "fontes_cientificas: 18"
            elif linha.startswith("revisado:"):
                nova = f"revisado: {agora}"
            linhas_novas.append(nova)
            continue

        if re.match(r"^##\s+8\.", linha):
            secao_atual = "sec8"
        elif re.match(r"^##\s+9\.", linha):
            secao_atual = "sec9"
        elif re.match(r"^##\s+10\.", linha):
            secao_atual = "sec10"
        elif re.match(r"^##\s+0\.", linha):
            secao_atual = "body"

        if secao_atual == "header":
            nova = nova.replace("**20 approved full-text scientific sources**", "**18 approved full-text scientific sources**")
            nova = nova.replace("**20 fontes científicas de texto integral aprovadas**", "**18 fontes científicas de texto integral aprovadas**")
        elif secao_atual in ("body", "sec9"):
            # Protege coordenadas fMRI tipo [40/22/3] (não têm parênteses, mas garante segurança)
            nova = CIT_PATTERN.sub(lambda m: remapear_grupo_vancouver(m, contagem_antes, contagem_depois), nova)
        elif secao_atual == "sec8":
            nova = nova.replace("`(1)` to `(20)`", "`(1)` to `(18)`").replace("`(1)` a `(20)`", "`(1)` a `(18)`")
            m_ref = re.match(r"^(\d+)\.\s+(.*)$", nova)
            if m_ref:
                old_n = int(m_ref.group(1))
                if old_n not in REMAP or old_n == 16:
                    # Remove entradas 9 e 16 da lista numerada
                    continue
                new_n = REMAP[old_n]
                nova = f"{new_n}. {m_ref.group(2)}"
        elif secao_atual == "sec10":
            linhas_novas.append(nova)
            if re.match(r"^##\s+10\.", linha):
                linhas_novas.append("")
                if is_en:
                    linhas_novas.append(f"- **Date:** {agora}")
                    linhas_novas.append("- **Change:** Deterministic V2 deduplication & renumbering (`20 → 18` sources): removed duplicate Ref `(16)` (merged into `(7)`) and uncited Ref `(9)`, renumbering `10..15 → 9..14` and `17..20 → 15..18`.")
                else:
                    linhas_novas.append(f"- **Data:** {agora}")
                    linhas_novas.append("- **Alteração realizada:** Higienização e renumeração determinística V2 (`20 → 18` fontes): remoção da duplicata `(16)` (mesclada em `(7)`) e da fonte não citada `(9)`, com renumeração `10..15 → 9..14` e `17..20 → 15..18` idêntica ao relatório EN.")
            continue

        linhas_novas.append(nova)

    diffs: list[tuple[int, str, str]] = []
    # Calcula diff comparando linhas originais vs. linhas novas apenas para linhas modificadas no corpo/sec8/sec9
    texto_novo = "\n".join(linhas_novas) + "\n"
    for i, l_old in enumerate(linhas_orig, start=1):
        # Para relatório de auditoria legível, registra alterações nas seções principais
        if l_old not in linhas_novas:
            # Tenta achar correspondente aproximada
            diffs.append((i, l_old, ""))
    return texto_novo, contagem_antes, contagem_depois, diffs


def atualizar_catalogo_sec13(texto: str) -> str:
    """Atualiza a subseção `## 13. Traição` nos catálogos centralizados."""
    linhas = texto.splitlines()
    out: list[str] = []
    em_traicao = False
    for linha in linhas:
        if linha.strip() == "## 13. Traição":
            em_traicao = True
            out.append(linha)
            continue
        if em_traicao and linha.startswith("## "):
            em_traicao = False
        if em_traicao:
            m_ref = re.match(r"^(\d+)\.\s+(.*)$", linha)
            if m_ref:
                old_n = int(m_ref.group(1))
                if old_n not in REMAP or old_n == 16:
                    continue
                out.append(f"{REMAP[old_n]}. {m_ref.group(2)}")
                continue
        out.append(linha)
    return "\n".join(out) + "\n"


def gerar_diff_linhas(orig: str, novo: str) -> list[tuple[int, str, str]]:
    """Lista alterações linha a linha usando difflib para auditoria humana."""
    import difflib
    a = orig.splitlines()
    b = novo.splitlines()
    sm = difflib.SequenceMatcher(None, a, b)
    mudancas: list[tuple[int, str, str]] = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == "equal":
            continue
        max_len = max(i2 - i1, j2 - j1)
        for k in range(max_len):
            old_l = a[i1 + k] if (i1 + k) < i2 else "(adicionada)"
            new_l = b[j1 + k] if (j1 + k) < j2 else "(removida)"
            mudancas.append((i1 + k + 1, old_l, new_l))
    return mudancas


def main() -> int:
    parser = argparse.ArgumentParser(description="Higieniza e renumera Traição (20 -> 18) em 0 tokens.")
    parser.add_argument("--executar", action="store_true", help="Aplica as alterações nos arquivos (padrão: dry-run).")
    args = parser.parse_args()

    agora = datetime.now().strftime("%d/%m/%Y %H:%M")
    en_orig = EN_PATH.read_text(encoding="utf-8")
    pt_orig = PT_PATH.read_text(encoding="utf-8")

    en_novo, c_en_antes, c_en_dep, _ = transformar_relatorio(en_orig, is_en=True, agora=agora)
    pt_novo, c_pt_antes, c_pt_dep, _ = transformar_relatorio(pt_orig, is_en=False, agora=agora)

    # Gate de paridade estrita entre EN e PT-BR
    divergencias_paridade: list[str] = []
    for n in range(1, 21):
        if c_en_antes[n] != c_pt_antes[n]:
            divergencias_paridade.append(f"Antes ({n}): EN={c_en_antes[n]} vs PT={c_pt_antes[n]}")
    for n in range(1, 19):
        if c_en_dep[n] != c_pt_dep[n]:
            divergencias_paridade.append(f"Depois ({n}): EN={c_en_dep[n]} vs PT={c_pt_dep[n]}")

    en_diffs = gerar_diff_linhas(en_orig, en_novo)
    pt_diffs = gerar_diff_linhas(pt_orig, pt_novo)

    # Monta relatório de auditoria linha a linha
    rel_linhas = [
        "---",
        "tipo: auditoria_higienizacao",
        "emocao: Traição",
        "slug: Traicao",
        f"executado: {args.executar}",
        f"gerado_em: {agora}",
        "---",
        "",
        "# Auditoria de Higienização e Renumeração — Traição (`20 → 18`)",
        "",
        "## 1. Paridade Numérica EN vs. PT-BR",
        "",
        f"- **Divergências de contagem:** `{len(divergencias_paridade)}`",
    ]
    if divergencias_paridade:
        for d in divergencias_paridade:
            rel_linhas.append(f"  - ⚠️ {d}")
    rel_linhas.extend([
        "",
        "| Ref Antiga | Ref Nova | Ocorrências EN (Antes) | Ocorrências PT (Antes) | Status |",
        "| :---: | :---: | --: | --: | :--- |",
    ])
    for old_n in range(1, 21):
        new_s = str(REMAP[old_n]) if old_n in REMAP else "REMOVIDA"
        st = "OK" if c_en_antes[old_n] == c_pt_antes[old_n] else "DIVERGENTE"
        rel_linhas.append(f"| `({old_n})` | `{new_s}` | {c_en_antes[old_n]} | {c_pt_antes[old_n]} | {st} |")

    rel_linhas.extend(["", "## 2. Diff Linha a Linha — Relatório EN (`99.4.04.02_Traicao.md`)", ""])
    for ln, old_l, new_l in en_diffs:
        rel_linhas.append(f"- **L{ln}**")
        rel_linhas.append(f"  - `-` {old_l}")
        rel_linhas.append(f"  - `+` {new_l}")

    rel_linhas.extend(["", "## 3. Diff Linha a Linha — Relatório PT-BR (`03.2.03.04.02_Traicao.md`)", ""])
    for ln, old_l, new_l in pt_diffs:
        rel_linhas.append(f"- **L{ln}**")
        rel_linhas.append(f"  - `-` {old_l}")
        rel_linhas.append(f"  - `+` {new_l}")

    audit_path = EXT_DIR / "auditoria_higienizacao_Traicao.md"
    audit_path.write_text("\n".join(rel_linhas) + "\n", encoding="utf-8")

    print(f"Paridade EN=PT: {'OK' if not divergencias_paridade else 'DIVERGENTE'} ({len(divergencias_paridade)} divergências)")
    print(f"Linhas alteradas: EN={len(en_diffs)} | PT={len(pt_diffs)}")
    print(f"Relatório de auditoria salvo em: {audit_path}")

    if divergencias_paridade:
        print("ABORTADO: divergência de paridade detectada entre EN e PT.")
        return 1

    if not args.executar:
        print("Modo DRY-RUN: nenhum arquivo de conteúdo/manifesto foi modificado.")
        return 0

    # Aplica alterações nos relatórios EN e PT e nos catálogos
    EN_PATH.write_text(en_novo, encoding="utf-8")
    PT_PATH.write_text(pt_novo, encoding="utf-8")
    CAT_EN_PATH.write_text(atualizar_catalogo_sec13(CAT_EN_PATH.read_text(encoding="utf-8")), encoding="utf-8")
    CAT_PT_PATH.write_text(atualizar_catalogo_sec13(CAT_PT_PATH.read_text(encoding="utf-8")), encoding="utf-8")

    # Atualiza manifesto, fichas/ e fichas_consolidadas.md
    manifesto_path = EXT_DIR / "fontes_manifesto.json"
    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    aprovadas_antes = [f for f in manifesto.get("fontes", []) if f.get("include")]
    for f in manifesto.get("fontes", []):
        if f.get("id") in REMOVE_UUIDS:
            f["include"] = False
            f["motivo"] = REMOVE_UUIDS[f["id"]]
    manifesto_path.write_text(json.dumps(manifesto, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    fichas_dir = EXT_DIR / "fichas"
    for uid in REMOVE_UUIDS:
        for arq in fichas_dir.glob(f"ficha_*_{uid[:8]}.*"):
            arq.unlink()

    aprovadas_depois = [f for f in manifesto.get("fontes", []) if f.get("include")]
    temp_pairs: list[tuple[int, dict, Path, Path | None]] = []
    for new_v, fonte in enumerate(aprovadas_depois, start=1):
        uid = fonte["id"]
        mds = sorted(fichas_dir.glob(f"ficha_*_{uid[:8]}.md"))
        if not mds:
            raise FileNotFoundError(f"Ficha ausente para UUID ativo {uid}")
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
        "# Traição (Traicao) — Consolidated Single-Source Fact Sheets (V2)",
        "",
        f"- **Approved full-text sources:** {len(aprovadas_depois)}",
        f"- **Generated at:** {agora} (higienizado via higienizar_duplicata_v2.py)",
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
    (EXT_DIR / "fichas_consolidadas.md").write_text("\n".join(cabecalho) + "\n---\n\n".join(fichas_md_list), encoding="utf-8")

    mapa_info = {
        "slug": "Traicao",
        "total_antes": len(aprovadas_antes),
        "total_depois": len(aprovadas_depois),
        "removidas": REMOVE_UUIDS,
        "mapa_renumeracao": {str(k): v for k, v in REMAP.items()},
    }
    (EXT_DIR / "mapa_renumeracao_v2.json").write_text(json.dumps(mapa_info, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print("Higienização aplicada com sucesso (EN, PT-BR, catálogos, manifesto, fichas e consolidado).")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
