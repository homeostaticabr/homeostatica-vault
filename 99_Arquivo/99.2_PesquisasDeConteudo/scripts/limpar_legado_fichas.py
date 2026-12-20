#!/usr/bin/env python3
"""Identifica e limpa arquivos órfãos legados (V1 / pré-renumeração) em extracoes/<SLUG>/fichas/.

Por que existe:
    Durante a migração V1 -> V2 e após exclusões de fontes paywalled com renumeração
    Vancouver, arquivos antigos (`ficha_XX_<uuid>.md/.json`) permaneceram no disco em
    pastas como Culpa (105 arquivos para 26 fontes) e Vergonha (77 para 19).
    Este script usa `fontes_manifesto.json` (`include: true`) como fonte oficial da
    verdade para listar (--dry-run, padrão) ou remover (--executar) apenas órfãos,
    sem consumir tokens de IA nem cota do NotebookLM.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
CONFIG_PATH = SCRIPTS_DIR / "config_pastas.json"
EXTRACOES_DIR = BASE_DIR / "extracoes"


def carregar_aprovadas(manifesto_path: Path) -> list[dict]:
    """Retorna fontes include=true ordenadas deterministicamente como em extrair_por_fonte.py."""
    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    aprovadas = [
        f for f in manifesto.get("fontes", [])
        if f.get("include") is True and f.get("id")
    ]
    # Mantém exatamente o mesmo critério de ordenação de extrair_por_fonte.py para casar os nomes ficha_XX_<uid8>
    return sorted(aprovadas, key=lambda f: (f.get("title") or "").lower())


def formatar_tamanho(n_bytes: int) -> str:
    """Converte bytes em representação legível (KB/MB)."""
    if n_bytes >= 1024 * 1024:
        return f"{n_bytes / (1024 * 1024):.2f} MB"
    return f"{n_bytes / 1024:.1f} KB"


def auditar_pasta(slug: str) -> dict:
    """Compara os arquivos reais em fichas/ contra o conjunto canônico esperado pelo manifesto V2."""
    pasta_dir = EXTRACOES_DIR / slug
    manifesto_path = pasta_dir / "fontes_manifesto.json"
    fichas_dir = pasta_dir / "fichas"

    if not manifesto_path.exists():
        return {"slug": slug, "erro": f"Manifesto ausente: {manifesto_path}"}

    aprovadas = carregar_aprovadas(manifesto_path)
    esperados: set[str] = set()
    uuids_ativos: set[str] = set()

    for idx, fonte in enumerate(aprovadas, start=1):
        uid8 = fonte["id"][:8]
        uuids_ativos.add(uid8)
        esperados.add(f"ficha_{idx:02d}_{uid8}.md")
        esperados.add(f"ficha_{idx:02d}_{uid8}.json")

    existentes = sorted(p for p in fichas_dir.iterdir() if p.is_file()) if fichas_dir.exists() else []
    nomes_existentes = {p.name for p in existentes}

    orfaos = [p for p in existentes if p.name not in esperados]
    faltantes = sorted(esperados - nomes_existentes)

    # Classifica cada órfão para facilitar revisão humana no dry-run
    orfaos_detalhe = []
    for p in orfaos:
        uid_no_nome = next((u for u in uuids_ativos if u in p.name), None)
        categoria = "indice_antigo_uuid_ativo" if uid_no_nome else "uuid_excluido_ou_legado"
        orfaos_detalhe.append(
            {
                "path": p,
                "nome": p.name,
                "bytes": p.stat().st_size,
                "categoria": categoria,
            }
        )

    return {
        "slug": slug,
        "fontes_ativas": len(aprovadas),
        "esperados": len(esperados),
        "existentes": len(existentes),
        "orfaos": orfaos_detalhe,
        "faltantes": faltantes,
        "bytes_orfaos": sum(item["bytes"] for item in orfaos_detalhe),
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Lista (--dry-run, padrão) ou remove (--executar) arquivos órfãos legados em extracoes/<SLUG>/fichas/."
    )
    parser.add_argument("--slug", default=None, help="Executa apenas para uma emoção específica (ex.: Culpa)")
    parser.add_argument(
        "--executar",
        action="store_true",
        help="Remove definitivamente os arquivos órfãos do disco. Sem esta flag, roda apenas em modo --dry-run.",
    )
    parser.add_argument(
        "--detalhar",
        action="store_true",
        help="Exibe a lista individual de cada arquivo órfão por pasta.",
    )
    args = parser.parse_args()

    pastas = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    if args.slug:
        pastas = [p for p in pastas if p["slug"].lower() == args.slug.lower()]
        if not pastas:
            print(f"Erro: slug '{args.slug}' não encontrado em {CONFIG_PATH}.", file=sys.stderr)
            return 1

    modo = "EXECUÇÃO REAL (REMOÇÃO)" if args.executar else "DRY-RUN (SOMENTE LISTAGEM)"
    print(f"=== Limpeza de Legado em fichas/ — Modo: {modo} ===\n")
    print(f"{'Emoção':<18} {'Ativas':>6} {'Esper.':>6} {'Disco':>6} {'Órfãos':>7} {'Falt.':>6} {'Tamanho órfãos':>15}")
    print("-" * 74)

    total_orfaos = 0
    total_faltantes = 0
    total_bytes = 0
    removidos = 0

    for p in pastas:
        res = auditar_pasta(p["slug"])
        if "erro" in res:
            print(f"{p['slug']:<18} ERRO: {res['erro']}")
            continue

        n_orfaos = len(res["orfaos"])
        n_falt = len(res["faltantes"])
        total_orfaos += n_orfaos
        total_faltantes += n_falt
        total_bytes += res["bytes_orfaos"]

        print(
            f"{res['slug']:<18} {res['fontes_ativas']:>6} {res['esperados']:>6} "
            f"{res['existentes']:>6} {n_orfaos:>7} {n_falt:>6} {formatar_tamanho(res['bytes_orfaos']):>15}"
        )

        if args.detalhar and res["orfaos"]:
            for item in res["orfaos"]:
                print(f"    - [{item['categoria']}] {item['nome']} ({formatar_tamanho(item['bytes'])})")

        if res["faltantes"]:
            for nome in res["faltantes"]:
                print(f"    ! FALTANTE: {nome}")

        if args.executar and res["orfaos"]:
            for item in res["orfaos"]:
                item["path"].unlink()
                removidos += 1

    print("-" * 74)
    print(
        f"{'TOTAL':<18} {'':>6} {'':>6} {'':>6} {total_orfaos:>7} "
        f"{total_faltantes:>6} {formatar_tamanho(total_bytes):>15}"
    )

    if args.executar:
        print(f"\nLimpeza concluída: {removidos} arquivo(s) órfão(s) removido(s) ({formatar_tamanho(total_bytes)} liberados).")
    else:
        print(
            "\n[DRY-RUN] Nenhum arquivo foi apagado. "
            "Após validar a listagem, rode com `--executar` para deletar definitivamente os órfãos."
        )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
