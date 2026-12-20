"""Renderizacao dos relatorios em Markdown e CSV."""

import csv
from collections import Counter
from pathlib import Path

CATEGORIAS = [
    "integridade",
    "ambiguidade",
    "caminhos",
    "acionabilidade",
    "referencias",
]
NOMES = {
    "integridade": "Integridade estrutural",
    "ambiguidade": "Ambiguidade",
    "caminhos": "Caminhos dos agentes",
    "acionabilidade": "Acionabilidade",
    "referencias": "Referencias cientificas",
}
ORDEM = {"ALTO": 0, "MEDIO": 1, "BAIXO": 2}


def _ordenar(achado):
    return ORDEM[achado[0]]


def _linha(categoria, achado):
    severidade, codigo, rel, numero, detalhe = achado
    local = rel + (":" + str(numero) if numero else "")
    texto = "- [" + severidade + "] " + codigo + ": " + local
    if detalhe:
        texto += " " + detalhe
    return texto


def escrever(resultados, destino, regras, total_notas):
    destino = Path(destino)
    destino.mkdir(parents=True, exist_ok=True)
    top = regras["top_por_categoria"]
    top_resumo = regras["top_resumo"]

    with (destino / "detalhes.csv").open("w", newline="", encoding="utf-8") as arquivo:
        escritor = csv.writer(arquivo)
        escritor.writerow(["categoria", "severidade", "codigo", "arquivo", "linha", "detalhe"])
        for categoria in CATEGORIAS:
            for achado in resultados[categoria]["achados"]:
                escritor.writerow([categoria, *achado])

    contagem = Counter()
    for categoria in CATEGORIAS:
        for achado in resultados[categoria]["achados"]:
            contagem[(categoria, achado[0])] += 1

    linhas = [
        "# Resumo da auditoria",
        "",
        "Notas analisadas: " + str(total_notas),
        "",
        "| Categoria | ALTO | MEDIO | BAIXO |",
        "| :--- | :--- | :--- | :--- |",
    ]
    for categoria in CATEGORIAS:
        celulas = [str(contagem[(categoria, severidade)]) for severidade in ORDEM]
        linhas.append("| " + NOMES[categoria] + " | " + " | ".join(celulas) + " |")
    linhas.extend(["", "## Destaques"])
    for categoria in CATEGORIAS:
        linhas.extend(["", "### " + NOMES[categoria]])
        achados = sorted(resultados[categoria]["achados"], key=_ordenar)
        if not achados:
            linhas.append("Nenhum achado.")
        for achado in achados[:top_resumo]:
            linhas.append(_linha(categoria, achado))
    (destino / "resumo.md").write_text("\n".join(linhas) + "\n", encoding="utf-8")

    for categoria in CATEGORIAS:
        dados = resultados[categoria]
        achados = sorted(dados["achados"], key=_ordenar)
        linhas = [
            "# " + NOMES[categoria],
            "",
            "Total: " + str(len(achados)),
            "",
        ]
        if dados["blocos"]:
            linhas.extend("\n".join(dados["blocos"]).split("\n"))
            linhas.append("")
        linhas.extend(["## Achados", ""])
        if not achados:
            linhas.append("Nenhum achado.")
        for achado in achados[:top]:
            linhas.append(_linha(categoria, achado))
        if len(achados) > top:
            linhas.extend(
                [
                    "",
                    "Mais "
                    + str(len(achados) - top)
                    + " itens em detalhes.csv.",
                ]
            )
        (destino / (categoria + ".md")).write_text(
            "\n".join(linhas) + "\n", encoding="utf-8"
        )
