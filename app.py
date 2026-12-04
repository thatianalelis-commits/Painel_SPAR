import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Painel SPAR",
    layout="wide"
)

st.title("📊 Painel SPAR")

df = pd.read_excel(
    "Painel_Demandas_SPAR_.xlsx",
    sheet_name="Dados"
)

st.write(df.head())

st.write(f"Total de registros: {len(df)}")
