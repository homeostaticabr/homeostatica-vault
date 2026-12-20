#!/usr/bin/env python3
"""Executa auditoria cirúrgica por fonte única no NotebookLM para validar dados críticos.

Por que existe:
    Quando o NotebookLM sintetiza 20+ fontes de uma só vez (Passo 2), pode misturar
    achados empíricos próprios de um estudo com citações da introdução ou converter
    hipóteses testadas em resultados fechados. Este script isola cada artigo-chave
    via `--source-ids <1_UUID>` e `--new-conversation`, transferindo o custo de
    leitura do PDF integral para o motor do NotebookLM e devolvendo ao agente
    apenas um resumo curto e auditável em `auditoria_fontes_chave.md`.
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
EXTRACOES_DIR = BASE_DIR / "extracoes"

# Wrapper padrão que obriga o NotebookLM a separar dado empírico próprio de citação de revisão
# e emitir um veredito padronizado em 4 níveis para eliminar ambiguidade na auditoria.
CABECALHO_AUDITORIA = (
    "AUDITORIA CIRÚRGICA DE FONTE ÚNICA: Responda usando EXCLUSIVAMENTE o texto desta fonte específica. "
    "Separe explicitamente em tópicos curtos: "
    "(A) O que os autores MEDIRAM/TESTARAM empiricamente neste trabalho (desenho, espécie/amostra N, variáveis, números exatos e direção dos efeitos significativos vs. não significativos — deixando explícito se houve prova causal ou apenas associação/correlação); "
    "(B) O que é apenas citação secundária de outros autores na introdução, revisão ou discussão; "
    "(C) VEREDITO PADRONIZADO para a afirmação auditada — escolha EXATAMENTE um rótulo entre: "
    "`Confirmado` | `Parcial` | `Citação secundária` | `Não consta`, seguido de justificativa em 1 frase objetiva. "
    "Se algum ponto perguntado NÃO constar no texto, escreva literalmente 'NÃO CONSTA NA FONTE'. "
    "Seja objetivo, rigoroso e sem especulação."
)


def extrair_resposta_nlm(raw_stdout: str) -> tuple[str, dict | list | None]:
    """Interpreta a saída JSON de `nlm notebook query --json` com fallback seguro.

    Mantém a mesma lógica tolerante de `extrair_emocao.py` porque diferentes versões
    da CLI podem variar o campo raiz da resposta (`answer`, `response`, `value`, etc.).
    """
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


def consultar_fonte_unica(
    notebook_id: str,
    source_uuid: str,
    pergunta: str,
    timeout_sec: int,
) -> tuple[str, dict | list | None]:
    """Executa consulta isolada em uma única fonte do NotebookLM."""
    prompt_final = f"{CABECALHO_AUDITORIA}\n\nPERGUNTA DE AUDITORIA:\n{pergunta.strip()}"
    cmd = [
        "nlm",
        "notebook",
        "query",
        notebook_id,
        prompt_final,
        "--source-ids",
        source_uuid,
        "--new-conversation",
        "--timeout",
        str(timeout_sec),
        "--json",
    ]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(
            f"Erro no `nlm notebook query` para UUID {source_uuid} (exit={proc.returncode}): "
            f"{proc.stderr.strip() or proc.stdout.strip()}"
        )
    return extrair_resposta_nlm(proc.stdout)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Audita fontes específicas de uma emoção via consultas isoladas por UUID no NotebookLM."
    )
    parser.add_argument("slug", help="Slug da emoção conforme config_pastas.json (ex.: Rejeicao, Ansiedade)")
    parser.add_argument(
        "--perguntas",
        default=None,
        help="Caminho do JSON de perguntas (padrão: extracoes/<SLUG>/auditoria_perguntas.json)",
    )
    parser.add_argument("--timeout", type=int, default=180, help="Timeout em segundos por consulta (padrão: 180)")
    args = parser.parse_args()

    pastas = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    alvo = next((p for p in pastas if p["slug"].lower() == args.slug.lower()), None)
    if not alvo:
        slugs = ", ".join(p["slug"] for p in pastas)
        print(f"Erro: slug '{args.slug}' inválido. Opções: {slugs}", file=sys.stderr)
        return 1

    slug = alvo["slug"]
    pasta_dir = EXTRACOES_DIR / slug
    perguntas_path = Path(args.perguntas) if args.perguntas else (pasta_dir / "auditoria_perguntas.json")
    if not perguntas_path.exists():
        print(f"Erro: arquivo de perguntas não encontrado em {perguntas_path}.", file=sys.stderr)
        return 1

    manifesto_path = pasta_dir / "fontes_manifesto.json"
    if not manifesto_path.exists():
        print(f"Erro: manifesto não encontrado em {manifesto_path}.", file=sys.stderr)
        return 1

    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    # Bloqueio de segurança: nunca consultar fontes excluídas da whitelist aprovada
    uuids_aprovados = {
        f["id"]: f.get("title", "")
        for f in manifesto.get("fontes", [])
        if f.get("include") is True and f.get("id")
    }

    itens = json.loads(perguntas_path.read_text(encoding="utf-8"))
    if not isinstance(itens, list) or not itens:
        print("Erro: auditoria_perguntas.json deve ser uma lista não vazia.", file=sys.stderr)
        return 1

    resultados = []
    md_linhas = [
        "---",
        "tipo: auditoria_pos_extracao",
        f"emocao: {alvo['emocao']}",
        f"slug: {slug}",
        f"fontes_auditadas: {len(itens)}",
        f"auditado_em: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
        "---",
        "",
        f"# {alvo['emocao']} — Auditoria Cirúrgica de Fontes-Chave",
        "",
    ]

    print(f"Iniciando auditoria cirúrgica de {alvo['emocao']} ({slug}) | Fontes: {len(itens)}")
    for idx, item in enumerate(itens, 1):
        uuid = item.get("uuid", "").strip()
        ref = item.get("ref", "?")
        autor = item.get("autor", "Fonte não nomeada")
        categoria_risco = item.get("categoria_risco", "nao_especificada")
        afirmacao_relatorio = item.get("afirmacao_relatorio", "").strip()
        pergunta = item.get("pergunta", "").strip()

        if not uuid or uuid not in uuids_aprovados:
            raise ValueError(
                f"Item {idx} (ref {ref}): UUID '{uuid}' ausente ou não aprovado (include=true) em {manifesto_path}."
            )
        if not pergunta:
            raise ValueError(f"Item {idx} (ref {ref}): campo 'pergunta' vazio.")

        print(f"  [{idx}/{len(itens)}] Ref ({ref}) {autor} [{categoria_risco}] [{uuid[:8]}...]...", flush=True)
        resposta_md, json_obj = consultar_fonte_unica(
            notebook_id=alvo["notebook_id"],
            source_uuid=uuid,
            pergunta=pergunta,
            timeout_sec=args.timeout,
        )

        resultados.append(
            {
                "ref": ref,
                "autor": autor,
                "uuid": uuid,
                "categoria_risco": categoria_risco,
                "afirmacao_relatorio": afirmacao_relatorio,
                "titulo_manifesto": uuids_aprovados[uuid],
                "pergunta": pergunta,
                "resposta": resposta_md,
                "raw": json_obj,
            }
        )

        bloco_item = [
            f"## Ref ({ref}) — {autor}",
            f"- **UUID:** `{uuid}`",
            f"- **Categoria de risco:** `{categoria_risco}`",
            f"- **Fonte no manifesto:** {uuids_aprovados[uuid]}",
        ]
        if afirmacao_relatorio:
            bloco_item.append(f"- **Afirmação no relatório:** {afirmacao_relatorio}")
        bloco_item.extend(
            [
                f"- **Pergunta:** {pergunta}",
                "",
                resposta_md,
                "",
                "---",
                "",
            ]
        )
        md_linhas.extend(bloco_item)

    out_md = pasta_dir / "auditoria_fontes_chave.md"
    out_json = pasta_dir / "auditoria_fontes_chave.json"
    out_md.write_text("\n".join(md_linhas), encoding="utf-8")
    out_json.write_text(json.dumps(resultados, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Auditoria concluída! Salvo em {out_md.name} e {out_json.name}.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
