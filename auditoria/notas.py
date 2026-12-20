"""Leitura de notas, frontmatter e indice de wikilinks."""

import re
from collections import defaultdict
from dataclasses import dataclass, field
from pathlib import Path

FM_CHAVE = re.compile(r"^([A-Za-z_][\w-]*):\s*(.*)$")
WIKI = re.compile(r"\[\[([^\]\|#\\]+)(?:[#\|][^\]]*)?\]\]")
PALAVRA = re.compile(r"[\wÀ-ÿ]+", re.UNICODE)


@dataclass
class Nota:
    rel: str
    path: Path
    texto: str
    linhas: list
    fm: dict = field(default_factory=dict)


def ler_frontmatter(texto):
    if not texto.startswith("---\n"):
        return {}
    fim = texto.find("\n---", 4)
    if fim < 0:
        return {}
    fm = {}
    chave = None
    for linha in texto[4:fim].splitlines():
        achado = FM_CHAVE.match(linha)
        if achado:
            chave = achado.group(1)
            fm[chave] = achado.group(2).strip().strip('"').strip("'")
        elif linha.startswith("  - ") and chave:
            fm.setdefault(chave + "_lista", []).append(linha[4:].strip())
    return fm


def corpo(texto):
    if texto.startswith("---\n"):
        fim = texto.find("\n---", 4)
        if fim >= 0:
            return texto[fim + 4:]
    return texto


def carregar(raiz, ignorar):
    notas = []
    for caminho in sorted(raiz.rglob("*.md")):
        if set(caminho.parts) & set(ignorar):
            continue
        texto = caminho.read_text(encoding="utf-8", errors="replace")
        notas.append(
            Nota(
                rel=caminho.relative_to(raiz).as_posix(),
                path=caminho,
                texto=texto,
                linhas=texto.splitlines(),
                fm=ler_frontmatter(texto),
            )
        )
    return notas


def indice(notas):
    idx = defaultdict(set)
    for nota in notas:
        nomes = {Path(nota.rel).stem.lower()}
        for chave in ("aliases", "aliases_lista"):
            valor = nota.fm.get(chave)
            if isinstance(valor, list):
                nomes |= {str(item).lower() for item in valor}
            elif isinstance(valor, str) and valor:
                nomes.add(valor.lower())
        for nome in nomes:
            idx[nome].add(nota.rel)
    return idx


def resolver(alvo, idx):
    return idx.get(alvo.split("/")[-1].strip().lower(), set())
