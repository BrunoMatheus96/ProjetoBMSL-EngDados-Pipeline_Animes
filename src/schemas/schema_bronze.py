import pandera.pandas as pa

schema_bronze = pa.DataFrameSchema(
    {
        "id": pa.Column("int64"),
        "name": pa.Column(str),
    },
    strict=False,  # aceita outras colunas
)