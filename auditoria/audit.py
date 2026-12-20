#!/usr/bin/env python3
"""Auditoria deterministica do vault. Sem dependencias e sem IA."""

import argparse
import json
import sys
from pathlib import Path

AUDITORIA = Path(__file__).resolve().parent
RAIZ = AUDITORIA.parent
sys.path.insert(0, str(AUDITORIA))

from notas import carregar, indice
from checagens.integridade import verificar as verificar_integridade
from checagens.ambiguidade import verificar as verificar_ambiguidade
from checagens.caminhos import verificar as verificar_caminhos
from checagens.acionabilidade import verificar as verificar_acionabilidade
from checagens.referencias import verificar as verificar_referencias
from relatorio import CATEGORIAS, escrever

VERIFICACOES = [
    ("integridade", verificar_integridade),
    ("ambiguidade", verificar_ambiguidade),
    ("caminhos", verificar_caminhos),
    ("acionabilidade", verificar_acionabilidade),
    ("referencias", verificar_referencias),
]
# Ignora pastas tecnicas e o arquivo frio (99_Arquivo) para auditar apenas o cofre ativo,
# alinhado a AGENTS.md e auditoria/README.md.
IGNORAR = {"auditoria", "_relatorios", ".obsidian", ".agent", "_planos", "node_modules", "99_Arquivo"}


def main():
    analise = argparse.ArgumentParser(
        description="Audita o vault por regras explicitas, sem consumo de tokens de IA."
    )
    analise.add_argument("--raiz", default=str(RAIZ))
    analise.add_argument("--regras", default=str(AUDITORIA / "regras.json"))
    analise.add_argument("--saida", default=None)
    analise.add_argument("--top", type=int, default=None)
    analise.add_argument("--stdout", action="store_true")
    argumentos = analise.parse_args()

    raiz = Path(argumentos.raiz).expanduser().resolve()
    regras = json.loads(Path(argumentos.regras).read_text(encoding="utf-8"))
    if argumentos.top is not None:
        regras["top_por_categoria"] = argumentos.top

    notas = carregar(raiz, IGNORAR)
    idx = indice(notas)
    resultados = {}
    for nome, funcao in VERIFICACOES:
        achados, blocos = funcao(notas, idx, regras, raiz)
        resultados[nome] = {"achados": achados, "blocos": blocos}

    if argumentos.stdout:
        for categoria in CATEGORIAS:
            print(categoria, len(resultados[categoria]["achados"]))
        return

    destino = (
        Path(argumentos.saida).expanduser().resolve()
        if argumentos.saida
        else raiz / "99_Arquivo" / "99.7_RelatoriosAuditoria"
    )
    escrever(resultados, destino, regras, len(notas))
    print("Notas analisadas: " + str(len(notas)))
    for categoria in CATEGORIAS:
        print(categoria, len(resultados[categoria]["achados"]))
    print("Relatorios em " + str(destino))


if __name__ == "__main__":
    main()
