import pandas as pd

from src.pipelines.etl.transformacao import transformar_dados
from src.pipelines.etl.extracao import extrair_dados
from src.utils.utils_log import get_logger

log = get_logger(__name__)


def main():
    extrair_dados()
    transformar_dados()
if __name__ == "__main__":
    main()