#!/usr/bin/env python3
"""Lista, audita integridade de texto e classifica fontes das pastas do NotebookLM (V2).

Por que existe:
    Além de impedir contaminação circular (arquivos Word, diretrizes e relatórios
    internos antigos), a versão V2 verifica o volume real de texto ingerido
    (`char_count` via `nlm source content`), bloqueia páginas só-resumo do PubMed,
    PDFs de captura de imagem com pouco texto e duplicatas por título/DOI dentro
    do mesmo caderno, garantindo que o pipeline V2 opere apenas com fontes
    *full-text* íntegras.
"""

from __future__ import annotations

import argparse
import json
import re
import subprocess
import sys
import unicodedata
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
CONFIG_PATH = SCRIPTS_DIR / "config_pastas.json"
EXTRACOES_DIR = BASE_DIR / "extracoes"
TRIAGEM_MD_PATH = BASE_DIR / "01_TriagemDeFontes.md"

DOI_RE = re.compile(r"10\.\d{4,9}/[-._;()/:A-Za-z0-9]+", re.IGNORECASE)


def normalizar_texto(texto: str) -> str:
    """Remove acentos e pontuação leve para comparação robusta de títulos."""
    nfkd = unicodedata.normalize("NFKD", texto or "")
    sem_acento = "".join(c for c in nfkd if not unicodedata.combining(c))
    return re.sub(r"\s+", " ", sem_acento).lower().strip()


def limpar_titulo_comparacao(titulo: str) -> str:
    """Normaliza títulos (ou slugs de URL de PDF) removendo sufixos de repositório."""
    t = normalizar_texto(titulo)
    # Se o título for uma URL de PDF, extrai o último segmento do caminho antes de limpar
    if t.startswith("http"):
        t = t.rstrip("/").split("/")[-1]
    t = re.sub(r"^\(pdf\)\s*", "", t)
    t = re.sub(r"^frontiers\s*\|\s*", "", t)
    t = re.sub(r"\s*[-|]\s*(pmc|pubmed|scientific reports|translational psychiatry|intechopen|nature.*)\s*$", "", t)
    t = re.sub(r"\.pdf$", "", t)
    t = re.sub(r"[^a-z0-9]+", " ", t).strip()
    return t


def extrair_metadados_conteudo(uuid: str) -> tuple[int, str]:
    """Consulta `nlm source content` para medir tamanho real e capturar DOI se houver."""
    cmd = ["nlm", "source", "content", uuid]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        return -1, ""
    try:
        data = json.loads(proc.stdout)
        content = data.get("content", "")
        char_count = int(data.get("char_count", len(content)))
    except (json.JSONDecodeError, ValueError, TypeError):
        content = proc.stdout
        char_count = len(content)

    # Busca DOI nos primeiros/últimos blocos do texto onde editoras costumam imprimi-lo
    amostra = content[:4000] + "\n" + content[-2000:]
    m = DOI_RE.search(amostra)
    doi = m.group(0).rstrip(".,;)") if m else ""
    return char_count, doi.lower()


