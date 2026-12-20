#!/usr/bin/env python3
"""
auditar_traducao.py — Auditoria 100% local e deterministica de traducoes EN -> PT.

Por que este script existe:
  Garantir que os relatorios traduzidos em 03_Operacional/.../03.2.03_TextosDasEmocoes
  mantenham fidelidade estrutural e de citacoes em relacao aos originais em
  99_Arquivo/99.4_TextosEmocoesIngles, sem termos residuais em ingles, sem
  travessoes fora das referencias e com as referencias bibliograficas 100% identicas
  ao original em ingles.

Nao consome tokens de IA e nao altera nenhuma nota do vault.
"""

from __future__ import annotations

import argparse
import difflib
import re
import sys
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path
from typing import Dict, List, Optional, Tuple


# Caminhos padrao relativos a raiz do vault 02_Homeostatica
DEFAULT_ORIG_DIR = Path("99_Arquivo/99.4_TextosEmocoesIngles")
DEFAULT_TRAD_DIR = Path("03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes")
DEFAULT_OUT_FILE = Path("99_Arquivo/99.7_RelatoriosAuditoria/auditoria_traducao.md")

# Travessoes proibidos fora da secao de referencias: em-dash (U+2014) e en-dash (U+2013)
DASH_CHARS = ("\u2014", "\u2013")

# Palavras funcionais e vocabulario comum em ingles que nao existem em portugues.
# Usadas para detectar trechos nao traduzidos ou termos em ingles vazados no corpo PT.
ENGLISH_STOPWORDS = {
    "the", "and", "with", "from", "that", "this", "these", "those", "which",
    "where", "when", "while", "although", "because", "however", "therefore",
    "between", "through", "during", "within", "without", "against", "across",
    "among", "toward", "towards", "about", "above", "below", "under", "over",
    "into", "onto", "upon", "such", "each", "every", "both", "either", "neither",
    "more", "most", "some", "many", "several", "other", "another", "only",
    "also", "even", "still", "already", "often", "usually", "always", "never",
    "sometimes", "may", "might", "can", "could", "will", "would", "should",
    "must", "have", "has", "had", "been", "being", "were", "was", "are", "is",
    "not", "but", "for", "of", "to", "in", "on", "at", "by", "as", "or", "an",
    "if", "than", "then", "so", "all", "any", "few", "less", "least", "much",
    "very", "well", "just", "now", "here", "there", "who", "whom", "whose",
    "what", "how", "why", "their", "they", "them", "its", "our", "your", "his",
    "her", "she", "he", "we", "you",
    # Termos frequentes do dominio cientifico/emocional que devem ser traduzidos
    "fear", "threat", "stress", "anxiety", "brain", "studies", "study",
    "patients", "participants", "controls", "group", "groups", "model", "models",
    "findings", "results", "evidence", "review", "analysis", "associated",
    "increased", "decreased", "reduced", "higher", "lower", "chronic", "acute",
    "neural", "clinical", "human", "humans", "rat", "rats", "mice", "mouse",
    "pathway", "pathways", "network", "networks", "receptor", "receptors",
    "response", "responses", "disorder", "disorders", "syndrome", "symptom",
    "symptoms", "treatment", "effect", "effects", "level", "levels", "risk",
    "score", "scores", "task", "tasks", "cue", "cues", "memory", "memories",
    "learning", "extinction", "conditioning", "avoidance", "behavior",
    "behaviour", "emotional", "cognitive", "pain", "loss", "grief", "shame",
    "guilt", "anger", "sadness", "loneliness", "rejection", "abandonment",
    "betrayal", "humiliation", "injustice", "scientific", "references",
    "introduction", "phenomenology", "operational", "definition", "gaps",
    "limitations", "methodological", "change", "log",
}

