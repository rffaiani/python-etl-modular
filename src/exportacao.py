from src.constantes import (
    ARQUIVO_VENDAS,
    ARQUIVO_RESUMO
)



def exportar_arquivos(vendas_filtradas, resumo_produtos):

    """
    Exporta os resultados do ETL para arquivos CSV.
    """

    vendas_filtradas.to_csv(
        ARQUIVO_VENDAS,
        index=False
    )

    resumo_produtos.to_csv(
        ARQUIVO_RESUMO,
        index=False
    )
    