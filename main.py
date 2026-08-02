
from src.extracao import carregar_dados
from src.transformacao import (tratar_nulos,converter_datas,calcular_faturamento,filtrar_vendas,gerar_resumo_produtos)
from src.exportacao import exportar_arquivos

def main():

    print("=" * 50)
    print("          ETL DE VENDAS")
    print("=" * 50)

    # Extração

    print("\n1. Carregando dados...")
    df = carregar_dados()
    print(f"   ✓ {len(df)} registros carregados.")

    # Transformação

    print("\n2. Tratando valores nulos...")
    df = tratar_nulos(df)
    print("   ✓ Valores nulos tratados.")

    print("\n3. Convertendo datas...")
    df = converter_datas(df)
    print("   ✓ Datas convertidas.")

    print("\n4. Calculando faturamento...")
    df = calcular_faturamento(df)
    print("   ✓ Coluna Faturamento criada.")

    # Análises

    print("\n5. Filtrando vendas acima de R$ 10.000...")
    vendas_filtradas = filtrar_vendas(df)
    print(f"   ✓ {len(vendas_filtradas)} vendas encontradas.")

    print("\n6. Gerando resumo por produto...")
    resumo_produtos = gerar_resumo_produtos(df)
    print(f"   ✓ {len(resumo_produtos)} produtos encontrados.")

    print("\nResumo por Produto")
    print(resumo_produtos)

    # Exportação
    
    print("\n7. Exportando arquivos...")
    exportar_arquivos(vendas_filtradas, resumo_produtos)
    print("   ✓ Arquivos exportados com sucesso.")

    print("\nETL finalizado com sucesso!")


if __name__ == "__main__":

    try:
        main()

    except Exception as e:
        print("\n❌ Erro durante a execução do ETL.")
        print(f"Detalhes: {e}")

