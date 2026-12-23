# 📊 FII Analyzer

Pipeline completo para coleta, processamento e preparação de Relatórios Gerenciais de Fundos de Investimento Imobiliário (FIIs) disponibilizados pela B3/FNET.

O objetivo do projeto é construir uma plataforma capaz de automatizar a análise de FIIs utilizando técnicas de Engenharia de Dados, Processamento de Documentos, Busca Semântica e Inteligência Artificial.

---

# 🎯 Objetivo

O FII Analyzer foi criado para automatizar todo o fluxo de obtenção e preparação de relatórios gerenciais de FIIs, transformando documentos PDF em dados estruturados prontos para análises avançadas e aplicações de IA.

Ao final da evolução do projeto será possível:

- Consultar relatórios históricos de FIIs
- Comparar competências automaticamente
- Extrair indicadores financeiros relevantes
- Realizar buscas semânticas nos documentos
- Implementar RAG (Retrieval-Augmented Generation)
- Interagir com os relatórios através de LLMs

---

# 🚀 Funcionalidades Implementadas

## Ingestão de Dados

- Consulta automática à API da B3/FNET
- Busca de relatórios por ticker
- Filtragem de Relatórios Gerenciais
- Identificação de versões duplicadas
- Seleção automática da versão mais recente
- Download automático dos PDFs
- Organização por competência
- Geração de catálogo de documentos

## Processamento

- Leitura automática dos PDFs
- Extração do conteúdo textual
- Limpeza e normalização dos textos
- Geração de metadados
- Exportação dos documentos processados

## Chunking

- Segmentação dos documentos em chunks
- Preparação para embeddings
- Exportação estruturada dos chunks

---

# 🏗️ Arquitetura do Projeto

```text
FII_Project/

├── config/
│   └── fiis.yaml
│
├── data/
│   ├── metadata/
│   ├── processed/
│   └── raw/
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
│   │   ├── pdf_reader.py
│   │   ├── cleaner.py
│   │   ├── processor.py
│   │   ├── metadata.py
│   │   ├── exporter.py
│   │   └── processing_pipeline.py
│   │
│   ├── chunking/
│   │   ├── chunker.py
│   │   └── chunk_exporter.py
│   │
│   ├── pipelines/
│   │   ├── download_pipeline.py
│   │   └── processing_pipeline.py
│   │
│   ├── utils/
│   │
│   ├── main.py
│   └── __init__.py
│
├── requirements.txt
├── .gitignore
├── .env
└── README.md
```

---

# 🔄 Fluxo de Processamento

```text
Lista de FIIs
      │
      ▼
Leitura do fiis.yaml
      │
      ▼
Consulta API B3/FNET
      │
      ▼
Busca de comunicados
      │
      ▼
Filtra Relatórios Gerenciais
      │
      ▼
Valida versões duplicadas
      │
      ▼
Seleciona versão mais recente
      │
      ▼
Download dos PDFs
      │
      ▼
Geração do catálogo
      │
      ▼
Leitura dos PDFs
      │
      ▼
Extração de texto
      │
      ▼
Limpeza do conteúdo
      │
      ▼
Geração de metadados
      │
      ▼
Exportação estruturada
      │
      ▼
Chunking dos documentos
      │
      ▼
Exportação dos chunks
      │
      ▼
Preparação para Embeddings
```

---

# ⚙️ Tecnologias Utilizadas

### Linguagem

- Python 3.11+

### Bibliotecas

- Pandas
- Requests
- BeautifulSoup4
- PyYAML
- Pathlib

### Próximas Tecnologias

- LangChain
- ChromaDB
- OpenAI
- Sentence Transformers
- FAISS

---

# 📦 Instalação

Clone o repositório:

```bash
git clone https://github.com/Chiuchi700/FII_Project.git
```

Entre na pasta:

```bash
cd FII_Project
```

Crie o ambiente virtual:

```bash
python -m venv .venv
```

