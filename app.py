import pandas as pd
import plotly.express as px
import streamlit as st

st.set_page_config(
    page_title="Painel SPAR",
    layout="wide"
)

st.title("📊 Painel de Demandas da SPAR")
st.caption(
    "Subsecretaria de Parcerias | Ministério dos Transportes"
)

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
df['Ano'] = df['Data Entrada'].dt.year
df = df[
    df['Ano'] >= 2024
]
st.sidebar.header("Filtros")
st.sidebar.caption(
    "Os gráficos e indicadores serão atualizados automaticamente."
)
st.sidebar.markdown(
    "Utilize os filtros para explorar as demandas da SPAR."
)
texto_busca = st.sidebar.text_input(
    "Pesquisar Assunto ou Processo"
)
anos = ["Todos"] + sorted(df['Ano'].unique())

ano = st.sidebar.selectbox(
    "Ano",
    anos
)
tema_selecionado = st.sidebar.multiselect(
    "Tema",
    sorted(df['Tema'].unique())
)
produto_selecionado = st.sidebar.multiselect(
    "Produto Entregue",
    sorted(df['Produto Entregue'].dropna().unique())
)
if ano == "Todos":
    df_filtrado = df.copy()
else:
    df_filtrado = df[
        df['Ano'] == ano
    ]

if tema_selecionado:
    df_filtrado = df_filtrado[
        df_filtrado['Tema'].isin(
            tema_selecionado
        )
    ]
if produto_selecionado:
    df_filtrado = df_filtrado[
        df_filtrado['Produto Entregue'].isin(
            produto_selecionado
        )
    ]
if texto_busca:

    df_filtrado = df_filtrado[
        df_filtrado['Assunto']
        .astype(str)
        .str.contains(
            texto_busca,
            case=False,
            na=False
        )
        |
        df_filtrado['Processo SEI']
        .astype(str)
        .str.contains(
            texto_busca,
            case=False,
            na=False
        )
    ]    
if len(df_filtrado) == 0:

    st.warning(
        "Nenhum registro encontrado para os filtros selecionados."
    )

    st.stop()


total_demandas = len(df_filtrado)

total_temas = df_filtrado['Tema'].nunique()

if len(df_filtrado) > 0:
    prazo_medio = round(
        df_filtrado['Prazo (dias)'].mean(),
        1
    )
else:
    prazo_medio = 0

if len(df_filtrado) > 0:
    prazo_mediano = round(
        df_filtrado['Prazo (dias)'].median(),
        1
    )
else:
    prazo_mediano = 0

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Demandas Concluídas",
    total_demandas
)

col2.metric(
    "Temas",
    total_temas
)

col3.metric(
    "Prazo Médio",
    f"{prazo_medio} d"
)

col3.caption(
    f"Mediana: {prazo_mediano} d"
)
mes_maior_volume = (
    df_filtrado['Mês/Ano Entrada']
    .value_counts()
    .index[0]
)

volume_mes = (
    df_filtrado['Mês/Ano Entrada']
    .value_counts()
    .iloc[0]
)


col4.metric(
    "📅 Mês de Maior Volume",
    mes_maior_volume
)

col4.caption(
    f"{volume_mes} demandas"
)
quantidade_tema_principal = (
    df_filtrado['Tema']
    .value_counts()
    .iloc[0]
)

quantidade_produto_principal = (
    df_filtrado['Produto Entregue']
    .value_counts()
    .iloc[0]
)

percentual_produto_principal = round(
    (
        quantidade_produto_principal
        / len(df_filtrado)
    ) * 100,
    1
)
tema_mais_frequente = (
    df_filtrado['Tema']
    .value_counts()
    .index[0]
)

produto_mais_frequente = (
    df_filtrado['Produto Entregue']
    .value_counts()
    .index[0]
)

if df_filtrado['Ano'].min() == df_filtrado['Ano'].max():
    periodo_texto = str(df_filtrado['Ano'].min())
else:
    periodo_texto = (
        f"{df_filtrado['Ano'].min()} a "
        f"{df_filtrado['Ano'].max()}"
    )

if df_filtrado['Ano'].min() == df_filtrado['Ano'].max():
    periodo_texto = str(
        df_filtrado['Ano'].min()
    )
else:
    periodo_texto = (
        f"{df_filtrado['Ano'].min()} a "
        f"{df_filtrado['Ano'].max()}"
    )

c1, c2, c3 = st.columns(3)

