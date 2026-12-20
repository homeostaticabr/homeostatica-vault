"""Ambiguidade: placeholders e valores numericos divergentes."""

import re
from collections import defaultdict


def verificar(notas, idx, regras, raiz):
    achados = []

    for nota in notas:
        for numero, linha in enumerate(nota.linhas, 1):
            for marcador in regras["placeholders"]:
                if marcador in linha:
                    achados.append(
                        ("MEDIO", "PLACEHOLDER", nota.rel, numero, marcador)
                    )
                    break

    for rotulo, padrao in regras["padroes_numericos"].items():
        expressao = re.compile(padrao, re.I)
        vistos = defaultdict(list)
        for nota in notas:
            for numero, linha in enumerate(nota.linhas, 1):
                for achado in expressao.finditer(linha):
                    vistos[achado.group(1)].append(nota.rel + ":" + str(numero))
        if len(vistos) > 1:
            for valor, lugares in sorted(vistos.items()):
                amostra = ", ".join(lugares[:4])
                achados.append(
                    ("BAIXO", "NUMERO_DIVERGENTE", rotulo, 0, valor + " em " + amostra)
                )

    return achados, []