def classificar_fonte(
    fonte: dict,
    emocao: str,
    char_count: int | None,
    min_chars: int,
) -> tuple[bool, str]:
    """Classifica fonte quanto à elegibilidade científica *full-text* (V2)."""
    titulo_raw = fonte.get("title") or ""
    titulo = normalizar_texto(titulo_raw)
    tipo = normalizar_texto(fonte.get("type") or "")
    url = (fonte.get("url") or "").strip()
    url_low = url.lower()
    status = fonte.get("status")
    emocao_norm = normalizar_texto(emocao)

    if status is not None and status != 2:
        return False, f"Status não indexado (status={status})"

    if tipo in {"text", "note", "pasted_text", "markdown", "generated_text"}:
        return False, f"Tipo interno/nota ({tipo})"

    if re.search(r"\.(docx?|txt|md|rtf)(\b|$)", titulo):
        return False, "Documento autoral/Word (.doc/.docx/.txt/.md)"

    padroes_exclusao = [
        (r"\bv[2-9]\b|\bversao\s*[2-9]\b", "Versionamento interno (v2/v3)"),
        (r"diretriz|apresentacao", "Diretriz/Apresentação interna"),
        (r"relatorio\s*consolidado|relatorio\s*base", "Relatório consolidado antigo"),
    ]
    for regex, motivo in padroes_exclusao:
        if re.search(regex, titulo):
            return False, motivo

    titulo_limpo = re.sub(r"[^a-z0-9\s]", " ", titulo).strip()
    if titulo_limpo == emocao_norm or re.fullmatch(rf"{re.escape(emocao_norm)}(\s+v\d+)?", titulo_limpo):
        return False, "Título coincide com nome da emoção (provável relatório antigo)"

    if emocao_norm == "estresse clinico":
        nomes_estresse = {"burnout", "trauma vicario", "fadiga da compaixao", "estresse traumatico secundario", "estresse clinico"}
        if titulo_limpo in nomes_estresse:
            return False, "Título curto de condição (provável relatório antigo)"

    if not url and tipo in {"", "unknown"}:
        return False, "Sem URL e tipo indefinido (verificar manualmente)"

    # Regras V2 de qualidade full-text
    if "pubmed.ncbi.nlm.nih.gov" in url_low:
        return False, "PubMed apenas resumo (buscar full-text PMC/OA)"

    if "screencapture" in titulo:
        return False, f"PDF de captura de tela/imagem (chars={char_count if char_count is not None else '?'})"

    if char_count is not None and char_count >= 0 and char_count < min_chars:
        return False, f"Texto insuficiente / só-resumo ou bloqueado (chars={char_count} < {min_chars})"

    if char_count == -1:
        return False, "Falha ao ler conteúdo via nlm source content"

    return True, "Artigo científico full-text elegível"


def buscar_fontes_notebook(notebook_id: str) -> list[dict]:
    """Executa `nlm source list --json` para obter as fontes diretamente da CLI."""
    cmd = ["nlm", "source", "list", notebook_id, "--json"]
    proc = subprocess.run(cmd, capture_output=True, text=True, check=False)
    if proc.returncode != 0:
        raise RuntimeError(f"Falha ao listar {notebook_id}: {proc.stderr.strip() or proc.stdout.strip()}")
    return json.loads(proc.stdout)


