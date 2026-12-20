"""Consistencia do catalogo de referencias cientificas, da tabela e das palavras."""

import re
import unicodedata
from pathlib import Path

from notas import PALAVRA

CATEGORIAS = ["meta", "sistematica", "ensaio", "coorte", "transversal", "narrativa", "preclinico"]
COLUNAS = ["Meta-análises", "Revisões Sistemáticas", "Ensaios / Lab / fMRI",
           "Coortes Longitudinais", "Transversais", "Revisões Narrativas / Conceituais",
           "Pré-clínicos / Animal"]
TAG = re.compile(r"\*\((.*?)\)\.\*")
DOI = re.compile(r"10\.\d{4,9}/[^\s,;\]\)]+")
# Padrao Vancouver entre parenteses usado nos artigos (1) ou (1, 2) ou (1-3)
CITACAO = re.compile(r"\((\d+(?:\s*[,;\-–]\s*\d+)*)\)")

TAG_KW = (r"task|experiment|laborator|induction|manipulation|psychophysiolog|stress challenge|"
          r"stress-challenge|startle|within-subject|randomi[sz]ed|\btrial\b|\brct\b|crossover|"
          r"functional magnetic|\bfmri\b")
LEAD = (r"narrative|perspective|theoretical|conceptual|commentary|opinion|literature review|"
        r"literature synthesis|targeted|book chapter|overview|integrative|mini review|"
        r"state-of-the-art|essay|research bulletin|selective narrative|focused|consensus committee|"
        r"editorial|clinical case")


def _head(rotulo, nw=14):
    t = (rotulo or "").lower().replace("non-systematic", "nonsystematic")
    t = t.replace("non-experimental", "observational")
    p = t.find("(")
    h = t[:p] if p > 0 else t
    w = re.findall(r"[\w\-/_]+", h)
    if len(w) < 4 and p > 0:
        w = re.findall(r"[\w\-/_]+", t)
    return " ".join(w[:nw])


def classificar(rotulo):
    h = re.sub(r"^nonsystematic\s+", "", _head(rotulo))
    if re.search(r"scoping review", h):
        return "narrativa" if "narrative" in h else "sistematica"
    if re.search(r"^(" + LEAD + r")", h):
        return "narrativa"
    if re.match(r"^qualitative (review|synthesis|narrative)", h):
        return "narrativa"
    if "preferred reporting items" in h:
        return "sistematica"
    if re.search(r"meta-?analy|mega-?analy|pooled analy|umbrella|individual participant data|\bipd\b|activation likelihood|\bale\b", h):
        return "meta"
    if re.search(r"systematic review|systematic literature|systematic bibliographic|prisma|meta-ethnograph|structured literature review", h):
        return "sistematica"
    if re.search(r"preclinical|animal model|animal stud|\brats?\b|\bmice\b|murine|rodent|nonhuman|non-human|in vivo", h):
        return "preclinico"
    if re.match(r"^(population-based prospective cohort|prospective (longitudinal )?cohort|longitudinal cohort|birth cohort)", h):
        return "coorte"
    if re.search(r"cross-sectional|cross sectional", h):
        if "resting-state" in h or "baseline data" in h:
            return "transversal"
        return "ensaio" if re.search(TAG_KW, h) else "transversal"
    if re.search(r"prospective cohort|cohort study|birth cohort|longitudinal cohort|population-based cohort", h):
        return "coorte"
    if re.search(r"experiment|randomi[sz]ed|\btrial\b|\brct\b|crossover|within-subject|laborator|\bfmri\b|functional magnetic|neuroimaging|\beeg\b|ieeg|\btsst\b|stress challenge|induction|manipulation|\btask\b|startle", h):
        return "ensaio"
    if re.search(r"prospective|longitudinal|cohort|follow-up|two-time|two-wave|\bwaves?\b|daily-diary", h):
        return "coorte"
    if re.search(r"review|overview|synthesis|model|chapter|guideline|concept", h):
        return "narrativa"
    if re.search(r"qualitative", h):
        return "transversal"
    if re.search(r"survey|case-control|case control|mendelian|two-sample|\bgwas\b|polygenic|psychometric", h):
        return "transversal"
    return "narrativa"


def _norm(s):
    s = unicodedata.normalize("NFKD", s)
    s = "".join(c for c in s if not unicodedata.combining(c)).lower()
    return re.sub(r"[^a-z0-9]+", " ", s).strip()


