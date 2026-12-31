from src.etl.transformacao.ouro.trans_ouro_maiores_clas import (
    adicionar_sem_cla,
    contar_por_cla,
    ler_arquivo_df,
    separar_com_e_sem_cla,
    verificar_clas_unicos,
)
from src.utils.utils_log import get_logger
from src.etl.carregamento.carreg_ouro import carreg_no_postgresql
from src.etl.carregamento.entrega import entregar_dados

log = get_logger(__name__)


def transformar_prata_para_ouro():
    df_prata = ler_arquivo_df()
    com_cla, sem_cla = separar_com_e_sem_cla(df_prata)
    ranking = contar_por_cla(com_cla)
    resultado = adicionar_sem_cla(ranking, len(sem_cla))

    resultado = adicionar_sem_cla(ranking, len(sem_cla))
    verificar_clas_unicos(resultado)


    carreg_no_postgresql(resultado, "ouro_personagens_por_cla")

    entregar_dados(resultado)

    return resultado
