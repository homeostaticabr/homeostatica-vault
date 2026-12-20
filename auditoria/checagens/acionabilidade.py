"""Proxies de acionabilidade: densidade, repeticao e boilerplate."""

import re
from collections import defaultdict

from notas import PALAVRA, corpo


def _normalizar(linha):
    sem_pontuacao = re.sub(r"[^\wÀ-ÿ\s]", " ", linha.lower())
    return re.sub(r"\s+", " ", sem_pontuacao).strip()


def verificar(notas, idx, regras, raiz):
    achados = []
    blocos = []
    limites = regras["limiares"]
    razoes = [item.lower() for item in regras["raizes_de_execucao"]]
    donos = [item.lower() for item in regras["marcadores_de_dono"]]
    prazos = [item.lower() for item in regras["marcadores_de_prazo"]]
    tipos_fora = set(regras["excluir_acionabilidade_tipos"])
    prefixos_fora = tuple(regras["excluir_acionabilidade_prefixos"])

    def elegivel(nota):
        if nota.fm.get("tipo") in tipos_fora:
            return False
        if prefixos_fora and nota.rel.startswith(prefixos_fora):
            return False
        return True

    candidatos = []
    for nota in notas:
        if not elegivel(nota):
            continue
        # Conta linhas acionaveis apenas no corpo para evitar falsos positivos no frontmatter YAML
        corpo_texto = corpo(nota.texto)
        total = len(PALAVRA.findall(corpo_texto))
        if total < limites["min_palavras"]:
            continue
        acionaveis = 0
        for linha in corpo_texto.splitlines():
            minusculas = linha.lower()
            if not any(raiz in minusculas for raiz in razoes):
                continue
            tem_apoio = (
                any(item in minusculas for item in donos)
                or any(item in minusculas for item in prazos)
                or bool(re.search(r"\d", linha))
            )
            if tem_apoio:
                acionaveis += 1
        razao = acionaveis / total if total else 0.0
        candidatos.append((razao, total, acionaveis, nota.rel))
        if razao < limites["max_razao_acionavel"]:
            achados.append(
                (
                    "MEDIO",
                    "BAIXA_ACIONABILIDADE",
                    nota.rel,
                    0,
                    str(total)
                    + " palavras, "
                    + str(acionaveis)
                    + " acionaveis, razao "
                    + format(razao, ".3f"),
                )
            )

    repetidos = defaultdict(list)
    for nota in notas:
        if not elegivel(nota):
            continue
        for numero, linha in enumerate(nota.linhas, 1):
            limpa = linha.strip().lstrip("|-*#> ")
            if len(limpa) < limites["min_chars_linha_repetida"]:
                continue
            chave = _normalizar(limpa)
            if len(chave.split()) < limites["min_palavras_frase"]:
                continue
            repetidos[chave].append((nota.rel, numero))
    for chave, lugares in repetidos.items():
        if len({rel for rel, _ in lugares}) < 2:
            continue
        amostra = ", ".join(rel + ":" + str(numero) for rel, numero in lugares[:4])
        achados.append(
            ("MEDIO", "TEXTO_REPETIDO", lugares[0][0], lugares[0][1], amostra)
        )

    for nota in notas:
        if not elegivel(nota):
            continue
        quantidade = sum(
            1
            for linha in nota.linhas
            for trecho in regras["boilerplate"]
            if trecho.lower() in linha.lower()
        )
        if quantidade >= limites["min_ocorrencias_boilerplate"]:
            achados.append(
                ("BAIXO", "BOILERPLATE", nota.rel, 0, str(quantidade) + " ocorrencias")
            )

    ordenados = sorted(candidatos, key=lambda item: (-item[1], item[0]))

    blocos.append("## Ordem de leitura por volume")
    blocos.append("")
    for posicao, (razao, total, acionaveis, rel) in enumerate(ordenados, 1):
        nome = rel.split("/")[-1]
        # Relatorios sao gravados dois niveis abaixo da raiz (99_Arquivo/99.7_RelatoriosAuditoria/)
        blocos.append(
            str(posicao)
            + ". ["
            + nome
            + "](<../../"
            + rel
            + ">) "
            + str(total)
            + " palavras"
        )
    blocos.append("")

    blocos.append("## Densidade de acionabilidade")
    blocos.append("")
    blocos.append("| Arquivo | Palavras | Acionaveis | Razao |")
    blocos.append("| :--- | :--- | :--- | :--- |")
    for razao, total, acionaveis, rel in ordenados:
        blocos.append(
            "| "
            + rel
            + " | "
            + str(total)
            + " | "
            + str(acionaveis)
            + " | "
            + format(razao, ".3f")
            + " |"
        )
    return achados, blocos