def _texto(s):
    s = re.sub(r"\[\[[^\]]+\]\]", "[[link]]", s)
    return _norm(s)


def _secoes(txt):
    saida = {}
    for num in range(1, 16):
        # Delimita ate o proximo cabecalho ## N+1. ou proximo ## / fim do arquivo (cobre secao 15)
        m = re.search(
            r"^## %d\. .*?$(.*?)(?=^## %d\. |^## |\Z)" % (num, num + 1),
            txt,
            flags=re.M | re.S,
        )
        if m:
            saida[num] = m.group(1)
    return saida


def _refs(corpo):
    return [(int(n), t) for n, t in re.findall(r"^(\d+)\. (.+)$", corpo, flags=re.M)]


def _tabela(txt):
    linhas = txt.splitlines()
    ini = next((n for n, l in enumerate(linhas)
                if re.match(r"^\|\s*Grupo\s*\|", l) and "Emoção" in l), None)
    if ini is None:
        return None
    fim = ini + 2
    while fim < len(linhas) and linhas[fim].startswith("|"):
        fim += 1
    saida = []
    for l in linhas[ini + 2:fim]:
        c = [x.strip().replace("\x01", "\\|") for x in l.replace("\\|", "\x01").split("|")]
        saida.append(c)
    return saida


def _numeros(c):
    vals = []
    for x in c[5:12]:
        vals.append(int(x) if x.isdigit() else None)
    return vals


def _contar_palavras(caminho):
    txt = caminho.read_text(encoding="utf-8")
    i = txt.find("## 0.")
    m = re.search(r"^## 8\.", txt, flags=re.M)
    if i < 0 or not m:
        return None
    return len(PALAVRA.findall(txt[i:m.start()]))


