## Leitor de Documentos com OCR

Aplicação em Python que lê imagens de recibos e notas com OCR (Tesseract), extrai automaticamente
empresa, CNPJ, data e valor total e exporta os dados para uma planilha Excel. Inclui uma interface web em Streamlit
para envio das imagens e download do resultado.

<img src="exemplos/recibo_1.png" alt="Exemplo de recibo fictício" width="380">

### Contexto

A digitação manual de dados de comprovantes em planilhas consome tempo e gera erros. Este projeto automatiza
essa etapa: a imagem é tratada, o texto é reconhecido e os campos relevantes são identificados e organizados.

### Fluxo de processamento

| Etapa | Descrição | Função |
|---|---|---|
| Pré-processamento | Conversão para tons de cinza, ajuste de contraste, ampliação e binarização | `preprocessar()` |
| OCR | Reconhecimento do texto em português com Tesseract | `ler_texto()` |
| Extração | Identificação de CNPJ, data e valor total com expressões regulares | `extrair_campos()` |
| Exportação | Consolidação em tabela e geração do arquivo `.xlsx` | `main.py`, `app.py` |

### Resultados

Nos três recibos de exemplo, todos os campos (empresa, CNPJ, data e valor total) foram extraídos corretamente.

| Arquivo | Empresa | CNPJ | Data | Valor total |
|---|---|---|---|---|
| recibo_1.png | PADARIA PAO DOURADO LTDA | 12.345.678/0001-90 | 15/11/2026 | 33,39 |
| recibo_2.png | PAPELARIA ESCOLAR SAO LUIS | 98.765.432/0001-10 | 02/12/2026 | 186,80 |
| recibo_3.png | FARMACIA BEM ESTAR ME | 45.678.901/0001-23 | 20/12/2026 | 84,80 |

Os recibos de exemplo são fictícios e gerados pelo script `exemplos/gerar_exemplos.py`.

### Tecnologias

Python · Tesseract OCR (pytesseract) · Pillow · pandas · openpyxl · Streamlit · pytest

### Execução

1. Instale o Tesseract com o pacote de idioma português
   - Windows: instalador disponível em https://github.com/UB-Mannheim/tesseract/wiki (selecionar *Portuguese*)
   - Linux: `sudo apt install tesseract-ocr tesseract-ocr-por`
2. Instale as dependências
   ```bash
   pip install -r requirements.txt
   ```
3. Gere os recibos de exemplo (opcional)
   ```bash
   python exemplos/gerar_exemplos.py
   ```
4. Processamento em lote pelo terminal
   ```bash
   cd src
   python main.py ../exemplos ../saida/resultado.xlsx
   ```
5. Interface web
   ```bash
   streamlit run src/app.py
   ```

### Testes

```bash
python -m pytest tests
```

Os testes cobrem a conversão de valores monetários, a formatação de CNPJ e a extração dos campos.

### Estrutura

```
leitor-documentos-ocr/
├── src/
│   ├── extrator.py   # pré-processamento, OCR e extração dos campos
│   ├── main.py       # processamento em lote e geração da planilha
│   └── app.py        # interface web (Streamlit)
├── exemplos/         # recibos fictícios e script gerador
├── tests/            # testes automatizados
└── requirements.txt
```

### Evoluções previstas

- Suporte a arquivos PDF
- Extração da lista de itens de cada recibo
- Validação dos campos com um modelo de linguagem (LLM) nos casos de baixa confiança do OCR
- Integração com n8n para processar comprovantes recebidos por e-mail ou WhatsApp

### Autora

Isabel Conceição Sousa · Engenharia da Computação (UFMA) · Ciência de Dados e IA
[LinkedIn](https://www.linkedin.com/in/isabel-sousa-49b588197) · [GitHub](https://github.com/Isabel828)
