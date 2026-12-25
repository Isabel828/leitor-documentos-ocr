"""Interface web: envie imagens de recibos e baixe a planilha com os dados extraídos.

Rodar:  streamlit run src/app.py
"""
import io

import pandas as pd
import streamlit as st
from PIL import Image

from extrator import extrair_campos, ler_texto

st.set_page_config(page_title="Leitor de Documentos com OCR", page_icon=":page_facing_up:")
st.title("Leitor de Documentos com OCR")
st.write("Envie fotos ou imagens de recibos e notas. O sistema lê o texto com **Tesseract** "
         "e extrai **empresa, CNPJ, data e valor total** para uma planilha.")

arquivos = st.file_uploader("Imagens", type=["png", "jpg", "jpeg"], accept_multiple_files=True)

if arquivos:
    linhas = []
    for arq in arquivos:
        img = Image.open(arq)
        with st.spinner(f"Lendo {arq.name}..."):
            doc = extrair_campos(ler_texto(img), arq.name)
        linhas.append(doc.resumo())
        with st.expander(arq.name):
            col1, col2 = st.columns(2)
            col1.image(img, use_container_width=True)
            col2.json(doc.resumo())
            col2.text_area("Texto lido pelo OCR", doc.texto, height=180)

    tabela = pd.DataFrame(linhas)
    st.subheader("Resultado")
    st.dataframe(tabela, use_container_width=True)

    buffer = io.BytesIO()
    tabela.to_excel(buffer, index=False)
    st.download_button("Baixar planilha (.xlsx)", buffer.getvalue(), "documentos.xlsx")
