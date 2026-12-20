#!/usr/bin/env python3
"""Gera o reference.pptx de apresentacao (PPTX) com a identidade do cofre.

Pega o modelo padrao do Pandoc e reescreve tema (fontes e cores) e o fundo
do slide mestre, sem depender de python-pptx.

Uso: python3 tools/referencia-pptx.py
Saida: styles/referencia.pptx
"""
import re
import shutil
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "styles" / "referencia.pptx"
PANDOC = Path.home() / ".local/bin/pandoc"

# Paleta oficial (design-tokens.css)
AZUL = "121C4F"
AZUL2 = "2C3B8E"
MARROM = "392E22"
CREME = "F6F1E7"
BEIGE = "FAF7F2"
OURO = "EDC967"
AREIA = "E9DFC8"

FONTE_TITULO = "Cormorant Garamond"
FONTE_TEXTO = "Public Sans"


def extrair_modelo(destino: Path) -> None:
    with destino.open("wb") as f:
        subprocess.run(
            [str(PANDOC), "--print-default-data-file", "reference.pptx"],
            stdout=f,
            check=True,
        )


def trocar_cores(xml: str) -> str:
    cores = {
        "dk1": AZUL,
        "lt1": BEIGE,
        "dk2": MARROM,
        "lt2": CREME,
        "accent1": OURO,
        "accent2": AZUL2,
        "accent3": AREIA,
        "accent4": "8A7A9B",
        "accent5": "14572A",
        "accent6": "A24444",
    }

    def substitui(m: re.Match) -> str:
        nome, corpo = m.group(1), m.group(2)
        cor = cores.get(nome)
        if not cor:
            return m.group(0)
        if "<a:sysClr" in corpo:
            novo = f'<a:srgbClr val="{cor}"/>'
        else:
            novo = re.sub(r'<a:srgbClr val="[0-9A-Fa-f]{6}"\s*/>', f'<a:srgbClr val="{cor}"/>', corpo, count=1)
        return f"<a:{nome}>{novo}</a:{nome}>"

    return re.sub(r"<a:(dk1|lt1|dk2|lt2|accent[1-6])>(.*?)</a:\1>", substitui, xml, flags=re.S)


def trocar_fontes(xml: str) -> str:
    xml = re.sub(
        r"<a:majorFont><a:latin typeface=\"[^\"]*\"",
        f'<a:majorFont><a:latin typeface="{FONTE_TITULO}"',
        xml,
        count=1,
    )
    xml = re.sub(
        r"<a:minorFont><a:latin typeface=\"[^\"]*\"",
        f'<a:minorFont><a:latin typeface="{FONTE_TEXTO}"',
        xml,
        count=1,
    )
    return xml


def trocar_fundo(xml: str) -> str:
    if "<p:bg>" in xml:
        return xml
    fundo = (
        f'<p:bg><p:bgPr><a:solidFill><a:srgbClr val="{BEIGE}"/></a:solidFill>'
        "<a:effectLst/></p:bgPr></p:bg>"
    )
    return xml.replace("<p:cSld>", f"<p:cSld>{fundo}", 1)


def processar() -> None:
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp)
        base = tmp / "base.pptx"
        novo = tmp / "novo.pptx"
        extrair_modelo(base)

        with zipfile.ZipFile(base) as origem, zipfile.ZipFile(novo, "w", zipfile.ZIP_DEFLATED) as destino:
            for item in origem.infolist():
                dados = origem.read(item.filename)
                if re.fullmatch(r"ppt/theme/theme\d+\.xml", item.filename):
                    xml = trocar_fontes(trocar_cores(dados.decode("utf8")))
                    dados = xml.encode("utf8")
                elif re.fullmatch(r"ppt/slideMasters/slideMaster\d+\.xml", item.filename):
                    dados = trocar_fundo(dados.decode("utf8")).encode("utf8")
                destino.writestr(item, dados)

        SAIDA.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(novo, SAIDA)
        print(f"OK    {SAIDA}")


if __name__ == "__main__":
    sys.exit(processar())
