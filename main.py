from src.pipelines.etl.carregamento.carregamento import carregar_dados
from src.pipelines.etl.carregamento.carreg_bronze import carregar_bronze
from src.pipelines.etl.extracao import extrair_dados
from src.pipelines.etl.transformacao.transform_prata import transformar_dados


def main():
    personagens_json = extrair_dados()
    carregar_bronze(personagens_json)
    df = transformar_dados()
    carregar_dados(df, "personagens")


if __name__ == "__main__":
    main()
