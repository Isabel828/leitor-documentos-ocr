## Leitor de Documentos com OCR

**Extração automática de dados de recibos e notas para planilha**

`Python 3.10+` · `Tesseract OCR 5` · `Pillow` · `pandas` · `Streamlit` · `4 testes automatizados aprovados`

[Instalação](#instalação-e-execução) · [Uso](#formas-de-uso) · [Exemplos](#exemplos-de-entrada-e-saída) · [Regras de extração](#regras-de-extração) · [Testes](#testes-automatizados)

<img src="exemplos/interface.png" alt="Interface web com o recibo lido e os campos extraídos" width="760">

A aplicação lê imagens de recibos e notas com OCR (Tesseract), identifica **empresa**, **CNPJ**, **data** e **valor total** e exporta os dados para uma planilha Excel. Pode ser usada pelo terminal, para processar uma pasta inteira de uma vez, ou por uma interface web em Streamlit, com envio das imagens e download do resultado.

O processamento tem quatro etapas: tratamento da imagem, reconhecimento do texto em português, extração dos campos com expressões regulares e consolidação em tabela.

**Projeto autoral · Isabel Conceição Sousa**

### Sumário

- [Descrição do problema](#descrição-do-problema)
- [Objetivo do sistema](#objetivo-do-sistema)
- [Tecnologias](#tecnologias)
- [Estrutura de pastas](#estrutura-de-pastas)
- [Instalação e execução](#instalação-e-execução)
- [Formas de uso](#formas-de-uso)
- [Fluxo de processamento](#fluxo-de-processamento)
- [Campos extraídos](#campos-extraídos)
- [Exemplos de entrada e saída](#exemplos-de-entrada-e-saída)
- [Regras de extração](#regras-de-extração)
- [Decisões de projeto](#decisões-de-projeto)
- [Testes automatizados](#testes-automatizados)
- [Limitações e próximos passos](#limitações-e-próximos-passos)
- [Segurança e privacidade](#segurança-e-privacidade)

### Descrição do problema

Empresas, escritórios de contabilidade e setores financeiros recebem comprovantes em papel ou em foto e precisam digitar os dados em planilhas para controle de despesas e prestação de contas. A digitação manual consome tempo, gera erros em CNPJs e valores e atrasa o fechamento.

### Objetivo do sistema

- ler imagens de recibos e notas fiscais simples;
- tratar a imagem para melhorar a leitura do OCR;
- identificar empresa, CNPJ, data e valor total;
- padronizar o CNPJ e converter valores no formato brasileiro para número;
- processar vários arquivos de uma vez e gerar uma planilha `.xlsx`;
- oferecer uma interface web simples para quem não usa terminal.

### Tecnologias

| Tecnologia | Versão / configuração |
|---|---|
| Python | 3.10 ou superior |
| Tesseract OCR | 5.x com o pacote de idioma português (`por`) |
| pytesseract | 0.3.10 ou superior |
| Pillow | 10.0 ou superior, para o tratamento da imagem |
| pandas | 2.0 ou superior |
| openpyxl | 3.1 ou superior, para gerar o `.xlsx` |
| Streamlit | 1.30 ou superior, para a interface web |
| pytest | 8.0 ou superior |

### Estrutura de pastas

```
leitor-documentos-ocr/
├── src/
│   ├── extrator.py          # Tratamento da imagem, OCR e extração dos campos
│   ├── main.py              # Processamento em lote e geração da planilha
│   └── app.py               # Interface web (Streamlit)
├── exemplos/
│   ├── gerar_exemplos.py    # Gera os recibos fictícios de teste
│   ├── recibo_1.png         # Recibos fictícios
│   ├── recibo_2.png
│   ├── recibo_3.png
│   └── interface.png        # Captura da interface
├── tests/
│   └── test_extrator.py     # Testes automatizados
├── requirements.txt
└── README.md
```

### Instalação e execução

**Pré-requisitos:** Git, Python 3.10 ou superior e Tesseract OCR com o idioma português.

1. Clonar o repositório

```bash
git clone https://github.com/Isabel828/leitor-documentos-ocr.git
cd leitor-documentos-ocr
```

2. Instalar o Tesseract

| Sistema | Instalação |
|---|---|
| Windows | Instalador em https://github.com/UB-Mannheim/tesseract/wiki (marcar *Portuguese* durante a instalação) |
| Linux (Debian/Ubuntu) | `sudo apt install tesseract-ocr tesseract-ocr-por` |
| macOS | `brew install tesseract tesseract-lang` |

No Windows, se o Tesseract não for encontrado, adicione a pasta de instalação (por exemplo, `C:\Program Files\Tesseract-OCR`) à variável `PATH`.

3. Criar e ativar o ambiente virtual

Windows (PowerShell):

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

Linux/macOS:

```bash
python3 -m venv venv
source venv/bin/activate
```

4. Instalar as dependências

```bash
pip install -r requirements.txt
```

5. Gerar os recibos de exemplo (opcional, já estão no repositório)

```bash
python exemplos/gerar_exemplos.py
```

### Formas de uso

**Processamento em lote pelo terminal**

```bash
cd src
python main.py ../exemplos ../saida/resultado.xlsx
```

O primeiro argumento é a pasta com as imagens (`.png`, `.jpg`, `.jpeg`, `.tif`, `.tiff`, `.bmp`) e o segundo é o arquivo de saída.

**Interface web**

```bash
streamlit run src/app.py
```

Acesse http://localhost:8501, envie uma ou mais imagens, confira os campos extraídos e o texto lido pelo OCR e baixe a planilha.

### Fluxo de processamento

| Etapa | Descrição | Função |
|---|---|---|
| 1. Tratamento | Converte para tons de cinza, ajusta o contraste, amplia imagens com menos de 1.000 px de largura e binariza | `preprocessar()` |
| 2. OCR | Reconhece o texto em português com Tesseract, no modo de bloco único de texto (`--psm 6`) | `ler_texto()` |
| 3. Extração | Identifica os campos com expressões regulares | `extrair_campos()` |
| 4. Exportação | Consolida os resultados em tabela e gera o `.xlsx` | `main.py` e `app.py` |

### Campos extraídos

| Campo | Tipo | Regra / descrição |
|---|---|---|
| `arquivo` | texto | Nome do arquivo processado |
| `empresa` | texto | Primeira linha não vazia do documento |
| `cnpj` | texto | Padronizado no formato `00.000.000/0000-00`; vazio se não encontrado |
| `data` | texto | Primeira data no formato `DD/MM/AAAA` |
| `valor_total` | número | Valor após a palavra TOTAL; sem ela, o maior valor do documento |

### Exemplos de entrada e saída

Os resultados abaixo foram obtidos executando o projeto nos três recibos fictícios do repositório.

**Entrada:** `exemplos/recibo_1.png`

<img src="exemplos/recibo_1.png" alt="Recibo fictício de padaria" width="380">

**Saída do terminal:** `python main.py ../exemplos ../saida/resultado.xlsx`

```
recibo_1.png: PADARIA PAO DOURADO LTDA | 12.345.678/0001-90 | 15/11/2026 | R$ 33.39
recibo_2.png: PAPELARIA ESCOLAR SAO LUIS | 98.765.432/0001-10 | 02/12/2026 | R$ 186.8
recibo_3.png: FARMACIA BEM ESTAR ME | 45.678.901/0001-23 | 20/12/2026 | R$ 84.8

3 documentos salvos em ../saida/resultado.xlsx
```

**Dados extraídos de um documento**

```json
{
  "arquivo": "recibo_1.png",
  "empresa": "PADARIA PAO DOURADO LTDA",
  "cnpj": "12.345.678/0001-90",
  "data": "15/11/2026",
  "valor_total": 33.39
}
```

**Resultado consolidado**

| Arquivo | Empresa | CNPJ | Data | Valor total (R$) |
|---|---|---|---|---|
| recibo_1.png | PADARIA PAO DOURADO LTDA | 12.345.678/0001-90 | 15/11/2026 | 33,39 |
| recibo_2.png | PAPELARIA ESCOLAR SAO LUIS | 98.765.432/0001-10 | 02/12/2026 | 186,80 |
| recibo_3.png | FARMACIA BEM ESTAR ME | 45.678.901/0001-23 | 20/12/2026 | 84,80 |

Nos três documentos de teste, todos os campos foram extraídos corretamente (12 de 12).

### Regras de extração

| Campo | Padrão reconhecido |
|---|---|
| CNPJ | 14 dígitos, com ou sem pontuação (`12.345.678/0001-90` ou `12345678000190`) |
| Data | `DD/MM/AAAA` |
| Valor total | Número no formato brasileiro (`1.234,56`) até 15 caracteres depois de `TOTAL` ou `VALOR TOTAL` |
| Valor de reserva | Sem a palavra TOTAL, o maior valor monetário encontrado no texto |

### Decisões de projeto

| Decisão | Motivo |
|---|---|
| Tratamento da imagem antes do OCR | Contraste, ampliação e binarização aumentam a taxa de acerto do Tesseract em fotos simples |
| Expressões regulares para os campos | Padrões brasileiros de CNPJ, data e valor são bem definidos e dispensam modelos pesados |
| Maior valor como reserva do total | Em comprovantes sem a palavra TOTAL, o total costuma ser o maior valor do documento |
| CNPJ padronizado | Facilita a conferência e o cruzamento com outras bases |
| Separação entre `extrator.py`, `main.py` e `app.py` | A mesma lógica atende o terminal e a interface web e pode ser testada isoladamente |
| Recibos fictícios gerados por script | Permite testar e demonstrar sem expor documentos reais |

### Testes automatizados

```bash
python -m pytest tests
```

Resultado da última execução: **4 testes, 4 aprovados, 0 falhas**.

Os testes rodam automaticamente no GitHub Actions a cada envio de código.

| Teste | O que verifica |
|---|---|
| `test_para_float` | Conversão de `1.234,56` para `1234.56` |
| `test_normalizar_cnpj` | Padronização de CNPJ sem pontuação |
| `test_extrair_campos` | Extração de empresa, CNPJ, data e valor total de um texto completo |
| `test_sem_total_usa_maior_valor` | Uso do maior valor quando não há a palavra TOTAL |

Os testes verificam a extração a partir do texto, sem depender do Tesseract instalado.

### Limitações e próximos passos

**Limitações**

- Fotos tortas, com sombra ou baixa resolução reduzem a qualidade do OCR.
- A empresa é considerada a primeira linha do documento, o que pode falhar em layouts diferentes.
- Não há suporte a PDF nem extração da lista de itens.

**Próximos passos**

- Suporte a arquivos PDF.
- Correção automática de inclinação da imagem.
- Extração dos itens de cada recibo.
- Validação dos campos com um modelo de linguagem (LLM) quando o OCR tiver baixa confiança.
- Integração com n8n para processar comprovantes recebidos por e-mail ou WhatsApp.

### Segurança e privacidade

- Todo o processamento é local: as imagens não são enviadas para serviços externos.
- Os recibos do repositório são fictícios; nenhum documento ou CNPJ real é versionado.
- A pasta `saida/`, com as planilhas geradas, está no `.gitignore`.

### Autora

Isabel Conceição Sousa · Engenharia da Computação (UFMA) · Especialização em Ciência de Dados e IA
[LinkedIn](https://www.linkedin.com/in/isabel-sousa-49b588197) · [GitHub](https://github.com/Isabel828)

### Licença

Distribuído sob a licença MIT. Veja o arquivo [LICENSE](LICENSE).
