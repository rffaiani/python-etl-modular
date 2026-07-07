# ETL de Vendas com Python

## Objetivo

Desenvolver um processo ETL estruturado utilizando Python, aplicando conceitos de organização de código, funções, tratamento de dados e geração de arquivos para análise.

Neste projeto, o notebook utilizado no Projeto 1 foi convertido para um script Python (`etl_vendas.py`), aproximando a solução de um cenário utilizado em projetos reais de Engenharia de Dados.

---

# Tecnologias Utilizadas

- Python 3.14
- Pandas
- OpenPyXL
- Visual Studio Code

---

# Estrutura do Projeto

```text
treino_python_etl2/
│
├── dados/
│   └── vendas_z.xlsx
│
├── saida/
│   ├── vendas_filtradas.csv
│   └── resumo_produtos.csv
│
├── etl_vendas.py
├── requirements.txt
└── README.md
```

---

# Arquitetura do ETL

```text
Excel
   │
   ▼
carregar_dados()
   │
   ▼
tratar_nulos()
   │
   ▼
converter_datas()
   │
   ▼
calcular_faturamento()
   │
   ▼
filtrar_vendas()
   │
   ▼
gerar_resumo_produtos()
   │
   ▼
exportar_arquivos()
   │
   ▼
CSV
```

---

# Funcionalidades

O script executa automaticamente as seguintes etapas:

- Leitura do arquivo Excel
- Tratamento de valores nulos
- Conversão de datas
- Cálculo do faturamento
- Filtro de vendas acima de R$ 10.000
- Agrupamento por produto
- Exportação dos resultados em CSV

---

# Organização do Código

Cada etapa do ETL foi implementada em uma função específica.

| Função | Responsabilidade |
|---------|------------------|
| carregar_dados() | Lê o arquivo Excel |
| tratar_nulos() | Trata valores ausentes |
| converter_datas() | Converte a coluna Data |
| calcular_faturamento() | Cria a coluna Faturamento |
| filtrar_vendas() | Filtra vendas acima de R$ 10.000 |
| gerar_resumo_produtos() | Agrupa por produto |
| exportar_arquivos() | Gera os arquivos CSV |
| main() | Controla todo o fluxo do ETL |

---

# Conceitos de Python Praticados

Neste projeto foram utilizados diversos conceitos fundamentais da linguagem:

- funções (`def`)
- parâmetros
- retorno de funções (`return`)
- função principal (`main`)
- organização em pipeline
- constantes
- f-strings
- DataFrames com Pandas

---

# Conceitos de Pandas Utilizados

- read_excel()
- fillna()
- to_datetime()
- groupby()
- sum()
- reset_index()
- to_csv()

---

# Saída do Programa

Ao executar:

```bash
python etl_vendas.py
```

o programa apresenta um log semelhante a:

```text
==================================================
             ETL DE VENDAS
==================================================

✓ Dados carregados

✓ Valores nulos tratados

✓ Datas convertidas

✓ Faturamento calculado

✓ Vendas filtradas

✓ Resumo por produto gerado

✓ Arquivos exportados

ETL finalizado com sucesso!
```

---

# Arquivos Gerados

| Arquivo | Descrição |
|---------|-----------|
| vendas_filtradas.csv | Vendas acima de R$ 10.000 |
| resumo_produtos.csv | Faturamento por produto |

---

# Como Executar

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute:

```bash
python etl_vendas.py
```

---

# Evolução do Projeto

Este projeto representa a evolução do Projeto 1.

Projeto 1

```text
Excel
      │
Notebook (.ipynb)
      │
      ▼
CSV
```

Projeto 2

```text
Excel
      │
Python (.py)
      │
Funções
      │
Pipeline ETL
      │
      ▼
CSV
```

---