with c1:
    st.success(
        f"📅 Período analisado\n\n{periodo_texto}"
    )

with c2:
    st.info(
        f"🏆 Tema mais recorrente\n\n"
        f"{tema_mais_frequente}\n\n"
        f"{quantidade_tema_principal} demandas"
    )

with c3:
    st.warning(
        f"📑 Produto mais recorrente\n\n"
        f"{produto_mais_frequente}\n\n"
        f"{percentual_produto_principal}% do total"
    )
st.header("📊 Visão Geral")
tema = (
    df_filtrado['Tema']
    .value_counts()
    .head(10)
)

fig_tema = px.bar(
    x=tema.values,
    y=tema.index,
    orientation='h',
    text=tema.values,
    title='Top 10 Temas Demandados'
)

fig_tema.update_traces(
    textposition='outside'
)

fig_tema.update_layout(
    yaxis={
        'categoryorder':'total ascending'
    }
)
produto = (
    df_filtrado['Produto Entregue']
    .value_counts()
    .reset_index()
)

produto.columns = [
    'Produto',
    'Quantidade'
]

fig_produto = px.pie(
    produto,
    values='Quantidade',
    names='Produto',
    title='Produtos Entregues'
)

fig_produto.update_traces(
    textinfo='label+percent'
)

col1, col2 = st.columns(2)

with col1:
    st.plotly_chart(
        fig_tema,
        width='stretch'
    )

with col2:
    st.plotly_chart(
        fig_produto,
        width='stretch'
    )
entrada_mes = (
    df_filtrado['Mês/Ano Entrada']
    .value_counts()
    .reset_index()
)

entrada_mes.columns = [
    'MesAno',
    'Quantidade'
]

entrada_mes['MesAno'] = pd.to_datetime(
    entrada_mes['MesAno'],
    format='%m/%Y'
)

entrada_mes = (
    entrada_mes
    .sort_values('MesAno')
)

fig_mes = px.bar(
    entrada_mes,
    x='MesAno',
    y='Quantidade',
    text='Quantidade',
    title='Demandas Recebidas por Mês'
)

fig_mes.update_traces(
    textposition='outside'
)

st.plotly_chart(
    fig_mes,
    width='stretch'
)
st.caption(
    f"Período analisado: {df_filtrado['Ano'].min()} a {df_filtrado['Ano'].max()}"
)
tema_mes = (
    df_filtrado
    .groupby(
        ['Mês/Ano Entrada','Tema']
    )
    .size()
    .reset_index(name='Quantidade')
)

fig_temporal_tema = px.bar(
    tema_mes,
    x='Mês/Ano Entrada',
    y='Quantidade',
    color='Tema',
    title='Demandas por Tema ao Longo do Tempo'
)

st.plotly_chart(
    fig_temporal_tema,
    width='stretch'
)
st.header("⏱️ Desempenho")
prazo_tema = (
    df_filtrado
    .groupby('Tema')['Prazo (dias)']
    .mean()
    .sort_values(ascending=False)
)

fig_prazo = px.bar(
    x=prazo_tema.values,
    y=prazo_tema.index,
    orientation='h',
    text=[round(x,1) for x in prazo_tema.values],
    title='Prazo Médio por Tema'
)

fig_prazo.update_traces(
    textposition='outside'
)

st.plotly_chart(
    fig_prazo,
    width='stretch'
)
top10 = (
    df_filtrado
    .sort_values(
        'Prazo (dias)',
        ascending=False
    )
    .head(10)
)

fig_top10 = px.bar(
    top10,
    x='Prazo (dias)',
    y='Processo SEI',
    color='Tema',
    orientation='h',
    text='Prazo (dias)',
    title='10 Maiores Prazos'
)

fig_top10.update_traces(
    textposition='outside'
)

st.plotly_chart(
    fig_top10,
    width='stretch'
)
st.header("📋 Consulta de Demandas")

csv = df_filtrado.to_csv(
    index=False
).encode('utf-8')

st.download_button(
    label="📥 Baixar dados filtrados",
    data=csv,
    file_name="demandas_filtradas.csv",
    mime="text/csv"
)
st.subheader("Demandas Filtradas")

colunas_tabela = [
    'Processo SEI',
    'Data Entrada',
    'Data Resposta',
    'Tema',
    'Assunto',
    'Produto Entregue',
    'Prazo (dias)'
]

st.dataframe(
    df_filtrado[colunas_tabela],
    use_container_width=True
)
