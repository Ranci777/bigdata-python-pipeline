import pandas as pd
import numpy as np
from pathlib import Path

# Garante que a pasta data/raw existe
RAW_PATH = Path("data/raw")
RAW_PATH.mkdir(parents=True, exist_ok=True)

def generate_data(rows=1_000_000):
    data = {
        "id": range(rows),
        "valor": np.random.uniform(10, 500, rows),
        "categoria": np.random.choice(["A", "B", "C"], rows),
        "timestamp": pd.date_range(
            start="2024-01-01",
            periods=rows,
            freq="s"
        )
    }
    return pd.DataFrame(data)

if __name__ == "__main__":
    print("Gerando dados...")
    df = generate_data()
    
    output_file = RAW_PATH / "dados_brutos.csv"
    df.to_csv(output_file, index=False)

    print(f"Arquivo salvo em: {output_file}")
    print(f"Total de linhas: {len(df):,}")