def processar_pasta(pasta: dict, min_chars: int, skip_content: bool, agora: str) -> tuple[dict, str, str]:
    """Audita uma pasta e devolve manifesto, linha resumo e bloco markdown."""
    slug = pasta["slug"]
    emocao = pasta["emocao"]
    notebook_id = pasta["notebook_id"]

    fontes = buscar_fontes_notebook(notebook_id)
    itens_brutos: list[dict] = []

    for f_idx, fonte in enumerate(fontes, start=1):
        uid = fonte.get("id") or ""
        char_count: int | None = None
        doi = ""
        if not skip_content and uid:
            char_count, doi = extrair_metadados_conteudo(uid)

        # Também tenta capturar DOI da própria URL caso não tenha vindo do texto
        if not doi and fonte.get("url"):
            m_url = DOI_RE.search(fonte["url"])
            if m_url:
                doi = m_url.group(0).rstrip(".,;)").lower()

        incluir, motivo = classificar_fonte(fonte, emocao, char_count, min_chars)
        itens_brutos.append(
            {
                "index": f_idx,
                "id": uid,
                "title": fonte.get("title") or "",
                "type": fonte.get("type") or "",
                "url": fonte.get("url") or "",
                "status": fonte.get("status"),
                "char_count": char_count,
                "doi": doi,
                "include": incluir,
                "motivo": motivo,
            }
        )

    # Deduplicação dentro do mesmo caderno: prioriza maior char_count entre fontes elegíveis
    vistos_doi: dict[str, dict] = {}
    vistos_titulo: dict[str, dict] = {}
    for item in sorted(itens_brutos, key=lambda x: (not x["include"], -(x["char_count"] or 0), x["index"])):
        if not item["include"]:
            continue
        doi = item["doi"]
        t_norm = limpar_titulo_comparacao(item["title"])
        if doi and doi in vistos_doi:
            orig = vistos_doi[doi]
            item["include"] = False
            item["motivo"] = f"Duplicata por DOI da fonte #{orig['index']} ({doi})"
            continue
        if len(t_norm) >= 20:
            # Verifica igualdade ou contenção forte (ex.: título exato contido em nome de arquivo URL)
            dup_tit = next(
                (orig for k, orig in vistos_titulo.items() if t_norm == k or (len(k) >= 25 and (k in t_norm or t_norm in k))),
                None,
            )
            if dup_tit is not None:
                item["include"] = False
                item["motivo"] = f"Duplicata por título da fonte #{dup_tit['index']}"
                continue
        if doi:
            vistos_doi[doi] = item
        if len(t_norm) >= 20:
            vistos_titulo[t_norm] = item

    inc_count = sum(1 for i in itens_brutos if i["include"])
    exc_count = len(itens_brutos) - inc_count

    pasta_dir = EXTRACOES_DIR / slug
    pasta_dir.mkdir(parents=True, exist_ok=True)
    manifesto_payload = {
        "slug": slug,
        "emocao": emocao,
        "grupo": pasta["grupo"],
        "notebook_id": notebook_id,
        "notebook_title": pasta["notebook_title"],
        "versao_pipeline": "V2",
        "min_chars_fulltext": min_chars,
        "atualizado_em": agora,
        "total_fontes": len(itens_brutos),
        "incluidas": inc_count,
        "excluidas": exc_count,
        "fontes": itens_brutos,
    }
    (pasta_dir / "fontes_manifesto.json").write_text(
        json.dumps(manifesto_payload, ensure_ascii=False, indent=2) + "\n",
        encoding="utf-8",
    )

    linhas_tabela = [
        f"### {emocao} ({slug}) — `{pasta['notebook_title']}`",
        "",
        f"- **Notebook ID:** `{notebook_id}`",
        f"- **Manifesto JSON:** `extracoes/{slug}/fontes_manifesto.json`",
        f"- **Resumo:** {len(itens_brutos)} totais | **{inc_count} incluídas (full-text)** | {exc_count} excluídas",
        "",
        "| # | Decisão | Chars | Motivo | Tipo | Título | UUID |",
        "| :-: | :--- | --: | :--- | :--- | :--- | :--- |",
    ]
    for item in itens_brutos:
        decisao_label = "INCLUIR" if item["include"] else "**EXCLUIR**"
        chars_str = str(item["char_count"]) if item["char_count"] is not None else "-"
        titulo_esc = (item["title"] or "(sem título)").replace("|", "\\|").replace("\n", " ")
        motivo_esc = item["motivo"].replace("|", "\\|")
        url_md = f" ([link]({item['url']}))" if item["url"] else ""
        linhas_tabela.append(
            f"| {item['index']} | {decisao_label} | {chars_str} | {motivo_esc} | `{item['type']}` | {titulo_esc}{url_md} | `{item['id']}` |"
        )

    resumo_linha = (
        f"| {pasta['grupo']} | {emocao} | {len(itens_brutos)} | {inc_count} | {exc_count} | `extracoes/{slug}/fontes_manifesto.json` |"
    )
    return manifesto_payload, resumo_linha, "\n".join(linhas_tabela)


