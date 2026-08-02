import pandas as pd

from src.constantes import ARQUIVO_ENTRADA


def carregar_dados():

    """
    Lê o arquivo Excel e retorna um DataFrame.
    """

    df = pd.read_excel(ARQUIVO_ENTRADA)

    return df





# def carregar_dados():

#     #função que lê o arquivo excel e retorna um dataframe.
#     df = pd.read_excel(ARQUIVO_ENTRADA)
#     return df