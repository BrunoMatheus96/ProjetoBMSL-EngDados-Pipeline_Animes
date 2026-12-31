from src.pipelines.pipe_bronze_para_prata import transformar_bronze_para_prata
from src.pipelines.pipe_ingestao_bronze import ingerir_bronze


def main():
    ingerir_bronze()
    transformar_bronze_para_prata()


if __name__ == "__main__":
    main()
