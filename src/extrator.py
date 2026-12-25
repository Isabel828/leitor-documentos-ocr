"""Extração de campos de recibos e notas a partir de imagens, usando OCR (Tesseract)."""
from __future__ import annotations

import re
from dataclasses import dataclass, asdict
from pathlib import Path

from PIL import Image, ImageOps
import pytesseract

# Padrões dos campos que queremos encontrar no texto lido pelo OCR
RE_CNPJ = re.compile(r"\b(\d{2}\.?\d{3}\.?\d{3}/?\d{4}-?\d{2})\b")
RE_DATA = re.compile(r"\b(\d{2}/\d{2}/\d{4})\b")
RE_TOTAL = re.compile(r"(?:VALOR\s+)?TOTAL[^\d]{0,15}(\d{1,3}(?:\.\d{3})*,\d{2})", re.IGNORECASE)
RE_VALOR = re.compile(r"\b(\d{1,3}(?:\.\d{3})*,\d{2})\b")


@dataclass
class Documento:
    arquivo: str
    empresa: str | None
    cnpj: str | None
    data: str | None
    valor_total: float | None
    texto: str

    def resumo(self) -> dict:
        d = asdict(self)
        d.pop("texto")
        return d


def preprocessar(imagem: Image.Image) -> Image.Image:
    """Melhora a imagem para o OCR: tons de cinza, contraste e binarização."""
    cinza = ImageOps.grayscale(imagem)
    cinza = ImageOps.autocontrast(cinza)
    if cinza.width < 1000:  # imagens pequenas são ampliadas para o OCR ler melhor
        fator = 1000 / cinza.width
        cinza = cinza.resize((int(cinza.width * fator), int(cinza.height * fator)))
    return cinza.point(lambda p: 255 if p > 150 else 0)


def ler_texto(imagem: Image.Image, idioma: str = "por") -> str:
    """Executa o Tesseract na imagem já tratada."""
    return pytesseract.image_to_string(preprocessar(imagem), lang=idioma, config="--psm 6")


def para_float(valor_br: str) -> float:
    """Converte '1.234,56' em 1234.56."""
    return float(valor_br.replace(".", "").replace(",", "."))


def normalizar_cnpj(cnpj: str) -> str:
    digitos = re.sub(r"\D", "", cnpj)
    return f"{digitos[:2]}.{digitos[2:5]}.{digitos[5:8]}/{digitos[8:12]}-{digitos[12:]}"


def extrair_campos(texto: str, arquivo: str = "") -> Documento:
    """Encontra empresa, CNPJ, data e valor total no texto do OCR."""
    linhas = [l.strip() for l in texto.splitlines() if l.strip()]
    empresa = linhas[0] if linhas else None

    cnpj = RE_CNPJ.search(texto)
    data = RE_DATA.search(texto)

    total = RE_TOTAL.search(texto)
    if total:
        valor = para_float(total.group(1))
    else:  # sem a palavra TOTAL, usa o maior valor encontrado
        valores = [para_float(v) for v in RE_VALOR.findall(texto)]
        valor = max(valores) if valores else None

    return Documento(
        arquivo=arquivo,
        empresa=empresa,
        cnpj=normalizar_cnpj(cnpj.group(1)) if cnpj else None,
        data=data.group(1) if data else None,
        valor_total=valor,
        texto=texto,
    )


def processar_arquivo(caminho: str | Path) -> Documento:
    caminho = Path(caminho)
    with Image.open(caminho) as img:
        texto = ler_texto(img)
    return extrair_campos(texto, caminho.name)