# Palavras curtas ou validas em portugues/latim que coincidem com sufixos ingleses
PT_FALSE_POSITIVES = {
    "a", "e", "o", "em", "de", "do", "da", "os", "as", "um", "no", "na", "se",
    "por", "com", "para", "sem", "sob", "que", "ou", "ao", "aos", "dos", "das",
    "nos", "nas", "num", "uma", "ser", "ter", "via", "per", "pro", "pre", "pos",
    "anti", "auto", "bio", "eco", "geo", "hidro", "hiper", "hipo", "inter",
    "intra", "macro", "meta", "micro", "mini", "mono", "multi", "neo", "neuro",
    "non", "para", "peri", "poli", "pos", "pre", "proto", "pseudo", "retro",
    "semi", "sub", "super", "supra", "tele", "trans", "tri", "ultra", "uni",
    "vice", "et", "al", "vs", "etc", "ex", "ie", "eg", "id", "status",
    "feedback", "burnout", "coping", "insight", "mindfulness", "default",
    "online", "offline", "design", "score", "stress", "input", "inputs",
    "output", "outputs", "software", "hardware", "site", "sites", "link",
    "links", "check", "gap", "gaps", "drive", "set", "hub", "hubs", "pit",
    "led", "red", "bed", "med", "end", "andamento", "momento", "elemento",
    "social", "animal", "normal", "mental", "facial", "neural", "central",
    "global", "local", "total", "vital", "fatal", "final", "ideal", "real",
    "legal", "moral", "oral", "rural", "urban", "verbal", "visual", "vocal",
    "fator", "motor", "autor", "humor", "tumor", "valor", "calor", "dor",
    "cor", "flor", "mar", "par", "bar", "lar", "ar", "sul", "mal", "sal",
    "tal", "qual", "cual", "igual", "cruel", "fiel", "nivel", "papel", "anel",
    "hotel", "motel", "painel", "perfil", "fuzil", "barril", "abril", "brasil",
    "sutil", "util", "inutil", "agil", "fragil", "facil", "dificil", "docil",
    "habil", "debil", "esteril", "fertil", "hostil", "infantil", "juvenil",
    "senil", "viril", "civil", "movel", "imovel", "nivel", "possivel",
    "impossivel", "visivel", "invisivel", "audivel", "sensivel", "flexivel",
    "acessivel", "compativel", "elegivel", "legivel", "tangivel", "plausivel",
    "terivel", "horrivel", "incrivel", "notavel", "provavel", "razoavel",
    "estavel", "instavel", "variavel", "invariavel", "amavel", "duravel",
    "saudavel", "rentavel", "sustentavel", "confortavel", "desconfortavel",
    "aceitavel", "inaceitavel", "confiavel", "desejavel", "indesejavel",
    "inevitavel", "lamentavel", "memoravel", "miseravel", "observavel",
    "mensuravel", "comparavel", "incomparavel", "separavel", "inseparavel",
    "toleravel", "intoleravel", "vulneravel", "invulneravel", "favoravel",
    "desfavoravel", "honoravel", "veneravel", "ponderavel", "consideravel",
    "moderavel", "recuperavel", "irrecuperavel", "irreparavel", "reparavel",
    "aplicavel", "inaplicavel", "explicavel", "inexplicavel", "implicavel",
    "replicavel", "practicavel", "impraticavel", "atacavel", "intocavel",
    "amigavel", "inimigavel", "pagavel", "impagavel", "negavel", "innegavel",
    "inegavel", "julgavel", "ultrapassavel", "intransponivel", "disponivel",
    "indisponivel", "compreensivel", "incompreensivel", "previsivel",
    "imprevisivel", "reversivel", "irreversivel", "conversivel", "divisivel",
    "indivisivel", "admissivel", "inadmissivel", "permissivel", "impermissivel",
    "transmissivel", "corruptivel", "incorruptivel", "destrutivel",
    "indestrutivel", "produtivel", "improdutivel", "dedutivel", "indutivel",
    "sedutivel", "redutivel", "irredutivel", "conduzivel", "traduzivel",
    "intraduzivel", "induzivel", "reproduzivel", "irreproduzivel",
    "ptsd", "mdd", "gad", "sad", "ocd", "adhd", "bpd", "hpa", "sam", "ans",
    "cns", "pns", "pfc", "dmpfc", "vmpfc", "dlpfc", "vlpfc", "acc", "dacc",
    "sgacc", "pcc", "bnst", "pag", "vta", "nac", "lc", "crh", "acth", "cort",
    "dhea", "crp", "il", "tnf", "nf", "bdnf", "gaba", "glu", "gln", "hrv",
    "hf", "lf", "ecg", "fmri", "eeg", "meg", "pet", "bold", "roi", "fc",
    "dmn", "sn", "fpn", "cen", "gr", "mr", "er", "ar", "oxt", "avp", "rem",
    "nrem", "bmi", "imc", "cvd", "t2d", "ros", "ebv", "nhanes", "uk", "us",
    "usa", "who", "dsm", "icd", "cid", "apa", "nih", "nimh", "doi", "url",
    "pdf", "v1", "v2", "cs", "ucs", "scr", "emg", "ibi", "rsa", "hep",
    "gppi", "svc", "enigma", "mbsr", "cbt", "tcc", "act", "dbt", "emdr",
    "ssri", "snri", "maoi", "magl", "faah", "aea", "2-ag", "cb1", "cb2",
    "nmda", "ampa", "trkb", "fkbp5", "nr3c1", "slc6a4", "comt", "maoa",
    "drd2", "drd4", "oxtr", "avpr1a", "snps", "snp", "gwas", "grs", "prs",
    "mrna", "mirna", "mirnas", "rrna", "16s", "dna", "rna", "pcr", "elisa",
    "sd", "se", "ci", "or", "hr", "rr", "smd", "wmd", "auc", "roc", "anova",
    "ancova", "manova", "sem", "cfa", "efa", "pca", "ica", "glm", "lmm",
    "glmm", "gam", "bayes", "mcmc", "aic", "bic", "rmsea", "cfi", "tli",
    "srmr", "cronbach", "cohen", "hedges", "pearson", "spearman", "kendall",
    "mann", "whitney", "wilcoxon", "kruskal", "wallis", "friedman", "tukey",
    "bonferroni", "fdr", "bh", "holm", "shapiro", "wilk", "levene", "bartlett",
    "kolmogorov", "smirnov", "chi", "fisher", "mcnemar", "kaplan", "meier",
    "cox", "wald", "sobel", "baron", "kenny", "hayes", "preacher", "ledoux",
    "pine", "mcewen", "porges", "sapolsky", "lazarus", "folkman", "beck",
    "ellis", "bowlby", "ainsworth", "ekman", "damasio", "panksepp", "barrett",
    "gross", "oostenveld", "radua", "cooper", "wen", "silva", "memiah",
    "battaglia", "hinz", "hatamova", "xu", "chalmers", "ullmann", "iqbal",
    "michopoulos", "garcia", "kim", "kredlow", "anderson", "dong", "pinheiro",
    "costello", "mayo", "kinlein", "beckers", "ibanez", "northoff", "milad",
    "phelps", "ressler", "jovanovic", "floresco", "heilig", "vervliet",
    "hermans", "lissek", "dunsmoor", "engelhard", "nemeroff", "kemp", "quintana",
    "santana", "valenti", "khandaker", "hartman", "becker", "kendrick", "yao",
    "bornstein", "kirschbaum", "wong", "licinio", "perry", "pontzer", "copeland",
    "mcfarlane", "di", "van", "der", "de", "la", "del", "dos", "das", "el",
    "mac", "mc", "saint", "st", "jr", "sr", "ii", "iii", "iv", "v", "vi",
}

