import pandera.pandas as pa

schema_prata = pa.DataFrameSchema(
    {
        "id": pa.Column("int64", unique=True),
        "nome": pa.Column(str),
        "sexo": pa.Column(
            str,
            pa.Check.isin(["Masculino", "Feminino", "Vários", "Outro"]),
            nullable=True,
        ),
        "altura_classico_max_cm": pa.Column("Float64", pa.Check.gt(0), nullable=True),
        "periodo_idade_classico_max": pa.Column("Int64", pa.Check.ge(0), nullable=True),
        "imagem_1": pa.Column(str, pa.Check.str_startswith("https://"), nullable=True),
    },
    strict=False,
)