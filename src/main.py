"""Processa todas as imagens de uma pasta e salva os dados numa planilha.

Uso:  python src/main.py exemplos saida/resultado.xlsx
"""
import sys
from pathlib import Path

import pandas as pd

from extrator import processar_arquivo

EXTENSOES = {".png", ".jpg", ".jpeg", ".tif", ".tiff", ".bmp"}


def main(pasta: str = "exemplos", destino: str = "saida/resultado.xlsx") -> pd.DataFrame:
    arquivos = sorted(p for p in Path(pasta).iterdir() if p.suffix.lower() in EXTENSOES)
    if not arquivos:
        print(f"Nenhuma imagem encontrada em {pasta}")
        return pd.DataFrame()

    linhas = []
    for arq in arquivos:
        doc = processar_arquivo(arq)
        linhas.append(doc.resumo())
        print(f"{arq.name}: {doc.empresa} | {doc.cnpj} | {doc.data} | R$ {doc.valor_total}")

    tabela = pd.DataFrame(linhas)
    Path(destino).parent.mkdir(parents=True, exist_ok=True)
    tabela.to_excel(destino, index=False)
    print(f"\n{len(tabela)} documentos salvos em {destino}")
    return tabela


if __name__ == "__main__":
    main(*sys.argv[1:])