# Sufixos morfologicos tipicos de palavras inglesas ausentes em portugues
ENGLISH_SUFFIX_RE = re.compile(
    r"^[a-z]{4,}(?:tion|tions|sion|sions|ment|ments|ness|nesses|ship|ships|"
    r"hood|hoods|ings|ingly|edly|ities|ously|able|ible|ance|ances|ence|ences|"
    r"ized|ised|izing|ising|ward|wards|less|lessness)$"
)

# Padrao de citacoes numericas estilo Vancouver no corpo: (1), (15, 26), (2, 4, 14, 17, 18)
VANCOUVER_GROUP_RE = re.compile(r"\((\d+(?:\s*,\s*\d+)*)\)")

# Padrao de secao de referencias (aceita titulo traduzido ou ainda em ingles)
REF_SECTION_RE = re.compile(
    r"^##\s+\d+\.\s+(?:Refer[eê]ncias|Scientific References|References)",
    re.IGNORECASE,
)

# Padrao de linha de referencia numerada: "1. Autor..."
REF_ITEM_RE = re.compile(r"^(\d+)\.\s+(.+)$")

# Padrao de cabecalho Markdown
HEADING_RE = re.compile(r"^(#{1,4})\s+(.+)$")

# Padrao de numeros/estatisticas relevantes para comparar integridade quantitativa
NUMERIC_TOKEN_RE = re.compile(
    r"(?:(?<=\s)|(?<=[\(\[`~<>≤≥±]))\d+(?:[.,]\d+)?%?(?=\s|[\)\]`.,;:]|$)"
)


@dataclass
class Issue:
    categoria: str
    severidade: str  # "ERRO" | "AVISO"
    linha: Optional[int]
    detalhe: str


@dataclass
class FileAuditResult:
    nome_chave: str
    orig_path: Optional[Path]
    trad_path: Optional[Path]
    issues: List[Issue] = field(default_factory=list)
    stats: Dict[str, object] = field(default_factory=dict)


def strip_frontmatter(lines: List[str]) -> Tuple[int, List[str]]:
    """
    Remove o frontmatter YAML inicial (--- ... ---) para nao gerar falsos
    positivos de travessoes, palavras em ingles nas tags/metadados ou estrutura.
    Retorna (offset_de_linha_1_based, linhas_sem_frontmatter).
    """
    if lines and lines[0].strip() == "---":
        for idx in range(1, len(lines)):
            if lines[idx].strip() == "---":
                return idx + 1, lines[idx + 1 :]
    return 0, lines


def find_ref_section_bounds(lines: List[str]) -> Tuple[Optional[int], Optional[int]]:
    """
    Localiza o intervalo [inicio, fim) da secao de referencias bibliograficas
    dentro das linhas (sem frontmatter).
    """
    start = None
    for i, line in enumerate(lines):
        if REF_SECTION_RE.match(line.strip()):
            start = i
            continue
        if start is not None and re.match(r"^##\s+\d+\.", line.strip()):
            return start, i
    if start is not None:
        return start, len(lines)
    return None, None


def extract_references(lines: List[str]) -> Dict[int, str]:
    """Extrai mapa {numero: texto_completo_da_referencia} de uma lista de linhas."""
    refs: Dict[int, str] = {}
    for line in lines:
        m = REF_ITEM_RE.match(line.strip())
        if m:
            refs[int(m.group(1))] = m.group(2).strip()
    return refs


