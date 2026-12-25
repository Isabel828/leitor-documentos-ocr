# 🧾 Leitor de Documentos com OCR

Sistema em **Python** que lê imagens de **recibos e notas** com **OCR (Tesseract)**, extrai automaticamente
**empresa, CNPJ, data e valor total** e salva tudo numa **planilha Excel**. Inclui uma **interface web em Streamlit**
para enviar as imagens e baixar o resultado.

> Projeto de portfólio que nasceu da minha experiência com Tesseract em um projeto de chatbot,
> agora aplicada a um problema comum: digitar à mão dados de comprovantes em planilhas.

![Exemplo de recibo fictício](exemplos/recibo_1.png)

---

## 🎯 Problema e solução

**Problema:** empresas e pessoas perdem tempo copiando dados de recibos para planilhas, e isso gera erros de digitação.

**Solução:** o sistema lê a imagem, reconhece o texto e encontra os campos importantes sozinho.

| Etapa | O que acontece | Onde está no código |
|---|---|---|
| 1. Pré-processamento | A imagem vira tons de cinza, ganha contraste, é ampliada e binarizada para o OCR ler melhor | `preprocessar()` |
| 2. OCR | O Tesseract lê o texto em português | `ler_texto()` |
| 3. Extração | Expressões regulares encontram CNPJ, data e valor total | `extrair_campos()` |
| 4. Saída | Os dados vão para uma tabela e são salvos em `.xlsx` | `main.py` / `app.py` |

## ✅ Resultado nos exemplos

Nos 3 recibos de exemplo, o sistema extraiu corretamente **todos os campos (empresa, CNPJ, data e valor)**:

| Arquivo | Empresa | CNPJ | Data | Valor total |
|---|---|---|---|---|
| recibo_1.png | PADARIA PAO DOURADO LTDA | 12.345.678/0001-90 | 15/11/2026 | 33,39 |
| recibo_2.png | PAPELARIA ESCOLAR SAO LUIS | 98.765.432/0001-10 | 02/12/2026 | 186,80 |
| recibo_3.png | FARMACIA BEM ESTAR ME | 45.678.901/0001-23 | 20/12/2026 | 84,80 |

> Os recibos de exemplo são **fictícios**, gerados pelo script `exemplos/gerar_exemplos.py`. Nenhum dado real é usado.

## 🛠️ Tecnologias

- **Python 3**
- **Tesseract OCR** + `pytesseract`
- **Pillow** (tratamento de imagem)
- **pandas** + **openpyxl** (planilha)
- **Streamlit** (interface web)
- **pytest** (testes automatizados)

## ▶️ Como rodar

1. Instale o Tesseract com o idioma português:
   - **Windows:** baixe o instalador em https://github.com/UB-Mannheim/tesseract/wiki e marque *Portuguese*
   - **Linux:** `sudo apt install tesseract-ocr tesseract-ocr-por`
2. Instale as bibliotecas:
   ```bash
   pip install -r requirements.txt
   ```
3. Gere os recibos de exemplo (opcional):
   ```bash
   python exemplos/gerar_exemplos.py
   ```
4. **Pelo terminal**, processando uma pasta inteira:
   ```bash
   cd src
   python main.py ../exemplos ../saida/resultado.xlsx
   ```
5. **Pela interface web:**
   ```bash
   streamlit run src/app.py
   ```

## 🧪 Testes

```bash
python -m pytest tests
```

Os testes verificam a conversão de valores (`1.234,56` → `1234.56`), a formatação do CNPJ e a extração dos campos.

## 📁 Estrutura

```
leitor-documentos-ocr/
├── src/
│   ├── extrator.py   # pré-processamento, OCR e extração dos campos
│   ├── main.py       # processa uma pasta e gera a planilha
│   └── app.py        # interface web em Streamlit
├── exemplos/         # recibos fictícios e o script que os gera
├── tests/            # testes com pytest
└── requirements.txt
```

## 🚀 Próximos passos

- Ler arquivos **PDF**, além de imagens
- Extrair também a **lista de itens** de cada recibo
- Usar um **modelo de IA (LLM)** para conferir os campos quando o OCR tiver dúvida
- Integrar com **n8n** para processar comprovantes recebidos por e-mail ou WhatsApp

## 👩‍💻 Autora

**Isabel Conceição Sousa**: Engenharia da Computação (UFMA) · Ciência de Dados e IA
[LinkedIn](https://www.linkedin.com/in/isabel-sousa-49b588197) · [GitHub](https://github.com/Isabel828)
