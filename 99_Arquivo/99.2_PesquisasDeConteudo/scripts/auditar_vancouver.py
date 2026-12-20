#!/usr/bin/env python3
"""Audita e remapeia citações locais do NotebookLM para numeração Vancouver global.

Por que existe:
    Cada chamada `nlm notebook query` gera números de citação locais ([1], [2]...)
    que mudam de bloco para bloco. Este script lê `bloco_1.json`..`bloco_5.json`,
    resolve cada `[N]` para o `source_id` real no NotebookLM, deduplica artigos
    idênticos cadastrados em cópias diferentes (ex.: PMC + periódico) e gera
    `blocos_auditados_vancouver.md` com citações Vancouver globais `(1)`, `(2)`.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
EXTRACOES_DIR = BASE_DIR / "extracoes"


def normalizar_titulo_dedup(titulo: str) -> str:
    """Normaliza título removendo sufixos de repositório para detectar duplicatas."""
    t = unicodedata.normalize("NFKD", titulo or "")
    t = "".join(c for c in t if not unicodedata.combining(c)).lower()
    # Remove sufixos típicos de indexação web (ex.: " - PMC", " | Nature...")
    t = re.sub(r"\s*[-|]\s*(pmc|pubmed|frontiers|nature.*|neuropsychopharmacology|translational psychiatry|research, society.*|abcs health sciences).*$", "", t)
    t = re.sub(r"\.pdf$", "", t)
    t = re.sub(r"^frontiers\s*\|\s*", "", t)
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return t


def expandir_intervalo_citacoes(expr: str) -> list[int]:
    """Converte expressões como '1, 3-5, 8' em lista [1, 3, 4, 5, 8]."""
    nums: list[int] = []
    for parte in expr.split(","):
        parte = parte.strip()
        if not parte:
            continue
        if "-" in parte:
            bounds = parte.split("-", 1)
            if bounds[0].strip().isdigit() and bounds[1].strip().isdigit():
                a, b = int(bounds[0].strip()), int(bounds[1].strip())
                if a <= b and (b - a) <= 30:
                    nums.extend(range(a, b + 1))
        elif parte.isdigit():
            nums.append(int(parte))
    return nums


def formatar_vancouver_grupo(nums: list[int]) -> str:
    """Formata lista ordenada de inteiros únicos como citação Vancouver '(1, 2, 5)'."""
    unicos = sorted(set(nums))
    return "(" + ", ".join(str(n) for n in unicos) + ")"


def main() -> int:
    parser = argparse.ArgumentParser(description="Audita e remapeia citações dos blocos para estilo Vancouver.")
    parser.add_argument("slug", help="Slug da emoção (ex.: Medo)")
    args = parser.parse_args()

    pasta_dir = EXTRACOES_DIR / args.slug
    manifesto_path = pasta_dir / "fontes_manifesto.json"
    if not manifesto_path.exists():
        print(f"Erro: manifesto não encontrado em {manifesto_path}", file=sys.stderr)
        return 1

    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    aprovadas = [f for f in manifesto.get("fontes", []) if f.get("include") is True and f.get("id")]

    # Atribui numeração Vancouver 1..K deduplicando artigos idênticos em fontes distintas
    titulo_para_num: dict[str, int] = {}
    source_id_para_num: dict[str, int] = {}
    catalogo_vancouver: list[dict] = []

    for f in aprovadas:
        chave = normalizar_titulo_dedup(f["title"]) or f["id"]
        if chave not in titulo_para_num:
            v_num = len(catalogo_vancouver) + 1
            titulo_para_num[chave] = v_num
            catalogo_vancouver.append(
                {
                    "v_num": v_num,
                    "title": f["title"],
                    "url": f.get("url", ""),
                    "source_ids": [f["id"]],
                }
            )
        else:
            v_num = titulo_para_num[chave]
            catalogo_vancouver[v_num - 1]["source_ids"].append(f["id"])
        source_id_para_num[f["id"]] = v_num

    secoes_saida: list[str] = [
        f"# {manifesto['emocao']} — Blocos Auditados (Numeração Vancouver Global)",
        "",
        f"- **Fontes aprovadas na whitelist:** {len(aprovadas)}",
        f"- **Artigos únicos após deduplicação:** {len(catalogo_vancouver)}",
        "",
        "## Mapa Canônico de Numeração Vancouver (1..N)",
        "",
        "| Vancouver | Título na Fonte | UUID(s) | URL |",
        "| :---: | :--- | :--- | :--- |",
    ]

    for item in catalogo_vancouver:
        uuids = ", ".join(f"`{sid}`" for sid in item["source_ids"])
        titulo_esc = item["title"].replace("|", "\\|")
        url_md = f"[link]({item['url']})" if item["url"] else "-"
        secoes_saida.append(f"| `({item['v_num']})` | {titulo_esc} | {uuids} | {url_md} |")

    orfaos_total = 0

    for b_num in range(1, 6):
        json_path = pasta_dir / f"bloco_{b_num}.json"
        md_path = pasta_dir / f"bloco_{b_num}.md"
        if not json_path.exists() or not md_path.exists():
            print(f"Aviso: bloco_{b_num} ausente em {pasta_dir}", file=sys.stderr)
            continue

        obj = json.loads(json_path.read_text(encoding="utf-8"))
        val = obj.get("value", obj) if isinstance(obj, dict) else {}
        refs = val.get("references", []) if isinstance(val, dict) else []

        # Mapeia cada citation_number local do bloco para o número Vancouver global
        local_para_global: dict[int, int] = {}
        for r in refs:
            cn = r.get("citation_number")
            sid = r.get("source_id")
            if isinstance(cn, int) and sid in source_id_para_num:
                local_para_global[cn] = source_id_para_num[sid]

        md_texto = md_path.read_text(encoding="utf-8")
        # Remove frontmatter YAML do bloco individual
        md_corpo = re.sub(r"^---\n.*?\n---\n+", "", md_texto, flags=re.DOTALL)

        def substituir_colchete(match: re.Match[str]) -> str:
            nonlocal orfaos_total
            conteudo = match.group(1)
            # Mantém marcações literais de lacuna ou metadados intactos
            if not re.fullmatch(r"[\d,\s-]+", conteudo):
                return match.group(0)
            locais = expandir_intervalo_citacoes(conteudo)
            globais = []
            for loc in locais:
                if loc in local_para_global:
                    globais.append(local_para_global[loc])
                else:
                    orfaos_total += 1
            if not globais:
                return f"[CIT_NAO_RESOLVIDA:{conteudo}]"
            return formatar_vancouver_grupo(globais)

        md_remap = re.sub(r"\[([^\[\]]+)\]", substituir_colchete, md_corpo)
        secoes_saida.append("\n---\n\n" + md_remap.strip())

    out_path = pasta_dir / "blocos_auditados_vancouver.md"
    out_path.write_text("\n".join(secoes_saida) + "\n", encoding="utf-8")
    print(f"Auditoria concluída: {out_path.name} | Artigos únicos: {len(catalogo_vancouver)} | Citações órfãs: {orfaos_total}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