def split_sections(lines: List[str]) -> List[Tuple[str, int, List[str]]]:
    """
    Divide o documento em secoes por cabecalhos ## ou ###.
    Retorna lista de (numero_secao_ou_titulo, linha_inicial, linhas_da_secao).
    """
    sections: List[Tuple[str, int, List[str]]] = []
    current_key = "00_preambulo"
    current_start = 1
    current_lines: List[str] = []

    for idx, line in enumerate(lines, start=1):
        hm = HEADING_RE.match(line.strip())
        if hm and len(hm.group(1)) in (2, 3):
            if current_lines:
                sections.append((current_key, current_start, current_lines))
            title = hm.group(2).strip()
            # Usa prefixo numerico (ex: "1.1.") como chave estavel entre EN e PT
            num_match = re.match(r"^(\d+(?:\.\d+)*)\.?\s+", title)
            current_key = num_match.group(1) if num_match else title
            current_start = idx
            current_lines = [line]
        else:
            current_lines.append(line)

    if current_lines:
        sections.append((current_key, current_start, current_lines))
    return sections


def extract_vancouver_citations(text: str) -> List[int]:
    """
    Extrai todas as citacoes numericas estilo Vancouver de um texto.
    Ignora marcadores de enumeracao no texto como "(1) **falha em..." ou "(2) failure...".
    """
    citations: List[int] = []
    for m in VANCOUVER_GROUP_RE.finditer(text):
        # Verifica o contexto imediatamente apos o ')' para nao confundir
        # item de lista inline "(1) **texto**" com citacao "(1)." ou "(1, 2)"
        after = text[m.end() : m.end() + 6].lstrip()
        before = text[max(0, m.start() - 12) : m.start()]
        group_str = m.group(1)
        nums = [int(x.strip()) for x in group_str.split(",")]

        # Se for numero unico seguido de ** ou palavra em negrito/texto explicativo
        # logo apos ":" ou ";", ex: ": (1) **falha" ou "; or (2) **failure",
        # trata como marcador de enumeracao e nao como citacao bibliografica.
        if len(nums) == 1 and (
            after.startswith("**")
            or (re.search(r"[:;]\s*(?:or\s+|ou\s+)?$", before) and re.match(r"[A-Za-zÀ-ÿ]", after))
        ):
            continue

        # Filtra anos isolados entre parenteses como (2022) ou (2025)
        if all(n >= 1900 for n in nums):
            continue

        citations.extend(nums)
    return citations


def clean_line_for_english_scan(line: str) -> str:
    """
    Remove elementos que legitimamente contem ingles ou codigo no Markdown
    (wikilinks, URLs, DOIs, trechos entre crases, tags) antes de buscar ingles residual.
    """
    s = line
    s = re.sub(r"https?://\S+", " ", s)
    s = re.sub(r"doi:\S+", " ", s, flags=re.IGNORECASE)
    s = re.sub(r"\[\[[^\]]+\]\]", " ", s)
    s = re.sub(r"`[^`]+`", " ", s)
    s = re.sub(r"#[\w/-]+", " ", s)
    return s


def detect_english_tokens(line: str) -> List[str]:
    """
    Retorna tokens suspeitos de serem palavras em ingles nao traduzidas na linha.
    Ignora siglas em maiusculas (PTSD, HPA, BNST) e falsos positivos conhecidos.
    """
    cleaned = clean_line_for_english_scan(line)
    # Extrai apenas palavras alfabeticas ASCII (palavras PT com acento sao descartadas aqui)
    tokens = re.findall(r"\b[A-Za-z]{2,}\b", cleaned)
    suspects: List[str] = []
    for tok in tokens:
        # Ignora siglas (ex: PTSD, fMRI, mPFC, dlPFC, IL-6 -> IL)
        if tok.isupper() or (len(tok) <= 5 and any(c.isupper() for c in tok[1:])):
            continue
        low = tok.lower()
        if low in PT_FALSE_POSITIVES:
            continue
        if low in ENGLISH_STOPWORDS or ENGLISH_SUFFIX_RE.match(low):
            suspects.append(tok)
    return suspects


def audit_dashes(
    lines: List[str], offset: int, ref_start: Optional[int], ref_end: Optional[int]
) -> List[Issue]:
    """Verifica ocorrencias de travessoes (— e –) fora da secao de referencias."""
    issues: List[Issue] = []
    for i, line in enumerate(lines):
        if ref_start is not None and ref_end is not None and ref_start <= i < ref_end:
            continue
        found = [d for d in DASH_CHARS if d in line]
        if found:
            line_num = offset + i + 1
            snippet = line.strip()
            if len(snippet) > 120:
                snippet = snippet[:117] + "..."
            kinds = ", ".join(
                "em-dash (—)" if d == "\u2014" else "en-dash (–)" for d in found
            )
            issues.append(
                Issue(
                    categoria="Travessão proibido",
                    severidade="ERRO",
                    linha=line_num,
                    detalhe=f"Encontrado {kinds}: `{snippet}`",
                )
            )
    return issues


