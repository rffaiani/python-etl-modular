# Python ETL Modular

## Objetivo

Desenvolver um pipeline ETL utilizando Python com uma arquitetura modular, separando as responsabilidades de extração, transformação, exportação e configuração.

Este projeto representa a evolução dos projetos anteriores, aproximando a solução da organização encontrada em aplicações reais de Engenharia de Dados.

---

# Tecnologias Utilizadas

- Python 3.14
- Pandas
- OpenPyXL
- Visual Studio Code
- Git
- GitHub

---

# Estrutura do Projeto

```text
python-etl-modular/
│
├── dados/
│   └── vendas_z.xlsx
│
├── saida/
│   ├── vendas_filtradas.csv
│   └── resumo_produtos.csv
│
├── src/
│   ├── constantes.py
│   ├── extracao.py
│   ├── transformacao.py
│   └── exportacao.py
│
├── .gitignore
├── main.py
├── requirements.txt
└── README.md
```

---

# Arquitetura do Projeto

```text
                    main.py
                       │
        ┌──────────────┼──────────────┐
        ▼              ▼              ▼
extracao.py   transformacao.py   exportacao.py
        \             |             /
         \            |            /
          └──── constantes.py ────┘
```

---

# Fluxo do ETL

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

# Organização dos Módulos

| Arquivo | Responsabilidade |
|----------|------------------|
| `main.py` | Orquestra todo o fluxo do ETL |
| `constantes.py` | Centraliza constantes e caminhos do projeto |
| `extracao.py` | Responsável pela leitura dos dados |
| `transformacao.py` | Contém todas as regras de transformação |
| `exportacao.py` | Exporta os resultados para arquivos CSV |

---

# Funcionalidades

O pipeline executa automaticamente:

- Leitura do arquivo Excel
- Tratamento de valores nulos
- Conversão de datas
- Cálculo do faturamento
- Filtro de vendas acima de R$ 10.000
- Agrupamento por produto
- Exportação dos resultados em CSV
- Exibição do progresso da execução pelo terminal
- Tratamento de exceções durante a execução

---

# Conceitos de Python Praticados

Durante o desenvolvimento foram utilizados diversos conceitos da linguagem:

- funções (`def`)
- módulos
- imports
- parâmetros
- retorno (`return`)
- constantes
- função principal (`main`)
- tratamento de exceções (`try/except`)
- estrutura modular
- separação de responsabilidades
- f-strings

---

# Conceitos de Pandas Utilizados

- `read_excel()`
- `fillna()`
- `to_datetime()`
- `groupby()`
- `sum()`
- `reset_index()`
- `to_csv()`

---

# Estrutura do Pipeline

O arquivo **main.py** é responsável por orquestrar todas as etapas do ETL.

```text
Extração
    │
    ▼
Transformação
    │
    ▼
Análises
    │
    ▼
Exportação
```

Essa separação facilita a manutenção, reutilização de código e escalabilidade da aplicação.

---

# Execução

Instale as dependências:

```bash
pip install -r requirements.txt
```

Execute o projeto:

```bash
python main.py
```

---

# Exemplo de Saída

```text
==================================================
          ETL DE VENDAS
==================================================

1. Carregando dados...
   ✓ 100 registros carregados.

2. Tratando valores nulos...
   ✓ Valores nulos tratados.

3. Convertendo datas...
   ✓ Datas convertidas.

4. Calculando faturamento...
   ✓ Coluna Faturamento criada.

5. Filtrando vendas acima de R$ 10.000...
   ✓ 56 vendas encontradas.

6. Gerando resumo por produto...
   ✓ 7 produtos encontrados.

7. Exportando arquivos...
   ✓ Arquivos exportados com sucesso.

ETL finalizado com sucesso!
```

---

# Arquivos Gerados

| Arquivo | Descrição |
|----------|-----------|
| `vendas_filtradas.csv` | Vendas com faturamento superior a R$ 10.000 |
| `resumo_produtos.csv` | Resumo do faturamento total por produto |

---

# Evolução dos Projetos

## Projeto 1

```text
Excel
   │
Notebook (.ipynb)
   │
   ▼
CSV
```

**Aprendizados**

- Manipulação de DataFrames
- Pandas
- ETL básico
- Análise exploratória de dados

---

## Projeto 2

```text
Excel
   │
Script Python
   │
Funções
   │
Pipeline ETL
   │
   ▼
CSV
```

**Aprendizados**

- Organização do código
- Funções
- Parâmetros
- Retorno de funções (`return`)
- Estrutura de um pipeline ETL

---

## Projeto 3

```text
Excel
   │
main.py
   │
───────────────
│
├── extracao.py
├── transformacao.py
├── exportacao.py
└── constantes.py
│
▼
CSV
```

**Aprendizados**

- Arquitetura modular
- Separação de responsabilidades
- Organização em camadas
- Reutilização de código
- Tratamento de exceções
- Estrutura semelhante a projetos profissionais de Engenharia de Dados

---
