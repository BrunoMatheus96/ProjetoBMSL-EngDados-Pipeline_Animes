from src.etl.carregamento.carreg_bronze import carreg_na_bronze
from src.etl.extracao import extrair_dados
from src.etl.transformacao.transform_prata import transform_prata

def ingerir_bronze():
    personagens_json = extrair_dados()
    carreg_na_bronze(personagens_json)
    transform_prata()