def audit_references_block(
    orig_lines: List[str],
    trad_lines: List[str],
    orig_ref_bounds: Tuple[Optional[int], Optional[int]],
    trad_ref_bounds: Tuple[Optional[int], Optional[int]],
    trad_offset: int,
) -> Tuple[List[Issue], Dict[int, str], Dict[int, str]]:
    """
    Garante que a secao de referencias exista e que cada referencia numerada
    seja 100% identica caractere por caractere ao original em ingles.
    """
    issues: List[Issue] = []
    os_, oe_ = orig_ref_bounds
    ts_, te_ = trad_ref_bounds

    if os_ is None or oe_ is None:
        issues.append(
            Issue("Referências", "AVISO", None, "Seção de referências não encontrada no arquivo original.")
        )
        return issues, {}, {}

    if ts_ is None or te_ is None:
        issues.append(
            Issue("Referências", "ERRO", None, "Seção de referências não encontrada no arquivo traduzido.")
        )
        return issues, extract_references(orig_lines[os_:oe_]), {}

    # Verifica se o proprio titulo da secao ainda ficou em ingles no arquivo PT
    trad_heading = trad_lines[ts_].strip()
    if "Scientific References" in trad_heading or "References" in trad_heading:
        issues.append(
            Issue(
                "Referências",
                "AVISO",
                trad_offset + ts_ + 1,
                f"Título da seção de referências ainda em inglês: `{trad_heading}`",
            )
        )

    orig_refs = extract_references(orig_lines[os_:oe_])
    trad_refs = extract_references(trad_lines[ts_:te_])

    all_nums = sorted(set(orig_refs.keys()) | set(trad_refs.keys()))
    for num in all_nums:
        if num not in trad_refs:
            issues.append(
                Issue("Referências", "ERRO", trad_offset + ts_ + 1, f"Referência [{num}] ausente no arquivo traduzido.")
            )
        elif num not in orig_refs:
            issues.append(
                Issue("Referências", "ERRO", trad_offset + ts_ + 1, f"Referência [{num}] extra no traduzido (não existe no original).")
            )
        elif orig_refs[num] != trad_refs[num]:
            issues.append(
                Issue(
                    "Referências",
                    "ERRO",
                    trad_offset + ts_ + 1,
                    f"Referência [{num}] foi alterada/traduzida (deveria ser 100% idêntica ao original).\n"
                    f"  - Original: `{orig_refs[num][:140]}{'...' if len(orig_refs[num]) > 140 else ''}`\n"
                    f"  - Traduzido: `{trad_refs[num][:140]}{'...' if len(trad_refs[num]) > 140 else ''}`",
                )
            )

    return issues, orig_refs, trad_refs


