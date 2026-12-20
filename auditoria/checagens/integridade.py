"""Integridade estrutural: links, metadados, mapas e referencias."""

import re

from notas import WIKI, resolver

REF = re.compile(r"\((\d{1,2})\)")
LINHA_REFERENCIA = re.compile(r"^\|\s*(\d{1,2})\s*\|", re.M)


def verificar(notas, idx, regras, raiz):
    achados = []
    blocos = []

    # Indice somente de nomes em 99_Arquivo (exceto backups antigos) para nao acusar
    # falsos positivos em ponteiros legitimos de arquivo frio (ex.: [[99.00_mapa]]).
    stems_frios = set()
    pasta_fria = raiz / "99_Arquivo"
    if pasta_fria.is_dir():
        for p in pasta_fria.rglob("*.md"):
            if "99.5_BackupAntigo" in p.parts:
                continue
            stems_frios.add(p.stem.lower())

    for nota in notas:
        for numero, linha in enumerate(nota.linhas, 1):
            for achado in WIKI.finditer(linha):
                alvo = achado.group(1)
                if not resolver(alvo, idx):
                    stem = alvo.split("/")[-1].strip().lower()
                    if stem.startswith("99.") and stem in stems_frios:
                        continue
                    achados.append(
                        ("ALTO", "LINK_QUEBRADO", nota.rel, numero, alvo)
                    )

    tipos_sem_metadados = set(
        regras.get("tipos_sem_metadados_obrigatorios")
        or regras.get("tipos_sem_metadados_obrigatoria", [])
    )
    prefixos_sem_metadados = tuple(regras.get("prefixos_sem_metadados", []))
    for nota in notas:
        if nota.fm.get("tipo") in tipos_sem_metadados:
            continue
        if prefixos_sem_metadados and nota.rel.startswith(prefixos_sem_metadados):
            continue
        for campo in regras["campos_obrigatorios"]:
            if not nota.fm.get(campo):
                achados.append(("MEDIO", "CAMPO_AUSENTE", nota.rel, 1, campo))

    prefixos_sem_mapa = tuple(regras.get("prefixos_sem_mapa", []))
    for diretorio in sorted({nota.path.parent for nota in notas}):
        rel = diretorio.relative_to(raiz).as_posix()
        if prefixos_sem_mapa and rel.startswith(prefixos_sem_mapa):
            continue
        if not any(p.name.endswith("_mapa.md") for p in diretorio.glob("*.md")):
            achados.append(("MEDIO", "MAPA_AUSENTE", rel, 0, ""))

    for nota in notas:
        if "## Referências" not in nota.texto:
            continue
        corpo, _, cauda = nota.texto.partition("## Referências")
        usados = {int(item) for item in REF.findall(corpo)}
        definidos = {
            int(item.group(1)) for item in LINHA_REFERENCIA.finditer(cauda)
        }
        for numero in sorted(usados - definidos):
            achados.append(
                ("MEDIO", "REF_SEM_DEFINICAO", nota.rel, 0, str(numero))
            )

    return achados, blocos
