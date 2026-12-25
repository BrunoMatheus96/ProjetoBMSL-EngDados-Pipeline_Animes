from src.pipelines.etl.carregamento import carregar_dados
from src.pipelines.etl.extracao import extrair_dados
from src.pipelines.etl.transformacao import transformar_dados


def main():
    extrair_dados()
    df = transformar_dados()
    carregar_dados(df, "personagens")


if __name__ == "__main__":
    main()