def audit_citations_and_structure(
    orig_lines: List[str],
    trad_lines: List[str],
    orig_offset: int,
    trad_offset: int,
    orig_ref_bounds: Tuple[Optional[int], Optional[int]],
    trad_ref_bounds: Tuple[Optional[int], Optional[int]],
    trad_refs: Dict[int, str],
) -> List[Issue]:
    """
    Audita:
      1. Citacoes numericas Vancouver por secao e no documento inteiro.
      2. Citacoes orfas (numero citado inexistente na secao 8) ou referencias nao citadas.
      3. Estrutura de secoes, razao de tamanho (sinal de omissao/duplicacao) e valores numericos.
    """
    issues: List[Issue] = []

    orig_body = orig_lines[: orig_ref_bounds[0]] + orig_lines[orig_ref_bounds[1] :] if orig_ref_bounds[0] is not None else orig_lines
    trad_body = trad_lines[: trad_ref_bounds[0]] + trad_lines[trad_ref_bounds[1] :] if trad_ref_bounds[0] is not None else trad_lines

    orig_secs = split_sections(orig_body)
    trad_secs = split_sections(trad_body)

    orig_map = {k: (ln, lns) for k, ln, lns in orig_secs}
    trad_map = {k: (ln, lns) for k, ln, lns in trad_secs}

    # Checa secoes faltantes ou extras
    for k in orig_map:
        if k not in trad_map:
            issues.append(
                Issue("Estrutura", "ERRO", None, f"Seção `{k}` existe no original mas não foi encontrada na tradução.")
            )
    for k in trad_map:
        if k not in orig_map:
            issues.append(
                Issue("Estrutura", "AVISO", trad_offset + trad_map[k][0], f"Seção `{k}` existe na tradução mas não no original (título pode ter perdido numeração).")
            )

    all_trad_cites: List[int] = []
    all_orig_cites: List[int] = []

    for k, (o_ln, o_lns) in orig_map.items():
        if k not in trad_map:
            continue
        t_ln, t_lns = trad_map[k]
        o_text = "\n".join(o_lns)
        t_text = "\n".join(t_lns)

        # 1) Citacoes por secao
        o_cites = extract_vancouver_citations(o_text)
        t_cites = extract_vancouver_citations(t_text)
        all_orig_cites.extend(o_cites)
        all_trad_cites.extend(t_cites)

        if o_cites != t_cites:
            o_cnt = Counter(o_cites)
            t_cnt = Counter(t_cites)
            missing = list((o_cnt - t_cnt).elements())
            extra = list((t_cnt - o_cnt).elements())
            if missing or extra:
                issues.append(
                    Issue(
                        "Citações numéricas",
                        "ERRO",
                        trad_offset + t_ln,
                        f"Seção `{k}` com divergência de citações: faltando `{missing}` | extras `{extra}`",
                    )
                )
            else:
                issues.append(
                    Issue(
                        "Citações numéricas",
                        "AVISO",
                        trad_offset + t_ln,
                        f"Seção `{k}` tem os mesmos números citados, mas em ordem diferente do original.",
                    )
                )

        # 2) Razao de tamanho (caracteres) como heuristica de omissao/distorcao
        o_len = len(o_text.strip())
        t_len = len(t_text.strip())
        if o_len > 200:
            ratio = t_len / o_len
            if ratio < 0.80 or ratio > 1.65:
                issues.append(
                    Issue(
                        "Distorção / Tamanho",
                        "AVISO",
                        trad_offset + t_ln,
                        f"Seção `{k}` com razão PT/EN atípica ({ratio:.2f}x; EN={o_len} chars, PT={t_len} chars) — verificar possível omissão ou acréscimo.",
                    )
                )

        # 3) Tokens numericos (porcentagens, N amostral, valores) — compara conjuntos
        o_nums = Counter(NUMERIC_TOKEN_RE.findall(o_text))
        t_nums = Counter(NUMERIC_TOKEN_RE.findall(t_text))
        # Normaliza ponto/virgula decimal para nao acusar 0.05 vs 0,05
        o_norm = Counter(n.replace(",", ".") for n in o_nums.elements())
        t_norm = Counter(n.replace(",", ".") for n in t_nums.elements())
        num_missing = sorted(set((o_norm - t_norm).elements()))
        if num_missing:
            issues.append(
                Issue(
                    "Valores numéricos",
                    "AVISO",
                    trad_offset + t_ln,
                    f"Seção `{k}` perdeu números/estatísticas do original: `{', '.join(num_missing[:12])}`",
                )
            )

    # Checa citacoes orfas contra o catalogo de referencias da propria nota
    if trad_refs:
        cited_set = set(all_trad_cites)
        ref_set = set(trad_refs.keys())
        orphan_cites = sorted(cited_set - ref_set)
        uncited_refs = sorted(ref_set - cited_set)
        if orphan_cites:
            issues.append(
                Issue("Citações numéricas", "ERRO", None, f"Citações no texto sem referência correspondente na Seção 8: `{orphan_cites}`")
            )
        if uncited_refs:
            issues.append(
                Issue("Citações numéricas", "AVISO", None, f"Referências listadas na Seção 8 mas nunca citadas no corpo: `{uncited_refs}`")
            )

    return issues


def audit_english_leakage(
    trad_lines: List[str],
    trad_offset: int,
    trad_ref_bounds: Tuple[Optional[int], Optional[int]],
) -> List[Issue]:
    """
    Varre o corpo traduzido (fora da secao de referencias) em busca de palavras
    e trechos em ingles que nao foram traduzidos.
    """
    issues: List[Issue] = []
    rs, re_ = trad_ref_bounds

    for i, line in enumerate(trad_lines):
        if rs is not None and re_ is not None and rs <= i < re_:
            continue
        stripped = line.strip()
        if not stripped or stripped == "---":
            continue

        suspects = detect_english_tokens(stripped)
        if not suspects:
            continue

        line_num = trad_offset + i + 1
        # Se houver 3+ tokens suspeitos na mesma linha, marca como ERRO (provavel trecho nao traduzido)
        # Se houver 1-2 tokens, marca como AVISO para revisao humana
        sev = "ERRO" if len(suspects) >= 3 else "AVISO"
        uniq_suspects = list(dict.fromkeys(suspects))
        snippet = stripped[:110] + ("..." if len(stripped) > 110 else "")
        issues.append(
            Issue(
                categoria="Inglês residual",
                severidade=sev,
                linha=line_num,
                detalhe=f"Termos suspeitos ({len(suspects)}): `{', '.join(uniq_suspects[:10])}` em: `{snippet}`",
            )
        )
    return issues


def pair_files(orig_dir: Path, trad_dir: Path) -> List[Tuple[str, Optional[Path], Optional[Path]]]:
    """
    Pareia arquivos entre a pasta original e a traduzida pelo sufixo da emocao
    (ex: 99.4.01.01_Medo.md <-> 03.2.03.01.01_Medo.md) e tambem o catalogo
    central de referencias (ReferenciasCientificas.md).
    """
    orig_files: Dict[str, Path] = {}
    trad_files: Dict[str, Path] = {}

    for p in sorted(orig_dir.rglob("*.md")):
        if p.name.endswith("_mapa.md"):
            continue
        if "ReferenciasCientificas" in p.name:
            orig_files["00_ReferenciasCientificas"] = p
        else:
            key = p.name.split("_", 1)[1] if "_" in p.name else p.name
            orig_files[key] = p

    for p in sorted(trad_dir.rglob("*.md")):
        if p.name.endswith("_mapa.md"):
            continue
        if "ReferenciasCientificas" in p.name:
            trad_files["00_ReferenciasCientificas"] = p
        else:
            key = p.name.split("_", 1)[1] if "_" in p.name else p.name
            trad_files[key] = p

    all_keys = sorted(set(orig_files.keys()) | set(trad_files.keys()))
    return [(k, orig_files.get(k), trad_files.get(k)) for k in all_keys]


