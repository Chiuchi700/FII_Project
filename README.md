# 📊 FII Analyzer
 
Pipeline em Python que baixa os relatórios gerenciais de Fundos de Investimento Imobiliário (FIIs) na B3/FNET, extrai os indicadores, compara os meses, consulta a cotação e gera um relatório por fundo.
 
Não usa IA paga: a extração e a comparação são feitas em Python.
 
> ⚠️ Os relatórios gerados são apoio à decisão, **não são recomendação de investimento**.
 
---
 
## ✅ Funcionalidades
 
- Consulta à B3/FNET em blocos de 30 dias (janela de 100 dias)
- Download com validação do PDF
- Identificação da competência pela capa do relatório (ou estimada pela data de publicação)
- Extração e limpeza do texto, com o número da página preservado
- Metadados e chunks por página
- Extração de indicadores com padrões de texto
- Comparação com o relatório anterior (melhorou, piorou, estável)
- Cotação atual, P/VP e dividend yield anualizado
- Comentário do gestor copiado do relatório mais recente
- Relatório final em Markdown com conclusão: atrativo, neutro ou caro/arriscado
 
---
 
## 🏗️ Estrutura
 
```text
FII_Project/
├── config/
│   ├── fiis.yaml          # fundos monitorados
│   └── criterios.yaml     # limites da conclusão e títulos do comentário
├── src/
│   ├── main.py
│   ├── clients/           # b3_client.py, http_client.py
│   ├── ingestion/         # catálogo, download, competência
│   ├── processing/        # leitura, limpeza, metadados, exportação
│   ├── chunking/          # chunker.py, chunk_exporter.py
│   ├── analysis/          # extrator, comparador, preço, comentários, relatório
│   ├── pipelines/         # download e processamento
│   └── utils/             # date_utils.py
├── requirements.txt
└── README.md
```
 
---
 
## 📦 Instalação
 
Requer Python 3.11 ou superior. Comandos para Git Bash no Windows:
 
```bash
git clone https://github.com/Chiuchi700/FII_Project.git
cd FII_Project
python -m venv .venv
source .venv/Scripts/activate
pip install -r requirements.txt
```
 
No Linux ou macOS, ative com `source .venv/bin/activate`.
 
---
 
## 🔧 Configuração
 
`config/fiis.yaml` recebe o ticker **sem o `11`**:
 
```yaml
fiis:
  - HGLG
```
 
`config/criterios.yaml` define os limites da conclusão. Os valores são um ponto de partida e devem ser ajustados:
 
```yaml
p_vp_atrativo: 0.95
p_vp_caro: 1.05
dy_minimo: 9.0
vacancia_maxima: 10.0
alavancagem_maxima: 20.0
 
titulos_comentarios:
  - comentarios do gestor
  - comentario do gestor
  - palavra do gestor
  - comentarios da gestao
  - mensagem do gestor
```
 
---
 
## ▶️ Execução
 
Sempre a partir da raiz do projeto, nesta ordem:
 
```bash
python -m src.main all              # baixa e processa os relatórios
python -m src.analysis.extrator     # extrai os indicadores
python -m src.analysis.comparador   # mostra a comparação no terminal (opcional)
python -m src.analysis.preco        # consulta a cotação
python -m src.analysis.relatorio    # gera o relatório final
```
 
Também é possível rodar `python -m src.main download` ou `process` separadamente.
 
---
 
## 📁 Saídas
 
```text
data/
├── metadata/reports.csv       # catálogo de documentos
├── raw/pdfs/AAAA-MM/          # PDFs por competência
└── processed/
    ├── texts/                 # texto com marcação de página
    ├── metadata/              # metadados por documento
    ├── chunks/                # blocos de texto por página
    ├── comentarios/           # resumos manuais (opcional)
    ├── relatorios/            # relatório final por fundo
    ├── indicadores.csv
    └── precos.csv
```
 
A pasta `data/` é ignorada pelo Git.
 
---
 
## 💬 Resumo do gestor (opcional)
 
O relatório final já traz o trecho do relatório mais recente. Para incluir também um resumo com as mudanças de tom, salve-o em `data/processed/comentarios/`, com o mesmo nome do `.txt` do mês (por exemplo, `HGLG_2026_11.md`).
 
---
 
## ⚠️ Limitações
 
- Os padrões de extração foram montados para o layout do HGLG. Outros fundos podem exigir ajustes.
- Texto em imagem não é lido (não há OCR).
- Tabelas e colunas podem sair fora de ordem na extração.
- A cotação vem de um endpoint não oficial do Yahoo Finance.
- Inadimplência e comparação com fundos do mesmo segmento ainda não são calculadas.
 
---
 
## 🗺️ Roadmap
 
- [x] Download e organização por competência
- [x] Extração de texto e chunking
- [x] Extração de indicadores
- [x] Comparação mensal
- [x] Análise de preço
- [x] Relatório final
- [ ] Comando único para a análise
- [ ] Suporte a outros fundos e segmentos
- [ ] Histórico de P/VP e dividend yield
- [ ] Comparação com fundos do mesmo segmento
- [ ] Testes automatizados
 
---
 
## 👨‍💻 Autor
 
**Caio Chiuchi**
 
- LinkedIn: https://www.linkedin.com/in/caio-chiuchi-853047156/
- GitHub: https://github.com/Chiuchi700
 
## 📄 Licença
 
Este projeto está licenciado sob a licença MIT.
 