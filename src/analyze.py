import polars as pl
from pathlib import Path
import matplotlib.pyplot as plt
import polars as pl

PROCESSED_PATH = "data/processed/dados_processados.parquet"

df_grouped = pl.read_parquet(PROCESSED_PATH)


PROCESSED_PATH = Path("data/processed/dados_processados.parquet")

def analyze():
    print("Lendo dados processados...")
    df = pl.read_parquet(PROCESSED_PATH)

    print("\nDataFrame completo:")
    print(df)

    print("\nResumo estatístico:")
    print(df.describe())

    print("\nCategoria com maior total de valor:")
    max_categoria = df.sort("total_valor", descending=True).head(1)
    print(max_categoria)

if __name__ == "__main__":
    analyze()

# Converter para pandas (matplotlib trabalha melhor com pandas)
df_plot = df_grouped.to_pandas()

plt.figure()
plt.bar(df_plot["categoria"], df_plot["total_valor"])
plt.title("Total de Valor por Categoria")
plt.xlabel("Categoria")
plt.ylabel("Total Valor")

plt.show()