def audit_references_catalog(orig_path: Path, trad_path: Path) -> FileAuditResult:
    """
    Audita o arquivo central 00_ReferenciasCientificas.md contra 99.4.00_ReferenciasCientificas.md.
    Todas as linhas numeradas de referencias (1., 2., ...) devem ser 100% identicas.
    """
    res = FileAuditResult("00_ReferenciasCientificas", orig_path, trad_path)
    o_raw = orig_path.read_text(encoding="utf-8").splitlines()
    t_raw = trad_path.read_text(encoding="utf-8").splitlines()

    _, o_lines = strip_frontmatter(o_raw)
    t_off, t_lines = strip_frontmatter(t_raw)

    def extract_by_section(lines: List[str]) -> Dict[str, Dict[int, Tuple[int, str]]]:
        by_sec: Dict[str, Dict[int, Tuple[int, str]]] = {}
        cur = "Geral"
        for idx, line in enumerate(lines, start=1):
            hm = re.match(r"^##\s+(.+)$", line.strip())
            if hm:
                cur = hm.group(1).strip()
                by_sec.setdefault(cur, {})
                continue
            rm = REF_ITEM_RE.match(line.strip())
            if rm:
                by_sec.setdefault(cur, {})[int(rm.group(1))] = (idx, rm.group(2).strip())
        return by_sec

    o_secs = extract_by_section(o_lines)
    t_secs = extract_by_section(t_lines)

    for sec, o_refs in o_secs.items():
        if not o_refs:
            continue
        if sec not in t_secs:
            res.issues.append(Issue("Referências (Catálogo)", "ERRO", None, f"Seção `{sec}` ausente no catálogo traduzido."))
            continue
        t_refs = t_secs[sec]
        for num in sorted(set(o_refs.keys()) | set(t_refs.keys())):
            if num not in t_refs:
                res.issues.append(Issue("Referências (Catálogo)", "ERRO", None, f"[{sec}] Referência `{num}` ausente no catálogo traduzido."))
            elif num not in o_refs:
                res.issues.append(Issue("Referências (Catálogo)", "ERRO", t_off + t_refs[num][0], f"[{sec}] Referência `{num}` extra no catálogo traduzido."))
            elif o_refs[num][1] != t_refs[num][1]:
                res.issues.append(
                    Issue(
                        "Referências (Catálogo)",
                        "ERRO",
                        t_off + t_refs[num][0],
                        f"[{sec}] Referência `{num}` alterada no catálogo:\n"
                        f"  - Original: `{o_refs[num][1][:140]}...`\n"
                        f"  - Traduzido: `{t_refs[num][1][:140]}...`",
                    )
                )

    res.stats = {"secoes_referencias": sum(1 for v in o_secs.values() if v)}
    return res


def audit_pair(key: str, orig_path: Optional[Path], trad_path: Optional[Path]) -> FileAuditResult:
    """Executa todas as checagens deterministicas em um par Original <-> Traduzido."""
    if orig_path is None or trad_path is None:
        res = FileAuditResult(key, orig_path, trad_path)
        lado = "original" if orig_path is None else "traduzido"
        res.issues.append(Issue("Pareamento", "ERRO", None, f"Arquivo {lado} ausente para `{key}`."))
        return res

    if key == "00_ReferenciasCientificas":
        return audit_references_catalog(orig_path, trad_path)

    res = FileAuditResult(key, orig_path, trad_path)
    o_raw = orig_path.read_text(encoding="utf-8").splitlines()
    t_raw = trad_path.read_text(encoding="utf-8").splitlines()

    o_off, o_lines = strip_frontmatter(o_raw)
    t_off, t_lines = strip_frontmatter(t_raw)

    o_ref_bounds = find_ref_section_bounds(o_lines)
    t_ref_bounds = find_ref_section_bounds(t_lines)

    # 1. Travessoes fora da secao de referencias
    res.issues.extend(audit_dashes(t_lines, t_off, t_ref_bounds[0], t_ref_bounds[1]))

    # 2. Referencias bibliograficas 100% identicas em ingles
    ref_issues, orig_refs, trad_refs = audit_references_block(
        o_lines, t_lines, o_ref_bounds, t_ref_bounds, t_off
    )
    res.issues.extend(ref_issues)

    # 3. Citacoes numericas, estrutura de secoes, tamanho e valores numericos
    res.issues.extend(
        audit_citations_and_structure(
            o_lines, t_lines, o_off, t_off, o_ref_bounds, t_ref_bounds, trad_refs
        )
    )

    # 4. Termos em ingles residuais no corpo traduzido
    res.issues.extend(audit_english_leakage(t_lines, t_off, t_ref_bounds))

    res.stats = {
        "refs_orig": len(orig_refs),
        "refs_trad": len(trad_refs),
        "erros": sum(1 for i in res.issues if i.severidade == "ERRO"),
        "avisos": sum(1 for i in res.issues if i.severidade == "AVISO"),
    }
    return res


