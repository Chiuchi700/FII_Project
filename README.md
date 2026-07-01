# 📊 FII Analyzer

Pipeline de ingestão e preparação de Relatórios Gerenciais de Fundos Imobiliários (FIIs) publicados na B3/FNET.

O projeto automatiza todo o processo de localização, validação e download dos relatórios gerenciais mais recentes dos FIIs, organizando os documentos por competência e gerando um catálogo de metadados que servirá como base para futuras etapas de análise automatizada.

---

# Objetivos

Este projeto faz parte da construção de um analisador automatizado de FIIs utilizando Inteligência Artificial.

A arquitetura foi pensada para evoluir em etapas:

- ✅ Buscar relatórios gerenciais automaticamente
- ✅ Validar versões duplicadas
- ✅ Baixar somente o relatório mais recente
- ✅ Organizar os PDFs por competência
- ✅ Gerar catálogo dos documentos
- 🔜 Extração automática de texto
- 🔜 Extração de indicadores financeiros
- 🔜 Comparação entre competências
- 🔜 Geração automática de insights utilizando LLMs

---

# Funcionalidades

Atualmente o projeto realiza:

- Consulta automática na B3/FNET
- Busca por ticker dos FIIs
- Filtragem apenas de Relatórios Gerenciais
- Validação de múltiplas versões do mesmo relatório
- Download somente da versão mais recente
- Decodificação automática do Base64 retornado pelo FNET
- Organização dos PDFs por competência
- Geração de catálogo CSV contendo os metadados dos documentos

---

# Estrutura do Projeto

```text
FII_Project/

├── config/
│   └── fiis.yaml
│
├── data/
│   ├── metadata/
│   │   └── reports.csv
│   │
│   └── raw/
│       └── pdfs/
│           ├── 2026-05/
│           ├── 2026-06/
│           └── ...
│
├── src/
│
│   ├── clients/
│   │   ├── b3_client.py
│   │   └── http_client.py
│   │
│   ├── ingestion/
│   │   ├── pdf_downloader.py
│   │   ├── pdf_link_extractor.py
│   │   └── report_catalog.py
│   │
│   ├── processing/
│   │   ├── compare_reports.py
│   │   └── extract_text.py
│   │
│   ├── utils/
│   │   ├── date_utils.py
│   │   └── path_utils.py
│   │
│   └── main.py
│
├── requirements.txt
└── README.md
```

---

# Fluxo do Projeto

```text
             Lista de FIIs
                    │
                    ▼
        Consulta na API da B3/FNET
                    │
                    ▼
      Busca das notícias do período
                    │
                    ▼
 Filtra apenas Relatórios Gerenciais
                    │
                    ▼
Mantém apenas a versão mais recente
                    │
                    ▼
Obtém o ID do documento
                    │
                    ▼
Download do PDF (Base64)
                    │
                    ▼
Organização por competência
                    │
                    ▼
Geração do catálogo CSV
```

---

# Tecnologias Utilizadas

- Python 3.11+
- Pandas
- Requests
- BeautifulSoup4
- PyYAML

---

# Instalação

Clone o repositório

```bash
git clone https://github.com/SEU_USUARIO/FII_Project.git
```

Entre na pasta

```bash
cd FII_Project
```

Crie um ambiente virtual

Windows

```bash
python -m venv .venv
```

Linux / Mac

```bash
python3 -m venv .venv
```

Ative o ambiente

Windows

```bash
.venv\Scripts\activate
```

Linux / Mac

```bash
source .venv/bin/activate
```

Instale as dependências

```bash
pip install -r requirements.txt
```

---

# Configuração

Os FIIs monitorados ficam no arquivo

```text
config/fiis.yaml
```

Exemplo:

```yaml
fiis:
  - HGLG
```

Basta adicionar ou remover tickers.

---

# Executando

Execute

```bash
py -m src.main
```

ou

```bash
python -m src.main
```

---

# Estrutura de Saída

Após a execução:

```text
data/

├── metadata/
│   └── reports.csv
│
└── raw/
    └── pdfs/
        ├── 2026-05/
        │   ├── HGLG.pdf
        │   └── ...
        │
        └── 2026-06/
```

---

# Arquivo reports.csv

O catálogo contém informações como:

| Campo | Descrição |
|--------|-----------|
| ticker | Código do FII |
| titulo | Título da notícia |
| id_noticia | ID da notícia na B3 |
| id_documento | ID do documento no FNET |
| data_publicacao | Data de publicação |
| pdf_url | URL do PDF |

---

# Tratamento de Duplicidades

Alguns FIIs podem publicar mais de uma versão do Relatório Gerencial durante o mesmo mês.

Exemplo:

| Publicação | Situação |
|------------|----------|
| 01/06 | Versão inicial |
| 02/06 | Correção |
| 03/06 | Versão final |

O projeto identifica automaticamente todas as versões disponíveis e mantém apenas a publicação mais recente para download.

Isso evita downloads duplicados e garante que apenas o documento válido seja armazenado.

---

# Roadmap

## Ingestão

- [x] Consulta à API da B3
- [x] Download automático dos PDFs
- [x] Organização por competência
- [x] Catálogo dos documentos
- [x] Validação da versão mais recente

## Processamento

- [ ] OCR
- [ ] Extração de texto
- [ ] Limpeza do conteúdo
- [ ] Chunking

## Inteligência Artificial

- [ ] Extração de indicadores
- [ ] Comparação entre relatórios
- [ ] Base vetorial
- [ ] RAG
- [ ] Chat com documentos

## Analytics

- [ ] Dashboard
- [ ] Histórico de indicadores
- [ ] Alertas automáticos
- [ ] Evolução patrimonial

---

# Licença

Este projeto está licenciado sob a licença MIT.

---

# Autor

**Caio Chiuchi**

Data Engineer | Machine Learning | Python | Data Engineering | AI

LinkedIn:
https://www.linkedin.com/in/caio-chiuchi-853047156/

GitHub:
https://github.com/Chiuchi700