Ative o ambiente conforme o terminal usado:

Git Bash:

```bash
source .venv/Scripts/activate
```

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Prompt de Comando (cmd.exe):

```bash
.venv\Scripts\activate
```

Linux/macOS:

```bash
source .venv/bin/activate
```

Instale as dependências:

```bash
pip install -r requirements.txt
```

---

# 🔧 Configuração

Os FIIs monitorados são definidos em:

```yaml
config/fiis.yaml
```

Exemplo:

```yaml
fiis:
  - HGLG11
  - KNRI11
  - XPLG11
  - CPTS11
```

---

# ▶️ Execução

Executar pipeline completo:

```bash
python -m src.main download   # baixa os relatórios
python -m src.main process    # extrai o texto
python -m src.main all        # os dois acima
python -m src.analysis.extrator
```

ou

```bash
py -m src.main
```

---

# 📁 Estrutura de Saída

```text
data/

├── metadata/
│
├── processed/
│   ├── documents/
│   ├── metadata/
│   └── chunks/
│
└── raw/
    └── pdfs/
```

---

# 📄 Catálogo de Relatórios

O catálogo gerado contém informações importantes para rastreabilidade dos documentos:

| Campo | Descrição |
|---------|---------|
| ticker | Código do FII |
| titulo | Título da publicação |
| id_noticia | ID da notícia |
| id_documento | ID do documento |
| data_publicacao | Data da publicação |
| competencia | Competência identificada |
| pdf_url | URL do PDF |
| pdf_path | Caminho local do arquivo |

---

# 🛡️ Tratamento de Duplicidades

Muitos FIIs publicam correções dos relatórios durante o mesmo mês.

Exemplo:

| Data | Evento |
|--------|--------|
| 01/06 | Publicação inicial |
| 02/06 | Correção |
| 03/06 | Versão final |

O sistema identifica automaticamente todas as versões disponíveis e mantém apenas a publicação mais recente.

Benefícios:

- Evita downloads duplicados
- Reduz armazenamento desnecessário
- Garante consistência dos dados

---

# 📌 Git Ignore Recomendado

```gitignore
# Ambiente virtual
.venv/

# Python
__pycache__/
*.pyc
*.pyo

# Variáveis de ambiente
.env

# Dados gerados
data/raw/
data/processed/

# IDEs
.vscode/
.idea/

# Logs
*.log

# Sistema operacional
.DS_Store
Thumbs.db
```

---

# 🗺️ Roadmap

## Ingestão

- [x] Consulta à API da B3
- [x] Busca por ticker
- [x] Download dos PDFs
- [x] Organização por competência
- [x] Catálogo consolidado

## Processamento

- [x] Extração de texto dos PDFs
- [x] Limpeza textual
- [x] Metadados dos documentos
- [x] Exportação estruturada

## Chunking

- [x] Segmentação dos documentos
- [x] Exportação dos chunks

## Embeddings

- [ ] Geração de embeddings
- [ ] Avaliação de modelos
- [ ] Banco vetorial

## RAG

- [ ] Busca semântica
- [ ] Recuperação contextual
- [ ] Integração com LLMs

## Analytics

- [ ] Extração de indicadores financeiros
- [ ] Comparação entre competências
- [ ] Dashboard
- [ ] Alertas automáticos

---

# 🤝 Contribuições

Contribuições são bem-vindas.

Sugestões:

- Novos extratores de indicadores
- Melhorias de performance
- Novos modelos de embeddings
- Integração com bancos vetoriais
- Dashboards analíticos

---

# 📄 Licença

Este projeto está licenciado sob a licença MIT.

---

# 👨‍💻 Autor

**Caio Chiuchi**

Data Engineer | Python | Data Engineering | Machine Learning | Artificial Intelligence

LinkedIn:
https://www.linkedin.com/in/caio-chiuchi-853047156/

GitHub:
https://github.com/Chiuchi700
