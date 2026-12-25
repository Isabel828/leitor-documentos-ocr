import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from extrator import extrair_campos, para_float, normalizar_cnpj  # noqa: E402

TEXTO = """PADARIA PAO DOURADO LTDA
CNPJ: 12.345.678/0001-90
Data: 15/11/2026
Pao frances 10un 8,50
VALOR TOTAL R$ 33,39
"""


def test_para_float():
    assert para_float("1.234,56") == 1234.56


def test_normalizar_cnpj():
    assert normalizar_cnpj("12345678000190") == "12.345.678/0001-90"


def test_extrair_campos():
    doc = extrair_campos(TEXTO, "teste.png")
    assert doc.empresa == "PADARIA PAO DOURADO LTDA"
    assert doc.cnpj == "12.345.678/0001-90"
    assert doc.data == "15/11/2026"
    assert doc.valor_total == 33.39


def test_sem_total_usa_maior_valor():
    doc = extrair_campos("LOJA X\nItem 10,00\nItem 25,50\n")
    assert doc.valor_total == 25.50
