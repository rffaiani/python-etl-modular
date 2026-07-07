
import pandas as pd

ARQUIVO_ENTRADA = "dados/vendas_z.xlsx"
ARQUIVO_VENDAS = "saida/vendas_filtradas.csv"
ARQUIVO_RESUMO = "saida/resumo_produtos.csv"
LIMITE_FATURAMENTO = 10000

def carregar_dados():

    #função que lê o arquivo excel e retorna um dataframe.
    df = pd.read_excel(ARQUIVO_ENTRADA)
    return df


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



def exportar_arquivos(vendas_filtradas, resumo_produtos):

    # Exporta as vendas filtradas
    vendas_filtradas.to_csv(
        ARQUIVO_VENDAS,
        index=False
    )

    # Exporta o resumo por produto
    resumo_produtos.to_csv(
        ARQUIVO_RESUMO,
        index=False
    )



# def main():

#     #função main é o fluxo principal do programa.
#     df = carregar_dados()
#     df = tratar_nulos(df)
#     df = converter_datas(df)
#     df = calcular_faturamento(df)
#     vendas_filtradas = filtrar_vendas(df)
#     resumo_produtos = gerar_resumo_produtos(df)
#     print(resumo_produtos)

#Substituindo o def main acima por essa, onde imprime na tela todos os passos:

def main():

    print("=" * 50)
    print("          ETL DE VENDAS")
    print("=" * 50)

    print("\n1. Carregando dados...")
    df = carregar_dados()
    print(f"   ✓ {len(df)} registros carregados.")

    print("\n2. Tratando valores nulos...")
    df = tratar_nulos(df)
    print("   ✓ Valores nulos tratados.")

    print("\n3. Convertendo datas...")
    df = converter_datas(df)
    print("   ✓ Datas convertidas.")

    print("\n4. Calculando faturamento...")
    df = calcular_faturamento(df)
    print("   ✓ Coluna Faturamento criada.")

    print("\n5. Filtrando vendas acima de R$ 10.000...")
    vendas_filtradas = filtrar_vendas(df)
    print(f"   ✓ {len(vendas_filtradas)} vendas encontradas.")

    print("\n6. Gerando resumo por produto...")
    resumo_produtos = gerar_resumo_produtos(df)
    print(f"   ✓ {len(resumo_produtos)} produtos encontrados.")


    print("\nResumo por Produto")
    print(resumo_produtos)

    
    print("\n7. Exportando arquivos...")
    exportar_arquivos(vendas_filtradas,resumo_produtos)
    print("   ✓ Arquivos exportados com sucesso.")


    print("\nETL finalizado com sucesso!")




if __name__ == "__main__":

    #significa que executa o programa somente quando este arquivo for executado diretamente.
    main()