def format_markdown_report(results: List[FileAuditResult], orig_dir: Path, trad_dir: Path) -> str:
    """Gera relatorio consolidado em Markdown pronto para leitura no Obsidian."""
    total_erros = sum(sum(1 for i in r.issues if i.severidade == "ERRO") for r in results)
    total_avisos = sum(sum(1 for i in r.issues if i.severidade == "AVISO") for r in results)

    cat_counts: Counter = Counter()
    for r in results:
        for i in r.issues:
            cat_counts[(i.categoria, i.severidade)] += 1

    lines: List[str] = [
        "# Auditoria de Tradução — Textos das Emoções (V2)",
        "",
        f"- **Originais (EN):** `{orig_dir}`",
        f"- **Traduzidos (PT):** `{trad_dir}`",
        f"- **Arquivos auditados:** {len(results)}",
        f"- **Total de ERROS:** {total_erros}",
        f"- **Total de AVISOS:** {total_avisos}",
        "",
        "## Resumo por Categoria",
        "",
        "| Categoria | Severidade | Ocorrências |",
        "| :--- | :---: | ---: |",
    ]
    for (cat, sev), cnt in sorted(cat_counts.items()):
        lines.append(f"| {cat} | {sev} | {cnt} |")

    lines.extend([
        "",
        "## Painel por Arquivo",
        "",
        "| Arquivo | Erros | Avisos | Status |",
        "| :--- | ---: | ---: | :---: |",
    ])
    for r in results:
        errs = sum(1 for i in r.issues if i.severidade == "ERRO")
        warns = sum(1 for i in r.issues if i.severidade == "AVISO")
        status = "OK" if errs == 0 and warns == 0 else ("REPROVA" if errs > 0 else "REVISAR")
        lines.append(f"| `{r.nome_chave}` | {errs} | {warns} | {status} |")

    lines.extend(["", "## Detalhamento dos Achados", ""])
    for r in results:
        if not r.issues:
            continue
        lines.append(f"### {r.nome_chave}")
        if r.trad_path:
            lines.append(f"- Traduzido: `{r.trad_path}`")
        if r.orig_path:
            lines.append(f"- Original: `{r.orig_path}`")
        lines.append("")
        for issue in r.issues:
            loc = f"Linha {issue.linha}" if issue.linha else "Geral"
            lines.append(f"- **[{issue.severidade}] {issue.categoria}** ({loc}): {issue.detalhe}")
        lines.append("")

    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Auditoria deterministica de traducao EN -> PT para os Textos das Emocoes."
    )
    parser.add_argument("--orig", type=Path, default=DEFAULT_ORIG_DIR, help="Pasta dos originais em ingles.")
    parser.add_argument("--trad", type=Path, default=DEFAULT_TRAD_DIR, help="Pasta dos traduzidos em portugues.")
    parser.add_argument("--out", type=Path, default=DEFAULT_OUT_FILE, help="Arquivo Markdown de saida.")
    parser.add_argument("--arquivo", type=str, default=None, help="Filtrar por nome parcial de arquivo (ex: Medo).")
    parser.add_argument("--stdout", action="store_true", help="Imprime o resumo no terminal sem gravar arquivo.")
    args = parser.parse_args()

    if not args.orig.exists() or not args.trad.exists():
        print(f"Erro: pastas nao encontradas ({args.orig} / {args.trad}). Execute na raiz do vault.", file=sys.stderr)
        return 2

    pairs = pair_files(args.orig, args.trad)
    if args.arquivo:
        needle = args.arquivo.lower()
        pairs = [p for p in pairs if needle in p[0].lower()]

    results = [audit_pair(k, o, t) for k, o, t in pairs]
    report = format_markdown_report(results, args.orig, args.trad)

    total_erros = sum(sum(1 for i in r.issues if i.severidade == "ERRO") for r in results)
    total_avisos = sum(sum(1 for i in r.issues if i.severidade == "AVISO") for r in results)

    if args.stdout:
        print(report)
    else:
        args.out.parent.mkdir(parents=True, exist_ok=True)
        args.out.write_text(report, encoding="utf-8")
        print(f"Auditoria concluida: {len(results)} arquivos | {total_erros} erros | {total_avisos} avisos")
        print(f"Relatorio salvo em: {args.out}")

    # Retorna codigo de saida diferente de zero quando ha erros para integracao em CI/hooks
    return 1 if total_erros > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
