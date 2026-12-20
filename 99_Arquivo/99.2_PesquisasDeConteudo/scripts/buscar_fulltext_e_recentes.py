#!/usr/bin/env python3
"""Busca versões Open Access (PMC) para fontes excluídas e artigos recentes (2022-2026).

Por que existe:
    Opera 100% via API REST aberta do Europe PMC (0 tokens de LLM) para cumprir
    duas tarefas de curadoria antes da extração V2 no NotebookLM:
    (1) Resgatar links de texto completo (PMCID) para fontes marcadas em
        `fontes_manifesto.json` como só-resumo do PubMed ou PDF de captura;
    (2) Sugerir revisões recentes, meta-análises e ensaios empíricos (2022-2026)
        com texto completo disponível gratuitamente para atualização do caderno.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SCRIPTS_DIR = Path(__file__).resolve().parent
CONFIG_PATH = SCRIPTS_DIR / "config_pastas.json"
EXTRACOES_DIR = BASE_DIR / "extracoes"

EUROPE_PMC_URL = "https://www.ebi.ac.uk/europepmc/webservices/rest/search"

# Consultas-base em inglês exigindo o construto emocional no Título ou Resumo (evita falsos positivos no corpo do texto)
QUERIES_PADRAO: dict[str, str] = {
    "Medo": '((TITLE:"fear conditioning" OR ABSTRACT:"fear conditioning" OR TITLE:"fear extinction" OR ABSTRACT:"fear extinction" OR TITLE:"fear generalization" OR ABSTRACT:"fear generalization")) AND ("heart rate variability" OR "HPA axis" OR "allostatic load" OR "amygdala" OR "inflammation")',
    # Foca em transtornos de ansiedade / ansiedade generalizada para evitar timeout por excesso de hits genéricos de "anxiety" no Europe PMC
    "Ansiedade": '((TITLE:"anxiety disorder" OR TITLE:"generalized anxiety" OR ABSTRACT:"generalized anxiety")) AND ("allostatic load" OR "heart rate variability" OR "HPA axis" OR "cortisol" OR "neurocircuitry" OR "amygdala" OR "prefrontal")',
    "Rejeicao": '((TITLE:"social rejection" OR ABSTRACT:"social rejection" OR TITLE:"rejection sensitivity" OR ABSTRACT:"rejection sensitivity" OR TITLE:"social exclusion" OR ABSTRACT:"social exclusion" OR TITLE:"ostracism" OR ABSTRACT:"ostracism")) AND ("allostatic" OR "cortisol" OR "HPA axis" OR "heart rate variability" OR "fMRI" OR "inflammation" OR "emotion regulation")',
    # Foco em apego inseguro/ansioso, negligência emocional e medo de abandono em humanos (evita enxurrada de modelos animais via maternal separation)
    "Abandono": '((TITLE:"attachment anxiety" OR ABSTRACT:"attachment anxiety" OR TITLE:"fear of abandonment" OR ABSTRACT:"fear of abandonment" OR TITLE:"childhood emotional neglect" OR ABSTRACT:"childhood emotional neglect" OR TITLE:"attachment insecurity" OR ABSTRACT:"attachment insecurity" OR TITLE:"adult attachment" OR ABSTRACT:"adult attachment")) AND ("HPA axis" OR "cortisol" OR "allostatic load" OR "amygdala" OR "autonomic" OR "heart rate variability" OR "emotion regulation") NOT (TITLE:"mice" OR TITLE:"rats" OR TITLE:"rodent")',
    "Culpa": '((TITLE:"guilt" OR ABSTRACT:"guilt" OR TITLE:"moral injury" OR ABSTRACT:"moral injury")) AND ("neurobiology" OR "fMRI" OR "cortisol" OR "autonomic" OR "inflammation" OR "emotion regulation")',
    "Vergonha": '((TITLE:"shame" OR ABSTRACT:"shame" OR TITLE:"self-conscious emotion")) AND ("cortisol" OR "HPA axis" OR "proinflammatory" OR "autonomic" OR "fMRI" OR "allostatic")',
    # Foco em humilhação humana e ameaça socioavaliativa (evita modelos animais de social defeat em roedores)
    "Humilhacao": '((TITLE:"humiliation" OR ABSTRACT:"humiliation" OR TITLE:"social-evaluative threat" OR ABSTRACT:"social-evaluative threat" OR TITLE:"public humiliation" OR ABSTRACT:"public humiliation" OR TITLE:"social shaming" OR ABSTRACT:"social defeat in humans")) AND ("cortisol" OR "HPA axis" OR "autonomic" OR "fMRI" OR "inflammation" OR "allostatic" OR "emotion regulation") NOT (TITLE:"mice" OR TITLE:"rats" OR TITLE:"rodent" OR TITLE:"murine" OR ABSTRACT:"mice" OR ABSTRACT:"rats")',
    "Injustica": '((TITLE:"perceived injustice" OR ABSTRACT:"perceived injustice" OR TITLE:"unfairness" OR ABSTRACT:"unfairness")) AND ("cortisol" OR "allostatic load" OR "inflammation" OR "heart rate variability" OR "pain")',
    "Luto": '((TITLE:"bereavement" OR ABSTRACT:"bereavement" OR TITLE:"prolonged grief" OR ABSTRACT:"prolonged grief")) AND ("cortisol" OR "heart rate variability" OR "inflammation" OR "allostatic load" OR "neurobiology")',
    "Tristeza": '((TITLE:"sadness" OR ABSTRACT:"sadness" OR TITLE:"sad mood")) AND ("heart rate variability" OR "autonomic" OR "fMRI" OR "cortisol" OR "inflammation" OR "emotion regulation")',
    "Solidao": '((TITLE:"loneliness" OR ABSTRACT:"loneliness" OR TITLE:"perceived social isolation" OR ABSTRACT:"perceived social isolation")) AND ("allostatic load" OR "cortisol" OR "inflammation" OR "heart rate variability" OR "neurobiology")',
    "Raiva": '((TITLE:"anger" OR ABSTRACT:"anger" OR TITLE:"hostility" OR ABSTRACT:"anger regulation")) AND ("heart rate variability" OR "cortisol" OR "allostatic load" OR "inflammation" OR "amygdala" OR "prefrontal")',
    "Traicao": '((TITLE:"betrayal" OR ABSTRACT:"betrayal" OR TITLE:"infidelity" OR ABSTRACT:"trust violation")) AND ("stress" OR "cortisol" OR "autonomic" OR "fMRI" OR "PTSD")',
    "Burnout": '((TITLE:"burnout" OR ABSTRACT:"burnout")) AND ("allostatic load" OR "HPA axis" OR "cortisol" OR "heart rate variability" OR "inflammation")',
    "EstresseClinico": '((TITLE:"compassion fatigue" OR ABSTRACT:"compassion fatigue" OR TITLE:"secondary traumatic stress" OR ABSTRACT:"secondary traumatic stress" OR TITLE:"vicarious trauma" OR ABSTRACT:"vicarious trauma" OR (TITLE:"healthcare workers" AND TITLE:"burnout"))) AND ("cortisol" OR "allostatic" OR "heart rate variability" OR "neurobiology")',
}


def consultar_europe_pmc(query: str, page_size: int = 10, sort: str = "CITED desc") -> list[dict]:
    """Executa busca GET na API pública do Europe PMC."""
    params = {
        "query": query,
        "format": "json",
        "resultType": "core",
        "pageSize": str(page_size),
    }
    if sort:
        params["sort"] = sort
    url = f"{EUROPE_PMC_URL}?{urllib.parse.urlencode(params)}"
    req = urllib.request.Request(url, headers={"User-Agent": "HomeostaticaCuradoria/2.0"})
    # Timeout estendido para 45s porque consultas ordenadas por citação com resultType=core demoram mais no servidor do Europe PMC
    with urllib.request.urlopen(req, timeout=45) as resp:
        payload = json.loads(resp.read().decode("utf-8"))
    return payload.get("resultList", {}).get("result", [])


def limpar_titulo_busca(titulo: str) -> str:
    """Remove prefixos/sufixos de repositório para buscar pelo título exato."""
    t = re.sub(r"^https?://\S+$", "", titulo).strip()
    t = re.sub(r"^\(PDF\)\s*", "", t, flags=re.IGNORECASE)
    t = re.sub(r"\s*[-|]\s*(PMC|PubMed|Scientific Reports|Translational Psychiatry|IntechOpen|Frontiers.*)\s*$", "", t, flags=re.IGNORECASE)
    t = re.sub(r"\.pdf$", "", t, flags=re.IGNORECASE)
    t = t.replace("screencapture-journals-sagepub-doi-epub-", "").strip()
    return t


def buscar_resgate_item(item: dict) -> dict | None:
    """Tenta localizar versão PMC/Open Access para item excluído por só-resumo/PDF-imagem."""
    url = item.get("url") or ""
    doi = item.get("doi") or ""
    titulo = limpar_titulo_busca(item.get("title") or "")

    # Caso especial: URL do PubMed traz o PMID direto
    m_pmid = re.search(r"pubmed\.ncbi\.nlm\.nih\.gov/(\d+)", url)
    queries = []
    if m_pmid:
        queries.append(f"EXT_ID:{m_pmid.group(1)} AND SRC:MED")
    if doi:
        queries.append(f'DOI:"{doi}"')
    if len(titulo) >= 20 and "screencapture" not in (item.get("title") or "").lower():
        queries.append(f'TITLE:"{titulo}"')
    # Fallback para DOI embutido no nome do arquivo screencapture
    m_sage = re.search(r"10-1177-([0-9]+)", item.get("title") or "")
    if m_sage:
        queries.append(f'DOI:"10.1177/{m_sage.group(1)}"')

    for q in queries:
        try:
            resultados = consultar_europe_pmc(q, page_size=3, sort="")
        except Exception:
            continue
        if resultados:
            r = resultados[0]
            pmcid = r.get("pmcid") or ""
            is_oa = r.get("isOpenAccess") == "Y"
            # Busca URL de PDF ou texto completo se houver
            ft_urls = []
            for ft in r.get("fullTextUrlList", {}).get("fullTextUrl", []):
                if ft.get("availabilityCode") == "OA" or "europepmc" in (ft.get("url") or ""):
                    ft_urls.append(ft.get("url"))
            return {
                "title": r.get("title", ""),
                "authors": r.get("authorString", ""),
                "journal": r.get("journalTitle", ""),
                "year": r.get("pubYear", ""),
                "doi": r.get("doi", ""),
                "pmcid": pmcid,
                "is_oa": is_oa,
                "pmc_url": f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/" if pmcid else "",
                "ft_urls": ft_urls[:3],
            }
    return None


def main() -> int:
    parser = argparse.ArgumentParser(description="Busca versões full-text OA e artigos recentes (2022-2026) via Europe PMC.")
    parser.add_argument("slug", help="Slug da emoção conforme config_pastas.json (ex.: Rejeicao)")
    parser.add_argument("--ano-inicio", type=int, default=2022, help="Ano inicial para busca de artigos recentes (padrão: 2022)")
    parser.add_argument("--ano-fim", type=int, default=2026, help="Ano final para busca de artigos recentes (padrão: 2026)")
    parser.add_argument("--max-novos", type=int, default=12, help="Quantidade máxima de artigos novos sugeridos (padrão: 12)")
    parser.add_argument("--query", default=None, help="Opcional: sobrescrever query temática em inglês")
    args = parser.parse_args()

    pastas = json.loads(CONFIG_PATH.read_text(encoding="utf-8"))
    alvo = next((p for p in pastas if p["slug"].lower() == args.slug.lower()), None)
    if not alvo:
        print(f"Erro: slug '{args.slug}' não encontrado.", file=sys.stderr)
        return 1

    slug = alvo["slug"]
    pasta_dir = EXTRACOES_DIR / slug
    manifesto_path = pasta_dir / "fontes_manifesto.json"
    if not manifesto_path.exists():
        print(f"Erro: {manifesto_path} não encontrado. Rode listar_fontes.py --slug {slug} primeiro.", file=sys.stderr)
        return 1

    manifesto = json.loads(manifesto_path.read_text(encoding="utf-8"))
    existentes_doi = {f.get("doi", "").lower() for f in manifesto.get("fontes", []) if f.get("doi")}
    existentes_tit = {limpar_titulo_busca(f.get("title", "")).lower() for f in manifesto.get("fontes", [])}

    # Parte A: Resgate de fontes excluídas por só-resumo / imagem / baixo char_count
    excluidas_resgataveis = [
        f for f in manifesto.get("fontes", [])
        if not f.get("include")
        and any(k in (f.get("motivo") or "") for k in ("PubMed apenas resumo", "Texto insuficiente", "PDF de captura"))
    ]

    linhas = [
        "---",
        "tipo: curadoria_v2",
        f"emocao: {alvo['emocao']}",
        f"slug: {slug}",
        f"gerado_em: {datetime.now().strftime('%d/%m/%Y %H:%M')}",
        "---",
        "",
        f"# Curadoria V2 — {alvo['emocao']} (`{slug}`)",
        "",
        f"- **Fontes já elegíveis (full-text) no caderno:** {manifesto.get('incluidas', 0)}",
        f"- **Fontes excluídas por falta de texto completo:** {len(excluidas_resgataveis)}",
        "",
        "## 1. Resgate de Texto Completo (para fontes atuais só-resumo ou PDF-imagem)",
        "",
    ]

    if not excluidas_resgataveis:
        linhas.append("Nenhuma fonte excluída por falta de texto completo nesta pasta.")
    else:
        for item in excluidas_resgataveis:
            res = buscar_resgate_item(item)
            linhas.append(f"### Fonte #{item['index']} — `{item['title'][:90]}`")
            linhas.append(f"- **Motivo atual da exclusão:** {item['motivo']}")
            if not res:
                linhas.append("- **Status Europe PMC:** Não localizado automaticamente (recomendado remover do caderno).")
            elif res["pmc_url"]:
                linhas.append(f"- **Full-Text Open Access ENCONTRADO (PMC):** {res['pmc_url']}")
                linhas.append(f"- **Dados:** {res['authors']} ({res['year']}). *{res['journal']}*. DOI: `{res['doi']}`")
            else:
                linhas.append(f"- **Status Open Access:** Fechado / sem PMCID público (`isOpenAccess={res['is_oa']}`). DOI: `{res['doi']}` (se não tiver o PDF nativo, remover do caderno).")
                if res["ft_urls"]:
                    linhas.append(f"- **Links alternativos:** {', '.join(res['ft_urls'])}")
            linhas.append("")

    # Parte B: Busca de estudos recentes (2022-2026) Open Access com texto completo (HAS_FT:Y & OPEN_ACCESS:y)
    base_q = args.query or QUERIES_PADRAO.get(slug, f'"{alvo["emocao"]}" AND ("allostatic" OR "cortisol" OR "heart rate variability")')
    query_recentes = f"({base_q}) AND OPEN_ACCESS:y AND IN_PMC:y AND PUB_YEAR:[{args.ano_inicio} TO {args.ano_fim}]"

    linhas.extend([
        f"## 2. Sugestões de Artigos Recentes Full-Text Open Access ({args.ano_inicio}–{args.ano_fim})",
        "",
        f"- **Query Europe PMC:** `{query_recentes}`",
        "",
    ])

    try:
        candidatos = consultar_europe_pmc(query_recentes, page_size=args.max_novos * 2, sort="CITED desc")
    except Exception as exc:
        candidatos = []
        linhas.append(f"Erro ao consultar Europe PMC: `{exc}`")

    adicionados = 0
    for r in candidatos:
        if adicionados >= args.max_novos:
            break
        doi = (r.get("doi") or "").lower()
        tit_clean = limpar_titulo_busca(r.get("title") or "").lower()
        if (doi and doi in existentes_doi) or (tit_clean and tit_clean in existentes_tit):
            continue
        pmcid = r.get("pmcid") or ""
        if not pmcid:
            continue
        adicionados += 1
        pmc_url = f"https://pmc.ncbi.nlm.nih.gov/articles/{pmcid}/"
        citacoes = r.get("citedByCount", 0)
        pub_types = ", ".join(r.get("pubTypeList", {}).get("pubType", [])[:3])
        abstract = re.sub(r"<[^>]+>", "", r.get("abstractText") or "").strip()
        abstract_curto = (abstract[:320] + "...") if len(abstract) > 320 else abstract

        linhas.extend([
            f"### {adicionados}. {r.get('title', '').strip()}",
            f"- **Link PMC (para subir no NotebookLM):** {pmc_url}",
            f"- **Autores / Periódico / Ano:** {r.get('authorString', '')} | *{r.get('journalTitle', '')}* ({r.get('pubYear', '')}) | DOI: `{doi}`",
            f"- **Tipo / Citações:** {pub_types or 'Journal Article'} | Citações: `{citacoes}`",
            f"- **Resumo:** {abstract_curto or 'Sem resumo.'}",
            "",
        ])

    out_path = pasta_dir / "sugestoes_curadoria_v2.md"
    out_path.write_text("\n".join(linhas), encoding="utf-8")
    print(f"Curadoria V2 gerada em: {out_path} ({len(excluidas_resgataveis)} resgates avaliados | {adicionados} novos estudos sugeridos)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
