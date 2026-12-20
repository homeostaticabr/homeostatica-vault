#!/usr/bin/env python3
"""Sincroniza o caderno do NotebookLM com a curadoria V2 (sobe PMC aprovados e remove excluídas).

Por que existe:
    Garante que o caderno real dentro do NotebookLM permaneça 100% fiel à whitelist
    saneada (sem duplicatas, arquivos Word internos, PDFs-imagem ou páginas só-resumo
    do PubMed), evitando acúmulo de ruído nas bases de cada emoção.
"""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
CONFIG_PATH = SCRIPTS_DIR / "config_pastas.json"
EXTRACOES_DIR = BASE_DIR / "extracoes"


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Adiciona URLs aprovadas e/ou remove fontes excluídas (include=false) do NotebookLM."
    )
    parser.add_argument("slug", help="Slug da emoção conforme config_pastas.json (ex.: Rejeicao)")
    parser.add_argument(
        "--add-url",
        action="append",
        default=[],
        help="URL aprovada para adicionar ao caderno (pode repetir a flag)",
    )
    parser.add_argument(
        "--limpar-excluidas",
        action="store_true",
        help="Remove do NotebookLM todas as fontes com include=false em fontes_manifesto.json",
    )
    parser.add_argument(
        "--executar",
        action="store_true",
        help="Executa de fato as alterações no NotebookLM (sem esta flag roda em simulação dry-run)",
    )
    args = parser.parse_args()

    pastas = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    alvo = next((p for p in pastas if p["slug"].lower() == args.slug.lower()), None)
    if not alvo:
        print(f"Erro: slug '{args.slug}' inválido.", file=sys.stderr)
        return 1

    slug = alvo["slug"]
    notebook_id = alvo["notebook_id"]
    manifesto_path = EXTRACOES_DIR / slug / "fontes_manifesto.json"
    if not manifesto_path.exists():
        print(f"Erro: manifesto não encontrado em {manifesto_path}. Rode listar_fontes.py --slug {slug} primeiro.", file=sys.stderr)
        return 1

    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    excluidas = [f for f in manifesto.get("fontes", []) if f.get("include") is False and f.get("id")]

    print(f"Sincronização V2: {alvo['emocao']} ({slug}) | Notebook: {notebook_id}")
    print(f"  - URLs para adicionar: {len(args.add_url)}")
    print(f"  - Fontes excluídas para remover: {len(excluidas) if args.limpar_excluidas else 0}")

    if not args.executar:
        print("\n[DRY-RUN] Nenhuma alteração aplicada. Rode com --executar para confirmar:")
        for u in args.add_url:
            print(f"  + ADD: {u}")
        if args.limpar_excluidas:
            for f in excluidas:
                print(f"  - DEL: #{f['index']} [{f['id']}] {f['title'][:70]} ({f['motivo']})")
        return 0

    falhas_add: list[str] = []
    if args.add_url:
        # Adiciona URLs uma a uma para que eventual bloqueio/rejeição de uma página pelo NotebookLM não aborte todo o lote nem impeça a limpeza
        print(f"Adicionando {len(args.add_url)} URL(s) aprovada(s) ao NotebookLM...", flush=True)
        for u in args.add_url:
            cmd_add = ["nlm", "source", "add", notebook_id, "--url", u, "--wait"]
            proc = subprocess.run(cmd_add, capture_output=True, text=True, check=False)
            if proc.returncode == 0:
                print(f"  + OK: {u}", flush=True)
            else:
                falhas_add.append(u)
                err = proc.stderr.strip() or proc.stdout.strip()
                print(f"  ! REJEITADA pelo NotebookLM: {u} ({err.splitlines()[-1] if err else 'erro'})", file=sys.stderr, flush=True)

        # Quando o NotebookLM rejeita uma URL ele ainda cria uma fonte fantasma status=3; removê-las evita sujeira no caderno
        if falhas_add:
            proc_src = subprocess.run(["nlm", "source", "list", "--json", notebook_id], capture_output=True, text=True, check=False)
            if proc_src.returncode == 0 and proc_src.stdout.strip():
                try:
                    zumbis = [s["id"] for s in json.loads(proc_src.stdout) if s.get("status") == 3 and s.get("id")]
                    if zumbis:
                        subprocess.run(["nlm", "source", "delete", *zumbis, "--confirm"], capture_output=True, text=True, check=False)
                        print(f"  -> {len(zumbis)} fonte(s) fantasma (status=3) removida(s) automaticamente.", flush=True)
                except json.JSONDecodeError:
                    pass

    if args.limpar_excluidas and excluidas:
        ids_del = [f["id"] for f in excluidas]
        cmd_del = ["nlm", "source", "delete", *ids_del, "--confirm"]
        print(f"Removendo {len(ids_del)} fontes excluídas do NotebookLM...", flush=True)
        proc = subprocess.run(cmd_del, capture_output=True, text=True, check=False)
        if proc.returncode != 0:
            raise RuntimeError(f"Falha ao remover fontes: {proc.stderr.strip() or proc.stdout.strip()}")
        print("  -> Fontes excluídas removidas com sucesso.")

    # Re-sincroniza manifesto local após alteração no caderno
    print("Atualizando fontes_manifesto.json e triagem_v2.md...", flush=True)
    proc_list = subprocess.run(
        [sys.executable, str(SCRIPTS_DIR / "listar_fontes.py"), "--slug", slug],
        capture_output=True,
        text=True,
        check=False,
    )
    if proc_list.returncode != 0:
        raise RuntimeError(f"Falha ao re-listar fontes: {proc_list.stderr.strip() or proc_list.stdout.strip()}")
    print(proc_list.stdout.strip())
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
