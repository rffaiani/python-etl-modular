import pandas as pd

from src.constantes import LIMITE_FATURAMENTO

def tratar_nulos(df):

    #função que trata colunas nulas.
    df["Cliente"] = df["Cliente"].fillna("Cliente Não Informado")
    df["Quantidade"] = df["Quantidade"].fillna(df["Quantidade"].mean())
    df["Preco"] = df["Preco"].fillna(df["Preco"].mean())
    return df


def converter_datas(df):

    #função que vai converter a coluna data de string para datetime.
    df["Data"] = pd.to_datetime(df["Data"], format="%d/%m/%Y")
    return df



def calcular_faturamento(df):

    #função que calcula o faturamento.
    df["Faturamento"] = (df["Quantidade"] * df["Preco"])
    return df


def filtrar_vendas(df):

    #função que aplica um filtro nas vendas.
    df_filtrado = df[df["Faturamento"] > LIMITE_FATURAMENTO]
    return df_filtrado


def gerar_resumo_produtos(df):

    #função que agrupa por produto e soma o faturamento.
    resumo_produtos = (df.groupby("Produto")["Faturamento"].sum().reset_index())
    return resumo_produtos
