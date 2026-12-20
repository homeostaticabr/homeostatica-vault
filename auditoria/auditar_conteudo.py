#!/usr/bin/env python3
"""
Auditoria deterministica de conteudo editorial e audiovisual da Homeostatica.

Por que este script existe:
Validar roteiros, eBooks, capitulos de livros, planejamentos e dossies B2H
localmente sem consumir tokens de LLM, garantindo zero travessoes, paridade
de slides one-page, ausencia de vetos regulatorios e consistencia bibliografica.

Uso:
  python3 auditoria/auditar_conteudo.py                    # audita pastas 03.2.04, 03.2.06 e 03.2.07
  python3 auditoria/auditar_conteudo.py <caminho_arquivo>  # audita um arquivo especifico
  python3 auditoria/auditar_conteudo.py --dossies          # audita tambem os 15 textos em 03.2.03
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Vetos absolutos definidos em 01.12_Regulatorio.md
VETOS_REGULATORIOS = [
    r"\bprotocolo cl[ií]nico\b",
    r"liberar traumas armazenados",
    r"5,5\s*rpm",
    r"batidas binaurais",
    r"meridianos eft",
    r"ativar vago ventral",
    r"reverter desligamento dorsal",
]

# Vetos de posicionamento definidos em 01.12_Regulatorio.md e 02.04_DiretrizDeComunicacao.md
# Por que existem: impedir claims absolutos de validacao clinica do metodo ou linguagem academica defensiva.
VETOS_POSICIONAMENTO = [
    r"\bcomprovad[oa]s?\b",
    r"\bcomprovar\b",
    r"\bcomprova[cç][aã]o\b",
    r"\brigor cl[ií]nico\b",
    r"\brigor cient[ií]fico\b",
    r"\brevis[aã]o completa\b",
    r"\bmapa cient[ií]fico completo\b",
    r"\baprofundamento enciclop[ée]dico\b",
    r"\bvalida[cç][aã]o cl[ií]nica\b",
    r"\blastro cient[ií]fico\b",
]

IGNORAR_ARQUIVOS = {
    "03.2.06.01_PlanoConteudo.md",
    "03.2.06.02_CuradoriaB2H.md",
    "03.2.06.03_CuradoriaGeral.md",
    "03.2.06.04_PromptAgente.md",
    "03.2.08.01_PlaybookDossies.md",
    "01.12_Regulatorio.md",
    "00.05_Decisoes.md",
    "01.02_Core.md",
    "02.04_DiretrizDeComunicacao.md",
}


def verificar_arquivo(path: Path) -> list[str]:
    """Executa checagens deterministicas em um arquivo Markdown de conteudo."""
    erros: list[str] = []
    texto = path.read_text(encoding="utf-8")
    linhas = texto.splitlines()

    # 1. Proibicao de travessoes (U+2014 e U+2013) em todo material novo
    # Excecao: referencias Vancouver de paginas/DOIs em 03.2.03 podem conter meia-risca
    eh_dossie = "03.2.03_TextosDasEmocoes" in str(path)
    if not eh_dossie:
        for idx, linha in enumerate(linhas, 1):
            if "\u2014" in linha or "\u2013" in linha:
                erros.append(f"L{idx}: Contem travessao proibido (U+2014 ou U+2013).")

    # 2. Vetos regulatorios e de posicionamento (ignora arquivos de regras que citam vetos)
    if path.name not in IGNORAR_ARQUIVOS:
        texto_lower = texto.lower()
        for padrao in VETOS_REGULATORIOS:
            if re.search(padrao, texto_lower):
                erros.append(f"Veto regulatorio detectado pelo padrao: {padrao}")
        if not eh_dossie:
            for padrao in VETOS_POSICIONAMENTO:
                if re.search(padrao, texto_lower):
                    erros.append(f"Veto de posicionamento detectado pelo padrao: {padrao}")

    # 3. Checagens especificas para roteiros de videoaula
    is_roteiro = (
        "tipo: roteiro-videoaula" in texto
        or (
            "03.2.04_RoteirosDeVideo" in str(path)
            and "## Parte 1:" in texto
            and "## Parte 2:" in texto
        )
    )
    if is_roteiro:
        if "## Parte 1:" not in texto or "## Parte 2:" not in texto:
            erros.append("Roteiro sem divisao explicita '## Parte 1:' e '## Parte 2:'.")
        if "(Pausa respiratória)" not in texto:
            erros.append("Roteiro sem marcacoes de '(Pausa respiratória)'.")
        if "**" not in texto.split("## Parte 2:")[0]:
            erros.append("Teleprompter (Parte 1) sem destaques em negrito para slides one-page.")

        # Regra permanente: zero "dossie" nos slides e teto de mencoes no teleprompter
        if "## Parte 1:" in texto and "## Parte 2:" in texto:
            parte_1 = texto.split("## Parte 1:", 1)[1].split("## Parte 2:", 1)[0]
            parte_2 = texto.split("## Parte 2:", 1)[1]
            if re.search(r"\bdossi[eê]s?\b", parte_2, re.IGNORECASE):
                erros.append("Slides (Parte 2) contem a palavra proibida 'dossie'.")
            qtd_dossie = len(re.findall(r"\bdossi[eê]s?\b", parte_1, re.IGNORECASE))
            if "03.2.04.02_ProfissionaisSaude" in str(path) and qtd_dossie > 4:
                erros.append(
                    f"Teleprompter B2H excedeu o teto de mencoes ao Dossie ({qtd_dossie} > 4: 1 abertura + ate 3 no corpo)."
                )
            if "03.2.04.03_PublicoGeral" in str(path) and qtd_dossie > 0:
                erros.append(
                    f"Teleprompter B2C nao deve mencionar Dossie ({qtd_dossie} ocorrencias)."
                )

        marcadores_texto = [int(n) for n in re.findall(r"\[SLIDE\s+(\d+)", texto)]
        titulos_parte2 = [int(n) for n in re.findall(r"^###\s+Slide\s+(\d+)", texto, re.MULTILINE)]
        if marcadores_texto != titulos_parte2:
            erros.append(
                f"Descompasso entre [SLIDE XX] na Parte 1 ({marcadores_texto}) "
                f"e ### Slide XX na Parte 2 ({titulos_parte2})."
            )

        # Verifica se o roteiro usou algum relato reservado a [LIVRO_CASES]
        relatos_dir = ROOT / "03_Operacional/03.4_Marketing/03.4.02_Relatos"
        if relatos_dir.is_dir():
            texto_norm = re.sub(r"\s+", " ", texto).lower()
            for rel_arq in relatos_dir.rglob("*.md"):
                blocos = re.split(r"^###\s+", rel_arq.read_text(encoding="utf-8"), flags=re.MULTILINE)
                for bloco in blocos[1:]:
                    if bloco.startswith("[LIVRO_CASES]"):
                        linhas_b = bloco.splitlines()
                        corpo_b = re.sub(r"\s+", " ", " ".join(linhas_b[1:])).strip().lower()
                        # Compara trecho caracteristico de 70 chars do relato reservado
                        if len(corpo_b) >= 70 and corpo_b[:70] in texto_norm:
                            erros.append(
                                f"Relato reservado [LIVRO_CASES] detectado no roteiro: {linhas_b[0]}"
                            )

    # 4. Checagens especificas para Dossies B2H (03.2.03_TextosDasEmocoes e 03.2.08_Dossies)
    eh_dossie_final = (
        eh_dossie and path.name not in {"00_ReferenciasCientificas.md", "03.2.03.00_mapa.md"}
    ) or (
        path.name not in IGNORAR_ARQUIVOS
        and bool(re.search(r"^tipo:\s*dossie-cientifico\b", texto, re.MULTILINE))
    )
    if eh_dossie_final:
        if "não é entregue diretamente a usuários finais" in texto or "not delivered directly to end users" in texto:
            erros.append(
                "AVISO PREPARO B2H: Ainda contem cabecalho interno "
                "'nao e entregue diretamente a usuarios finais'."
            )
        if "## 8. Referências Científicas" in texto:
            parte_corpo, parte_refs = texto.split("## 8. Referências Científicas", 1)
            # Em 03.2.08_Dossies, limita a busca de referencias definidas antes da Secao 9
            if "## 9." in parte_refs:
                parte_refs = parte_refs.split("## 9.", 1)[0]
            refs_definidas = set(
                int(n) for n in re.findall(r"^\s*(\d+)\.\s+", parte_refs, re.MULTILINE)
            )
            # Busca citacoes numericas simples (1) ou (1, 2), ignorando anos (>= 1900)
            # e enumeracoes inline do tipo "(1) **..." ou "(1) texto" no inicio de lista.
            citacoes = set()
            for m_cit in re.finditer(r"\((\d+(?:\s*,\s*\d+)*)\)", parte_corpo):
                depois = parte_corpo[m_cit.end():m_cit.end() + 4]
                if re.match(r"\s+\*\*", depois):
                    continue
                for num in m_cit.group(1).split(","):
                    val = int(num.strip())
                    if val < 1900:
                        citacoes.add(val)
            faltantes = sorted(citacoes - refs_definidas)
            if faltantes:
                erros.append(f"Citacoes sem referencia correspondente na Secao 8: {faltantes}")

    return erros


def coletar_alvos(args: list[str]) -> list[Path]:
    """Coleta arquivos alvo por argumento CLI ou varredura padrao."""
    incluir_dossies = "--dossies" in args
    caminhos_cli = [Path(a) for a in args if not a.startswith("--")]
    if caminhos_cli:
        alvos: list[Path] = []
        for c in caminhos_cli:
            p = c if c.is_absolute() else ROOT / c
            if p.is_file():
                alvos.append(p)
            elif p.is_dir():
                alvos.extend(sorted(p.rglob("*.md")))
        return alvos

    pastas = [
        ROOT / "03_Operacional/03.2_ProdutoConteudo/03.2.04_RoteirosDeVideo",
        ROOT / "03_Operacional/03.2_ProdutoConteudo/03.2.06_PlanejamentoDeConteudo",
        ROOT / "03_Operacional/03.2_ProdutoConteudo/03.2.07_LivrosEEbooks",
        ROOT / "03_Operacional/03.2_ProdutoConteudo/03.2.08_Dossies",
    ]
    if incluir_dossies:
        pastas.append(ROOT / "03_Operacional/03.2_ProdutoConteudo/03.2.03_TextosDasEmocoes")

    alvos = []
    for base in pastas:
        if base.is_file():
            alvos.append(base)
        elif base.is_dir():
            alvos.extend(sorted(base.rglob("*.md")))
    return alvos


def main() -> int:
    alvos = coletar_alvos(sys.argv[1:])
    total_erros = 0
    for arq in alvos:
        if arq.stat().st_size == 0:
            continue
        erros = verificar_arquivo(arq)
        if erros:
            rel = arq.relative_to(ROOT)
            print(f"\n[PENDENTE] {rel}")
            for e in erros:
                print(f"  - {e}")
            total_erros += len(erros)

    print(f"\nResumo: {len(alvos)} arquivos verificados, {total_erros} apontamentos.")
    return 1 if total_erros > 0 else 0


if __name__ == "__main__":
    raise SystemExit(main())