def verificar(notas, idx, regras, raiz):
    achados = []
    blocos = []
    cfg = regras["referencias"]
    caminho_a = raiz / cfg["catalogo_pt"]
    caminho_b = raiz / cfg["catalogo_en"]
    rel_a = cfg["catalogo_pt"]
    rel_b = cfg["catalogo_en"]
    if not caminho_a.exists():
        achados.append(("ALTO", "CATALOGO_AUSENTE", rel_a, 0, "catalogo PT nao encontrado"))
        return achados, blocos
    if not caminho_b.exists():
        achados.append(("ALTO", "CATALOGO_AUSENTE", rel_b, 0, "catalogo EN nao encontrado"))
        return achados, blocos
    txt_a = caminho_a.read_text(encoding="utf-8")
    txt_b = caminho_b.read_text(encoding="utf-8")
    sec_a = _secoes(txt_a)
    sec_b = _secoes(txt_b)
    tab_a = _tabela(txt_a)
    tab_b = _tabela(txt_b)

    if tab_a is None or tab_b is None:
        achados.append(("ALTO", "TABELA_AUSENTE", rel_a, 0, "cabecalho nao encontrado"))
        return achados, blocos

    linhas_a = [l for l in tab_a if l[1] != "Total"]
    linhas_b = [l for l in tab_b if l[1] != "Total"]
    total_a = next((l for l in tab_a if l[1] == "Total"), None)
    total_b = next((l for l in tab_b if l[1] == "Total"), None)

    if len(linhas_a) != 15 or len(linhas_b) != 15:
        achados.append(("ALTO", "LINHAS_TABELA", rel_a, 0,
                        "PT %d, EN %d" % (len(linhas_a), len(linhas_b))))

    soma = [0] * 7
    palavras_soma = 0
    palavras_soma_en = 0
    for num in range(1, 16):
        if num not in sec_a or num not in sec_b:
            achados.append(("ALTO", "SECAO_AUSENTE", rel_a, 0, "secao %d" % num))
            continue
        ra = _refs(sec_a[num])
        rb = _refs(sec_b[num])

        if [n for n, _ in ra] != list(range(1, len(ra) + 1)):
            achados.append(("ALTO", "NUMERACAO", rel_a, 0, "secao %d" % num))
        if len(ra) != len(rb):
            achados.append(("ALTO", "CATALOGOS_DIVERGEM", rel_a, 0,
                            "secao %d: PT %d, EN %d" % (num, len(ra), len(rb))))
        else:
            for (na, ta), (nb, tb) in zip(ra, rb):
                if ta != tb and _texto(ta) != _texto(tb):
                    achados.append(("ALTO", "CATALOGOS_DIVERGEM", rel_a, 0,
                                    "secao %d ref %d" % (num, na)))

        contagem = dict.fromkeys(CATEGORIAS, 0)
        dois = set()
        for n, texto in ra:
            achado = TAG.search(texto)
            if not achado:
                achados.append(("MEDIO", "SEM_TAG", rel_a, 0, "secao %d ref %d" % (num, n)))
                continue
            rotulo = achado.group(1).split("|")[0].strip()
            cat = classificar(rotulo)
            if cat not in CATEGORIAS:
                achados.append(("MEDIO", "TAG_DESCONHECIDA", rel_a, 0,
                                "secao %d ref %d" % (num, n)))
                continue
            contagem[cat] += 1
            d = DOI.search(texto)
            if d:
                chave = d.group(0).rstrip(".").lower()
                if chave in dois:
                    achados.append(("MEDIO", "DOI_DUPLICADO", rel_a, 0,
                                    "secao %d ref %d" % (num, n)))
                dois.add(chave)

        linha = linhas_a[num - 1] if num - 1 < len(linhas_a) else None
        if linha is None:
            achados.append(("ALTO", "LINHA_AUSENTE", rel_a, 0, "secao %d" % num))
            continue
        total = int(linha[4]) if linha[4].isdigit() else None
        vals = _numeros(linha)
        if total != len(ra):
            achados.append(("ALTO", "TOTAL_ESTUDOS", rel_a, 0,
                            "secao %d tabela %s refs %d" % (num, total, len(ra))))
        esperado = [contagem[c] for c in CATEGORIAS]
        if vals != esperado:
            achados.append(("ALTO", "TIPOS", rel_a, 0,
                            "secao %d tabela %s tags %s" % (num, vals, esperado)))
        if total is not None and None not in vals and total != sum(vals):
            achados.append(("ALTO", "SOMA_TIPOS", rel_a, 0, "secao %d" % num))
        for k, v in enumerate(vals):
            soma[k] += v or 0
        palavras_soma += int(linha[3]) if linha[3].isdigit() else 0
        # linha EN correspondente
        lb = linhas_b[num - 1] if num - 1 < len(linhas_b) else None
        if lb is None:
            achados.append(("ALTO", "LINHA_AUSENTE", rel_b, 0, "secao %d" % num))
        else:
            if int(lb[4]) != int(linha[4]) or _numeros(lb) != vals:
                achados.append(("ALTO", "TABELAS_DIVERGEM", rel_b, 0, "secao %d" % num))

        # prosa (aceita abertura em PT-BR ou EN no catalogo)
        prosa = re.search(
            r"(?:Catálogo completo das|Complete catalog of the) \*\*(\d+)",
            sec_a[num],
        )
        if not prosa:
            achados.append(("MEDIO", "SEM_PROSA", rel_a, 0, "secao %d" % num))
        else:
            nums = [int(x) for x in re.findall(r"`(\d+)`", sec_a[num][:prosa.end() + 400])]
            if int(prosa.group(1)) != len(ra) or nums[:7] != esperado:
                achados.append(("ALTO", "PROSA", rel_a, 0,
                                "secao %d prosa %s tags %s" % (num, nums[:7], esperado)))

        # palavras e artigos
        link = re.search(r"\[\[([^\]\|\\]+)", linha[2])
        if not link:
            achados.append(("ALTO", "LINK_ARTIGO", rel_a, 0, "secao %d" % num))
        else:
            alvo = link.group(1).strip()
            arquivo_pt = raiz / alvo
            if not arquivo_pt.exists():
                arquivo_pt = raiz / (alvo + ".md")
            if not arquivo_pt.exists():
                nome_pt = alvo.split("/")[-1].strip()
                base_pt = raiz / cfg["artigos_pt"]
                candidatos_pt = [p for p in base_pt.rglob("*.md") if p.stem == nome_pt]
                if candidatos_pt:
                    arquivo_pt = candidatos_pt[0]
            if not arquivo_pt.exists():
                achados.append(("ALTO", "ARTIGO_AUSENTE", alvo, 0, "secao %d" % num))
            else:
                palavras = _contar_palavras(arquivo_pt)
                if palavras is not None and linha[3].isdigit() and int(linha[3]) != palavras:
                    achados.append(("MEDIO", "PALAVRAS", alvo, 0,
                                    "tabela %s, calculado %s" % (linha[3], palavras)))
                # citacoes
                corpo = arquivo_pt.read_text(encoding="utf-8")
                ini = corpo.find("## 0.")
                fim = re.search(r"^## 8\.", corpo, flags=re.M)
                trecho = corpo[ini:fim.start()] if ini >= 0 and fim else ""
                maximo = 0
                for achado_cit in CITACAO.finditer(trecho):
                    for parte in re.split(r"[,;]", achado_cit.group(1)):
                        parte = parte.strip()
                        if "-" in parte or "–" in parte:
                            limites = [p.strip() for p in re.split(r"[\-–]", parte) if p.strip().isdigit()]
                            if len(limites) == 2:
                                lo, hi = int(limites[0]), int(limites[1])
                                if hi < 1900 and lo <= hi:
                                    maximo = max(maximo, hi)
                        elif parte.isdigit():
                            val = int(parte)
                            # Ignora anos (>= 1900) para nao confundir datas com citacoes Vancouver
                            if val < 1900:
                                maximo = max(maximo, val)
                if maximo > len(ra):
                    achados.append(("MEDIO", "CITACAO_FORA", alvo, 0,
                                    "cita %d, catalogo %d" % (maximo, len(ra))))

        # palavras do artigo em ingles
        if lb is not None:
            if lb[3].isdigit():
                palavras_soma_en += int(lb[3])
            link_b = re.search(r"\[\[([^\]\|\\]+)", lb[2])
            if link_b:
                nome = link_b.group(1).split("/")[-1].strip()
                base_en = raiz / cfg["artigos_en"]
                candidatos = [p for p in base_en.rglob("*.md") if p.stem == nome]
                if not candidatos:
                    achados.append(("ALTO", "ARTIGO_AUSENTE", nome, 0, "EN secao %d" % num))
                else:
                    pw = _contar_palavras(candidatos[0])
                    if pw is not None and int(lb[3]) != pw:
                        achados.append(("MEDIO", "PALAVRAS", candidatos[0].relative_to(raiz).as_posix(), 0,
                                        "tabela %s, calculado %s" % (lb[3], pw)))

    if total_a is None or total_b is None:
        achados.append(("ALTO", "TOTAL_AUSENTE", rel_a, 0, "linha Total"))
    else:
        vals_a = _numeros(total_a)
        if None in vals_a or vals_a != soma:
            achados.append(("ALTO", "LINHA_TOTAL", rel_a, 0, "%s vs %s" % (vals_a, soma)))
        if total_a[3].isdigit() and int(total_a[3]) != palavras_soma:
            achados.append(("ALTO", "TOTAL_PALAVRAS", rel_a, 0,
                            "%s vs %s" % (total_a[3], palavras_soma)))
        if total_b[3].isdigit() and int(total_b[3]) != palavras_soma_en:
            achados.append(("ALTO", "TOTAL_PALAVRAS", rel_b, 0,
                            "%s vs %s" % (total_b[3], palavras_soma_en)))
        if _numeros(total_b) != vals_a:
            achados.append(("ALTO", "TOTAL_DIVERGE", rel_b, 0, "linha Total"))

    # arquivos por idioma
    for chave, pasta in (("artigos_pt", cfg["artigos_pt"]), ("artigos_en", cfg["artigos_en"])):
        base = raiz / pasta
        if not base.exists():
            achados.append(("ALTO", "PASTA_AUSENTE", pasta, 0, chave))
            continue
        arquivos = [p for p in base.rglob("*.md") if not p.name.startswith(("00_", "99.4.00_", "03.2.03.00_"))]
        if len(arquivos) != 15:
            achados.append(("MEDIO", "ARTIGOS", pasta, 0, "%d arquivos" % len(arquivos)))

    blocos.append("## Referencias cientificas")
    blocos.append("")
    blocos.append("- Secoes: %d" % len(sec_a))
    blocos.append("- Referencias PT: %d" % sum(len(_refs(sec_a[n])) for n in sec_a))
    blocos.append("- Referencias EN: %d" % sum(len(_refs(sec_b[n])) for n in sec_b))
    blocos.append("- Total na tabela: %s" % (total_a[4] if total_a else "?"))
    blocos.append("")
    return achados, blocos
