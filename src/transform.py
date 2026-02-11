import polars as pl
from pathlib import Path

RAW_PATH = Path("data/raw/dados_brutos.csv")
PROCESSED_PATH = Path("data/processed")

PROCESSED_PATH.mkdir(parents=True, exist_ok=True)

def transform_data():
    print("Lendo CSV com Polars...")
    df = pl.read_csv(RAW_PATH)

    print("Transformando dados...")
    df_transformed = (
        df
        .filter(pl.col("valor") > 0)
        .group_by("categoria")
        .agg([
            pl.col("valor").sum().alias("total_valor"),
            pl.col("valor").mean().alias("media_valor"),
            pl.len().alias("qtd_registros")
        ])
    )

    output_file = PROCESSED_PATH / "dados_processados.parquet"
    df_transformed.write_parquet(output_file)

    print(f"Arquivo Parquet salvo em: {output_file}")

if __name__ == "__main__":
    transform_data()
