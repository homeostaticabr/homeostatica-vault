#!/usr/bin/env python3
"""Extrai uma Ficha Factual Profunda por fonte aprovada no NotebookLM (Pipeline V2).

Por que existe:
    Substitui a extração V1 em blocos multi-fonte (que misturava achados entre
    artigos e exigia auditoria extra pós-extração). Aqui cada UUID aprovado na
    whitelist é consultado isoladamente (`--source-ids <1_UUID>`) em inglês,
    sem teto artificial de palavras, gerando fichas individuais numeradas `(1)..(N)`
    e consolidando-as em `fichas_consolidadas.md` com zero contaminação cruzada.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
CONFIG_PATH = SCRIPTS_DIR / "config_pastas.json"
PROMPTS_MD_PATH = BASE_DIR / "prompts" / "01_BlocosDeExtracao.md"
EXTRACOES_DIR = BASE_DIR / "extracoes"

EMOCAO_EN: dict[str, str] = {
    "Medo": "Fear",
    "Ansiedade": "Anxiety",
    "Rejeicao": "Rejection",
    "Abandono": "Abandonment",
    "Culpa": "Guilt",
    "Vergonha": "Shame",
    "Humilhacao": "Humiliation",
    "Injustica": "Injustice",
    "Luto": "Grief",
    "Tristeza": "Sadness",
    "Solidao": "Loneliness",
    "Raiva": "Anger",
    "Traicao": "Betrayal",
    "Burnout": "Occupational Burnout",
    "EstresseClinico": "Clinical Stress (Burnout, Secondary Traumatic Stress, Vicarious Trauma, and Compassion Fatigue)",
}


def carregar_prompt_v2() -> str:
    """Extrai o prompt único V2 de `01_BlocosDeExtracao.md` mantendo única fonte da verdade."""
    conteudo = PROMPTS_MD_PATH.read_text(encoding="utf-8")
    blocos = re.findall(r"```text\n(.*?)\n```", conteudo, flags=re.DOTALL)
    if not blocos:
        raise ValueError(f"Nenhum bloco ```text``` encontrado em {PROMPTS_MD_PATH}.")
    return blocos[0].strip()


def extrair_resposta_nlm(raw_stdout: str) -> tuple[str, dict | list | None]:
    """Interpreta a saída JSON de `nlm notebook query --json` com fallback seguro."""
    texto = raw_stdout.strip()
    try:
        data = json.loads(texto)
    except json.JSONDecodeError:
        match = re.search(r"(\{.*\}|\[.*\])", texto, flags=re.DOTALL)
        if not match:
            return texto, None
        try:
            data = json.loads(match.group(1))
        except json.JSONDecodeError:
            return texto, None

    if isinstance(data, dict):
        for chave in ("answer", "response", "text", "content", "output"):
            if isinstance(data.get(chave), str) and data[chave].strip():
                return data[chave].strip(), data
        for wrapper in ("value", "result", "data"):
            sub = data.get(wrapper)
            if isinstance(sub, dict):
                for chave in ("answer", "response", "text", "content"):
                    if isinstance(sub.get(chave), str) and sub[chave].strip():
                        return sub[chave].strip(), data
        return json.dumps(data, ensure_ascii=False, indent=2), data

    return json.dumps(data, ensure_ascii=False, indent=2), data


def consultar_fonte(notebook_id: str, source_id: str, prompt_final: str, timeout_sec: int) -> tuple[str, dict | list | None, str]:
    """Consulta uma única fonte isolada no NotebookLM via CLI."""
    cmd = [
        "nlm",
        "notebook",
        "query",
        notebook_id,
        prompt_final,
        "--source-ids",
        source_id,
        "--new-conversation",
        "--timeout",
        str(timeout_sec),
        "--json",
    ]
    try:
        proc = subprocess.run(cmd, capture_output=True, text=True, check=False, timeout=timeout_sec + 30)
    except subprocess.TimeoutExpired as exc:
        raise RuntimeError(f"Timeout de subprocesso ({timeout_sec + 30}s) no `nlm notebook query` para {source_id}.") from exc
    if proc.returncode != 0:
        raise RuntimeError(
            f"Erro no `nlm notebook query` para {source_id} (exit={proc.returncode}): "
            f"{proc.stderr.strip() or proc.stdout.strip()}"
        )
    resposta_md, json_obj = extrair_resposta_nlm(proc.stdout)
    return resposta_md, json_obj, proc.stdout


def main() -> int:
    parser = argparse.ArgumentParser(description="Extrai fichas científicas individuais (1 UUID por consulta) no NotebookLM (V2).")
    parser.add_argument("slug", help="Slug da emoção conforme config_pastas.json (ex.: Rejeicao)")
    parser.add_argument("--timeout", type=int, default=240, help="Timeout em segundos por fonte (padrão: 240)")
    parser.add_argument("--force", action="store_true", help="Reexecuta mesmo se a ficha individual já existir")
    parser.add_argument("--somente", default=None, help="Lista separada por vírgula de índices Vancouver (1..N) para reprocessar")
    parser.add_argument("--workers", type=int, default=1, help="Consultas simultâneas no NotebookLM (padrão: 1; recomendado 2 para acelerar sem sobrecarga)")
    args = parser.parse_args()

    pastas = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    alvo = next((p for p in pastas if p["slug"].lower() == args.slug.lower()), None)
    if not alvo:
        slugs = ", ".join(p["slug"] for p in pastas)
        print(f"Erro: slug '{args.slug}' inválido. Opções: {slugs}", file=sys.stderr)
        return 1

    slug = alvo["slug"]
    pasta_dir = EXTRACOES_DIR / slug
    manifesto_path = pasta_dir / "fontes_manifesto.json"
    if not manifesto_path.exists():
        print(f"Erro: manifesto não encontrado em {manifesto_path}. Rode listar_fontes.py --slug {slug} primeiro.", file=sys.stderr)
        return 1

    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    aprovadas = [f for f in manifesto.get("fontes", []) if f.get("include") is True and f.get("id")]
    if not aprovadas:
        print(f"Erro: nenhuma fonte com include=true em {manifesto_path}.", file=sys.stderr)
        return 1

    # Ordenação determinística por título para manter numeração Vancouver estável entre execuções
    aprovadas = sorted(aprovadas, key=lambda f: (f.get("title") or "").lower())

    somente_set: set[int] | None = None
    if args.somente:
        somente_set = {int(x.strip()) for x in args.somente.split(",") if x.strip()}

    prompt_tpl = carregar_prompt_v2()
    emocao_en = EMOCAO_EN.get(slug, alvo["emocao"])
    escopo_extra = f"ADDITIONAL SCOPE: {alvo['escopo_extra']}" if alvo.get("escopo_extra") else ""
    prompt_base = prompt_tpl.replace("{EMOTION}", emocao_en).replace("{EXTRA_SCOPE}", escopo_extra).strip()

    fichas_dir = pasta_dir / "fichas"
    fichas_dir.mkdir(parents=True, exist_ok=True)

    print(f"Iniciando extração V2 de {emocao_en} ({slug}) | Fontes full-text aprovadas: {len(aprovadas)} | Workers: {args.workers}")
    fichas_por_idx: dict[int, str] = {}
    tabela_vancouver: list[str] = []
    pendentes: list[tuple[int, dict, Path, Path]] = []

    for v_idx, fonte in enumerate(aprovadas, start=1):
        uid = fonte["id"]
        titulo = fonte.get("title") or "(untitled)"
        url = fonte.get("url") or "-"
        chars = fonte.get("char_count", "?")
        md_out = fichas_dir / f"ficha_{v_idx:02d}_{uid[:8]}.md"
        json_out = fichas_dir / f"ficha_{v_idx:02d}_{uid[:8]}.json"

        titulo_esc = titulo.replace("|", "\\|")
        tabela_vancouver.append(f"| `({v_idx})` | {titulo_esc} | `{uid}` | {chars} | {url} |")

        if somente_set is not None and v_idx not in somente_set:
            if md_out.exists():
                fichas_por_idx[v_idx] = md_out.read_text(encoding="utf-8")
            continue

        if md_out.exists() and not args.force:
            print(f"  [{v_idx}/{len(aprovadas)}] Já existe ({md_out.name}); pulando.")
            fichas_por_idx[v_idx] = md_out.read_text(encoding="utf-8")
            continue

        if not args.force:
            # Reutiliza ficha já extraída para o mesmo UUID quando a numeração Vancouver muda (evita reconsultar o NotebookLM).
            cached_mds = sorted(fichas_dir.glob(f"ficha_*_{uid[:8]}.md"))
            if cached_mds:
                old_md = cached_mds[0]
                conteudo_antigo = old_md.read_text(encoding="utf-8")
                conteudo_novo = re.sub(
                    r"^## Source \(\d+\) — ",
                    f"## Source ({v_idx}) — ",
                    conteudo_antigo,
                    count=1,
                )
                md_out.write_text(conteudo_novo, encoding="utf-8")
                if old_md != md_out:
                    old_md.unlink()
                old_json = old_md.with_suffix(".json")
                if old_json.exists() and old_json != json_out:
                    old_json.replace(json_out)
                print(f"  [{v_idx}/{len(aprovadas)}] Cache UUID reutilizado ({old_md.name} -> {md_out.name}); 0 cota.")
                fichas_por_idx[v_idx] = conteudo_novo
                continue

        pendentes.append((v_idx, fonte, md_out, json_out))

    def _processar_uma(tarefa: tuple[int, dict, Path, Path]) -> tuple[int, str, str]:
        v_idx, fonte, md_out, json_out = tarefa
        uid = fonte["id"]
        titulo = fonte.get("title") or "(untitled)"
        url = fonte.get("url") or "-"
        chars = fonte.get("char_count", "?")
        print(f"  [{v_idx}/{len(aprovadas)}] Consultando fonte única [{uid[:8]}]: {titulo[:65]}...", flush=True)
        resposta_md, json_obj, raw_stdout = consultar_fonte(
            notebook_id=alvo["notebook_id"],
            source_id=uid,
            prompt_final=prompt_base,
            timeout_sec=args.timeout,
        )
        if json_obj is not None:
            json_out.write_text(json.dumps(json_obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        else:
            json_out.write_text(raw_stdout, encoding="utf-8")

        agora = datetime.now().strftime("%d/%m/%Y %H:%M")
        ficha_md = (
            f"## Source ({v_idx}) — {titulo}\n\n"
            f"- **UUID:** `{uid}`\n"
            f"- **URL:** {url}\n"
            f"- **Char count:** `{chars}` | **Extracted:** {agora}\n\n"
            f"{resposta_md}\n"
        )
        md_out.write_text(ficha_md, encoding="utf-8")
        return v_idx, md_out.name, ficha_md

    if pendentes:
        max_w = max(1, args.workers)
        if max_w == 1:
            for t in pendentes:
                v_idx, fname, ficha_md = _processar_uma(t)
                fichas_por_idx[v_idx] = ficha_md
                print(f"  [{v_idx}/{len(aprovadas)}] Salva em {fname}.")
        else:
            # Executa em lote paralelo controlado preservando ordenação Vancouver no consolidado
            with ThreadPoolExecutor(max_workers=max_w) as pool:
                futuros = {pool.submit(_processar_uma, t): t[0] for t in pendentes}
                for fut in as_completed(futuros):
                    v_idx, fname, ficha_md = fut.result()
                    fichas_por_idx[v_idx] = ficha_md
                    print(f"  [{v_idx}/{len(aprovadas)}] Salva em {fname}.")

    fichas_consolidadas = [fichas_por_idx[i] for i in sorted(fichas_por_idx)]

    consolidado_path = pasta_dir / "fichas_consolidadas.md"
    cabecalho_consolidado = [
        f"# {emocao_en} ({slug}) — Consolidated Single-Source Fact Sheets (V2)",
        "",
        f"- **Approved full-text sources:** {len(aprovadas)}",
        f"- **Generated at:** {datetime.now().strftime('%d/%m/%Y %H:%M')}",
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
    consolidado_path.write_text("\n".join(cabecalho_consolidado) + "\n---\n\n".join(fichas_consolidadas), encoding="utf-8")
    print(f"Extração V2 concluída! Consolidado salvo em: {consolidado_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
