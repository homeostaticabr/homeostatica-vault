#!/usr/bin/env python3
"""Extrai os 6 blocos científicos de uma emoção via `nlm notebook query`.

Por que existe:
    Executa a mineração diretamente no motor RAG do NotebookLM usando apenas
    os UUIDs aprovados em `fontes_manifesto.json` (--source-ids) e abrindo
    conversas isoladas (--new-conversation) por bloco temático, zerando o
    consumo de tokens de leitura de PDFs no Antigravity/OpenCode e evitando
    contaminação circular.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
CONFIG_PATH = SCRIPTS_DIR / "config_pastas.json"
PROMPTS_MD_PATH = BASE_DIR / "prompts" / "01_BlocosDeExtracao.md"
EXTRACOES_DIR = BASE_DIR / "extracoes"


def carregar_prompts() -> tuple[str, dict[int, str]]:
    """Extrai dinamicamente o cabeçalho e os 6 blocos de `01_BlocosDeExtracao.md`.

    Mantém `01_BlocosDeExtracao.md` como única fonte da verdade para os prompts,
    evitando duplicação de texto dentro do código Python.
    """
    conteudo = PROMPTS_MD_PATH.read_text(encoding="utf-8")
    blocos_texto = re.findall(r"```text\n(.*?)\n```", conteudo, flags=re.DOTALL)
    if len(blocos_texto) != 7:
        raise ValueError(
            f"Esperava 7 blocos ```text``` (1 cabeçalho + 6 blocos) em {PROMPTS_MD_PATH}, encontrei {len(blocos_texto)}."
        )
    cabecalho = blocos_texto[0].strip()
    prompts_por_bloco = {i: blocos_texto[i + 1].strip() for i in range(6)}
    return cabecalho, prompts_por_bloco


def extrair_resposta_nlm(raw_stdout: str) -> tuple[str, dict | list | None]:
    """Tenta interpretar a saída JSON de `nlm notebook query --json`.

    Como versões diferentes da CLI podem variar as chaves do JSON ou incluir
    avisos antes do payload, faz fallback seguro preservando o texto bruto.
    """
    texto = raw_stdout.strip()
    try:
        data = json.loads(texto)
    except json.JSONDecodeError:
        # Tenta localizar o primeiro objeto JSON caso haja log antes do payload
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
        # Algumas respostas aninham dentro de `value` ou `result`
        for wrapper in ("value", "result", "data"):
            sub = data.get(wrapper)
            if isinstance(sub, dict):
                for chave in ("answer", "response", "text", "content"):
                    if isinstance(sub.get(chave), str) and sub[chave].strip():
                        return sub[chave].strip(), data
        return json.dumps(data, ensure_ascii=False, indent=2), data

    return json.dumps(data, ensure_ascii=False, indent=2), data


def executar_bloco(
    notebook_id: str,
    source_ids: list[str],
    prompt_final: str,
    timeout_sec: int,
) -> tuple[str, dict | list | None, str]:
    """Executa uma consulta isolada no NotebookLM via CLI."""
    cmd = [
        "nlm",
        "notebook",
        "query",
        notebook_id,
        prompt_final,
        "--source-ids",
        ",".join(source_ids),
        "--new-conversation",
        "--timeout",
        str(timeout_sec),
        "--json",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Erro no `nlm notebook query` (exit={proc.returncode}): {proc.stderr.strip() or proc.stdout.strip()}"
        )
    resposta_md, json_obj = extrair_resposta_nlm(proc.stdout)
    return resposta_md, json_obj, proc.stdout


def main() -> int:
    parser = argparse.ArgumentParser(description="Extrai os 6 blocos científicos de uma emoção via NotebookLM.")
    parser.add_argument("slug", help="Slug da emoção conforme config_pastas.json (ex.: Medo, EstresseClinico)")
    parser.add_argument(
        "--blocos",
        default="0,1,2,3,4,5",
        help="Lista separada por vírgula dos blocos a executar (padrão: 0,1,2,3,4,5)",
    )
    parser.add_argument("--timeout", type=int, default=240, help="Timeout em segundos por bloco (padrão: 240)")
    parser.add_argument("--force", action="store_true", help="Reexecuta mesmo se bloco_N.md já existir")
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
        print(f"Erro: manifesto não encontrado em {manifesto_path}. Rode listar_fontes.py primeiro.", file=sys.stderr)
        return 1

    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    aprovadas = [f for f in manifesto.get("fontes", []) if f.get("include") is True and f.get("id")]
    if not aprovadas:
        print(f"Erro: nenhuma fonte com include=true em {manifesto_path}.", file=sys.stderr)
        return 1

    source_ids = [f["id"] for f in aprovadas]
    cabecalho_tpl, prompts_blocos = carregar_prompts()

    escopo_extra = f"ESCOPO ADICIONAL: {alvo['escopo_extra']}" if alvo.get("escopo_extra") else ""
    cabecalho = cabecalho_tpl.replace("{EMOCAO}", alvo["emocao"]).replace("{ESCOPO_EXTRA}", escopo_extra).strip()

    blocos_desejados = [int(b.strip()) for b in args.blocos.split(",") if b.strip()]
    print(f"Iniciando extração de {alvo['emocao']} ({slug}) | Fontes aprovadas: {len(source_ids)} | Blocos: {blocos_desejados}")

    for b_num in blocos_desejados:
        if b_num not in prompts_blocos:
            print(f"Aviso: bloco {b_num} inexistente, ignorando.", file=sys.stderr)
            continue

        md_out = pasta_dir / f"bloco_{b_num}.md"
        json_out = pasta_dir / f"bloco_{b_num}.json"
        if md_out.exists() and not args.force:
            print(f"  [Bloco {b_num}] Já existe ({md_out.name}); pulando (use --force para sobrescrever).")
            continue

        tarefa = prompts_blocos[b_num].replace("{EMOCAO}", alvo["emocao"]).strip()
        prompt_final = f"{cabecalho}\n\n{tarefa}"

        print(f"  [Bloco {b_num}] Consultando NotebookLM ({len(source_ids)} fontes)...", flush=True)
        resposta_md, json_obj, raw_stdout = executar_bloco(
            notebook_id=alvo["notebook_id"],
            source_ids=source_ids,
            prompt_final=prompt_final,
            timeout_sec=args.timeout,
        )

        if json_obj is not None:
            json_out.write_text(json.dumps(json_obj, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
        else:
            json_out.write_text(raw_stdout, encoding="utf-8")

        agora = datetime.now().strftime("%d/%m/%Y %H:%M")
        conteudo_md = (
            f"---\n"
            f"tipo: extracao_intermediaria\n"
            f"emocao: {alvo['emocao']}\n"
            f"bloco_extracao: {b_num}\n"
            f"fontes_consultadas: {len(source_ids)}\n"
            f"extraido_em: {agora}\n"
            f"---\n\n"
            f"# {alvo['emocao']} — Bloco {b_num}\n\n"
            f"{resposta_md}\n"
        )
        md_out.write_text(conteudo_md, encoding="utf-8")
        print(f"  [Bloco {b_num}] Salvo em {md_out.name} e {json_out.name}.")

    print("Extração concluída!")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
