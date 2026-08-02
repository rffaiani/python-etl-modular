# ETL de Vendas com Python - Projeto 3

## Objetivo

Desenvolver um processo ETL utilizando Python com uma arquitetura modular, separando as responsabilidades de extração, transformação, exportação, configuração e logs.

Este projeto representa uma evolução dos projetos anteriores, aproximando a solução da organização encontrada em aplicações reais de Engenharia de Dados.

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
treino_python_etl3/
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
│   ├── exportacao.py
│   └── logs.py
│
├── main.py
├── requirements.txt
└── README.md
```

---

# Arquitetura do Projeto

```text
                 main.py
                     │
     ┌───────────────┼────────────────┐
     │               │                │
     ▼               ▼                ▼
extracao.py   transformacao.py   exportacao.py
     │               │                │
     └───────────────┼────────────────┘
                     │
               constantes.py
                     │
                  logs.py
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
|---------|------------------|
| main.py | Orquestra toda a execução do ETL |
| constantes.py | Centraliza configurações e caminhos |
| extracao.py | Leitura dos dados |
| transformacao.py | Regras de negócio |
| exportacao.py | Exportação dos arquivos |
| logs.py | Mensagens exibidas durante a execução |

---

# Funcionalidades

O ETL executa automaticamente:

- Leitura do Excel
- Tratamento de valores nulos
- Conversão de datas
- Cálculo do faturamento
- Filtro de vendas acima de R$ 10.000
- Agrupamento por produto
- Exportação para CSV
- Exibição das etapas do processamento
- Tratamento de exceções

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
- organização por responsabilidade
- f-strings

---

# Conceitos de Pandas

- read_excel()
- fillna()
- to_datetime()
- groupby()
- sum()
- reset_index()
- to_csv()

---

# Execução

Após instalar as dependências:

```bash
pip install -r requirements.txt
```

execute:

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

5. Filtrando vendas...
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
|---------|-----------|
| vendas_filtradas.csv | Vendas acima de R$ 10.000 |
| resumo_produtos.csv | Resumo do faturamento por produto |

---

# Evolução dos Projetos

### Projeto 1

```text
Excel
   │
Notebook (.ipynb)
   │
CSV
```

Aprendizados:

- Pandas
- DataFrames
- ETL básico

---

### Projeto 2

```text
Excel
   │
Python (.py)
   │
Funções
   │
Pipeline ETL
   │
CSV
```

Aprendizados:

- funções
- parâmetros
- return
- organização do código

---

### Projeto 3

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
├── constantes.py
└── logs.py
│
CSV
```

Aprendizados:

- modularização
- arquitetura em camadas
- separação de responsabilidades
- reutilização de código
- tratamento de exceções
- organização semelhante a projetos profissionais

---
