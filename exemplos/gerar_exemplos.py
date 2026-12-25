"""Gera recibos FICTÍCIOS para testar o projeto (nenhum dado real)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

FONTE = "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"

RECIBOS = [
    ("PADARIA PAO DOURADO LTDA", "12.345.678/0001-90", "15/11/2026",
     [("Pao frances 10un", "8,50"), ("Leite integral 1L", "5,99"), ("Cafe 500g", "18,90")], "33,39"),
    ("PAPELARIA ESCOLAR SAO LUIS", "98.765.432/0001-10", "02/12/2026",
     [("Caderno 10 materias", "32,00"), ("Caneta azul cx", "24,90"), ("Mochila", "129,90")], "186,80"),
    ("FARMACIA BEM ESTAR ME", "45.678.901/0001-23", "20/12/2026",
     [("Vitamina C", "29,90"), ("Protetor solar", "54,90")], "84,80"),
]


def desenhar(empresa, cnpj, data, itens, total, destino):
    try:
        fonte = ImageFont.truetype(FONTE, 26)
    except OSError:
        fonte = ImageFont.load_default()
    img = Image.new("RGB", (760, 140 + 46 * (len(itens) + 6)), "white")
    d = ImageDraw.Draw(img)
    y = 40
    for linha in [empresa, f"CNPJ: {cnpj}", f"Data: {data}", "-" * 40]:
        d.text((40, y), linha, fill="black", font=fonte); y += 46
    for nome, preco in itens:
        d.text((40, y), f"{nome:<26}{preco:>10}", fill="black", font=fonte); y += 46
    d.text((40, y), "-" * 40, fill="black", font=fonte); y += 46
    d.text((40, y), f"{'VALOR TOTAL R$':<26}{total:>10}", fill="black", font=fonte)
    img.save(destino)


if __name__ == "__main__":
    pasta = Path(__file__).parent
    for i, r in enumerate(RECIBOS, 1):
        desenhar(*r, pasta / f"recibo_{i}.png")
    print("Recibos fictícios gerados em", pasta)
