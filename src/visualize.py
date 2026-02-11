import polars as pl
import matplotlib.pyplot as plt
from pathlib import Path

PROCESSED_PATH = Path("data/processed/dados_processados.parquet")

def visualize():
    print("Lendo dados para visualização...")
    df = pl.read_parquet(PROCESSED_PATH).to_pandas()

    plt.figure()
    plt.bar(df["categoria"], df["total_valor"])
    plt.title("Total de Valor por Categoria")
    plt.xlabel("Categoria")
    plt.ylabel("Total de Valor")
    plt.show()

if __name__ == "__main__":
    visualize()
