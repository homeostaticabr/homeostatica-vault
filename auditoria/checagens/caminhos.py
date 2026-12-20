"""Simulacao dos Pacotes de Leitura definidos em 00.01_Agentes.md."""

from notas import WIKI, resolver

DOCUMENTO = "00_Nucleo/00.01_Agentes.md"


def verificar(notas, idx, regras, raiz):
    achados = []
    blocos = []
    documento = next((nota for nota in notas if nota.rel == DOCUMENTO), None)

    if documento is None:
        achados.append(("ALTO", "PACK_AUSENTE", DOCUMENTO, 0, ""))
        return achados, blocos

    linhas_tabela = []
    for linha in documento.linhas:
        if not linha.startswith("|") or "01.01_Identidade" not in linha:
            continue
        celulas = [celula.strip() for celula in linha.strip("|").split("|")]
        papel = celulas[0]
        for coluna, celula in enumerate(celulas[1:], 2):
            resolvidos = set()
            for achado in WIKI.finditer(celula):
                encontrados = resolver(achado.group(1), idx)
                if not encontrados:
                    achados.append(
                        (
                            "ALTO",
                            "PACK_LINK_QUEBRADO",
                            DOCUMENTO,
                            0,
                            papel + " -> " + achado.group(1),
                        )
                    )
                resolvidos |= encontrados
            for rel in sorted(resolvidos):
                # nota.rel e relativo a raiz (sem barra inicial), por isso testamos startswith
                if rel.startswith("99_Arquivo/") or "/99_Arquivo/" in rel:
                    achados.append(
                        ("MEDIO", "PACK_ISOLAMENTO", DOCUMENTO, 0, papel + " -> " + rel)
                    )
                if (rel.startswith("01_Estrategia/") or "/01_Estrategia/" in rel) and (
                    "Atendimento" in papel or "Financeiro" in papel
                ):
                    achados.append(
                        ("MEDIO", "PACK_ESTRATEGIA", DOCUMENTO, 0, papel + " -> " + rel)
                    )
            tamanho = sum(len(nota.texto) for nota in notas if nota.rel in resolvidos)
            if tamanho > regras["limiares"]["max_chars_pacote"]:
                achados.append(
                    (
                        "MEDIO",
                        "PACK_PESADO",
                        DOCUMENTO,
                        0,
                        papel + ": " + str(tamanho) + " caracteres",
                    )
                )
            if resolvidos:
                linhas_tabela.append(
                    "| "
                    + papel
                    + " | col "
                    + str(coluna)
                    + " | "
                    + str(len(resolvidos))
                    + " | "
                    + str(tamanho)
                    + " |"
                )

    blocos.append("## Pacotes de leitura simulados")
    blocos.append("")
    blocos.append("| Papel | Coluna | Arquivos | Caracteres |")
    blocos.append("| :--- | :--- | :--- | :--- |")
    blocos.extend(linhas_tabela)
    return achados, blocos
