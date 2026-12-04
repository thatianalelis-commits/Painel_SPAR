import pandas as pd
import plotly.express as px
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

df['Data Entrada'] = pd.to_datetime(df['Data Entrada'])

df['Data Resposta'] = pd.to_datetime(df['Data Resposta'])

df['Prazo (dias)'] = pd.to_numeric(
    df['Prazo (dias)'],
    errors='coerce'
)

# KPIs

total_demandas = len(df)

total_temas = df['Tema'].nunique()

prazo_medio = round(
    df['Prazo (dias)'].mean(),
    1
)

prazo_mediano = int(
    df['Prazo (dias)'].median()
)
