# ETL de Vendas com Python e Pandas

## Objetivo

Demonstrar a utilização do Python e da biblioteca Pandas para construção de um processo ETL simples, incluindo leitura de arquivos Excel, tratamento de dados, criação de métricas de negócio, agregações e exportação de resultados.

---

## Tecnologias Utilizadas

* Python 3.14
* Pandas
* OpenPyXL
* Jupyter Notebook
* Visual Studio Code

---

## Estrutura do Projeto

```text
treino_python_etl/
│
├── dados/
│   └── vendas_z.xlsx
│
├── saida/
│   ├── vendas_filtradas.csv
│   └── resumo_produtos.csv
│
├── docs/
│   ├── leitura_excel.png
│   ├── faturamento.png
│   └── resumo_produtos.png
│
├── etl_vendas.ipynb
├── requirements.txt
└── README.md
```

---

## Regras de Negócio Implementadas

### 1. Leitura dos Dados

Importação de dados de vendas a partir de um arquivo Excel utilizando Pandas.

### 2. Análise Exploratória

Validação inicial dos dados através de:

* Quantidade de linhas e colunas
* Tipos de dados
* Identificação de valores nulos

### 3. Tratamento dos Dados

Foram aplicadas as seguintes regras:

* Clientes nulos preenchidos com "Cliente Não Informado"
* Quantidades nulas preenchidas pela média da coluna
* Preços nulos preenchidos pela média da coluna

### 4. Conversão de Datas

Conversão da coluna Data para o tipo datetime para futuras análises temporais.

### 5. Criação de Métrica de Negócio

Criação da coluna:

```text
Faturamento = Quantidade × Preço
```

### 6. Filtro de Vendas

Seleção das vendas com faturamento superior a R$ 10.000.

### 7. Resumo por Produto

Agrupamento dos dados por produto para cálculo do faturamento total.

### 8. Exportação dos Resultados

Geração dos arquivos:

* vendas_filtradas.csv
* resumo_produtos.csv

---

## Principais Conceitos de Pandas Utilizados

* read_excel()
* shape
* info()
* isnull()
* fillna()
* to_datetime()
* groupby()
* sum()
* sort_values()
* to_csv()

---

## Evidências do Projeto

### Leitura dos Dados

Carregamento do arquivo Excel e visualização inicial dos registros.

![Leitura dos Dados](docs/leitura_excel.png)

---

### Criação da Coluna de Faturamento

Criação de uma métrica derivada utilizando quantidade e preço.

![Criação da Coluna Faturamento](docs/faturamento.png)

---

### Resumo por Produto

Agrupamento dos dados para cálculo do faturamento total por produto.

![Resumo por Produto](docs/resumo_produtos.png)

---

## Arquivos Gerados

Ao final do processamento são gerados os seguintes arquivos:

| Arquivo              | Descrição                                   |
| -------------------- | ------------------------------------------- |
| vendas_filtradas.csv | Vendas com faturamento superior a R$ 10.000 |
| resumo_produtos.csv  | Resumo do faturamento total por produto     |

---

## Como Executar

### Instalar dependências

```bash
pip install -r requirements.txt
```

### Abrir o notebook

```bash
jupyter notebook
```

ou executar diretamente pelo Visual Studio Code utilizando a extensão Jupyter.

---

## Próximos Passos

Este projeto será evoluído nas próximas versões:

### Projeto 2

Conversão do notebook para um script Python estruturado utilizando funções.

```text
Excel
↓
etl_vendas.py
↓
CSV
```


---

Projeto desenvolvido com foco em aprendizado de Python aplicado a processos ETL, análise de dados e preparação para projetos de Engenharia de Dados.