def main() -> int:
    parser = argparse.ArgumentParser(description="Lista e audita integridade full-text das fontes no NotebookLM (V2).")
    parser.add_argument("--slug", default=None, help="Opcional: audita apenas 1 emoção (ex.: Rejeicao)")
    parser.add_argument("--min-chars", type=int, default=8000, help="Mínimo de caracteres para considerar full-text (padrão: 8000)")
    parser.add_argument("--fast", action="store_true", help="Não consulta `nlm source content` (pula checagem de char_count e DOI no texto)")
    args = parser.parse_args()

    if not CONFIG_PATH.exists():
        print(f"Erro: configuração não encontrada em {CONFIG_PATH}", file=sys.stderr)
        return 1

    pastas = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    if args.slug:
        pastas = [p for p in pastas if p["slug"].lower() == args.slug.lower()]
        if not pastas:
            print(f"Erro: slug '{args.slug}' não encontrado em config_pastas.json.", file=sys.stderr)
            return 1

    EXTRACOES_DIR.mkdir(parents=True, exist_ok=True)
    agora = datetime.now().strftime("%d/%m/%Y %H:%M")

    resumo_linhas: list[str] = []
    detalhes_blocos: list[str] = []
    total_geral = 0
    total_incluidas = 0
    total_excluidas = 0

    for idx, pasta in enumerate(pastas, start=1):
        print(f"[{idx}/{len(pastas)}] Auditando {pasta['emocao']} ({pasta['notebook_id']})...", flush=True)
        manifesto, resumo_linha, bloco_md = processar_pasta(pasta, args.min_chars, args.fast, agora)
        total_geral += manifesto["total_fontes"]
        total_incluidas += manifesto["incluidas"]
        total_excluidas += manifesto["excluidas"]
        resumo_linhas.append(f"| {idx} {resumo_linha}")
        detalhes_blocos.append(bloco_md)
        print(
            f"  -> Total: {manifesto['total_fontes']} | Incluir: {manifesto['incluidas']} | Excluir: {manifesto['excluidas']}"
        )

    if args.slug:
        out_single = EXTRACOES_DIR / pastas[0]["slug"] / "triagem_v2.md"
        out_single.write_text("\n".join(detalhes_blocos) + "\n", encoding="utf-8")
        print(f"Triagem V2 da emoção salva em: {out_single}")
        return 0

    md_conteudo = [
        "---",
        "tipo: registro",
        "bloco: Arquivo",
        'resumo: "Triagem V2 de fontes full-text das 15 pastas do NotebookLM (removendo só-resumo PubMed, PDFs-imagem e duplicatas)."',
        f"revisado: {agora}",
        "tags:",
        "  - arquivo",
        "  - triagem",
        "  - notebooklm",
        "  - fontes",
        "---",
        "",
        "# Triagem de Fontes Científicas V2 — 15 Pastas do NotebookLM",
        "",
        "Este documento consolida a triagem V2 das fontes encontradas nas 15 pastas científicas do NotebookLM, aplicando filtros automáticos de texto completo (`char_count >= " + str(args.min_chars) + "`), bloqueio de páginas só-resumo (`pubmed.ncbi.nlm.nih.gov`), bloqueio de capturas de tela e deduplicação por título/DOI. Mapa: [[99.2.00_mapa]].",
        "",
        f"> [!IMPORTANT] Validação humana obrigatória (Saneamento V2)",
        f"> Total varrido: **{total_geral} fontes** | Elegíveis full-text (`INCLUIR`): **{total_incluidas}** | Sinalizadas para exclusão/substituição (`EXCLUIR`): **{total_excluidas}**.",
        "> Use `buscar_fulltext_e_recentes.py <SLUG>` para localizar versões Open Access (PMC) das fontes excluídas por só-resumo e sugerir estudos recentes (2022–2026).",
        "",
        "## 1. Resumo por Pasta",
        "",
        "| # | Grupo | Emoção / Bloco | Total | Incluir | Excluir | Manifesto |",
        "| :-: | :--- | :--- | :-: | :-: | :-: | :--- |",
        *resumo_linhas,
        "",
        "## 2. Inventário Detalhado por Pasta",
        "",
        "\n\n".join(detalhes_blocos),
        "",
    ]
    TRIAGEM_MD_PATH.write_text("\n".join(md_conteudo), encoding="utf-8")
    print(f"Concluído! Total: {total_geral} | Incluir: {total_incluidas} | Excluir: {total_excluidas}")
    print(f"Relatório salvo em: {TRIAGEM_MD_PATH}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
