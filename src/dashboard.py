import streamlit as st
import polars as pl
import matplotlib.pyplot as plt

PROCESSED_PATH = "data/processed/dados_processados.parquet"

st.set_page_config(page_title="Big Data Dashboard", layout="wide")

st.title("📊 Dashboard - Análise de Categorias")

# Carregar dados
df = pl.read_parquet(PROCESSED_PATH).to_pandas()

st.subheader("Tabela de Dados")
st.dataframe(df)

# Gráfico
st.subheader("Total de Valor por Categoria")

fig, ax = plt.subplots()
ax.bar(df["categoria"], df["total_valor"])
ax.set_xlabel("Categoria")
ax.set_ylabel("Total Valor")

st.pyplot(fig)
