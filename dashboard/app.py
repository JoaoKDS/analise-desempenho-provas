import pandas as pd
import streamlit as st

st.set_page_config(page_title="Análise de Provas", layout="wide")

st.title("📊 Dashboard de Desempenho de Provas")

df = pd.read_csv('data/dados_provas.csv')

# ========================
# KPIs
# ========================
media_geral = df['nota'].mean()
taxa_reprovacao = (df[df['nota'] < 6].shape[0] / df.shape[0]) * 100
melhor_nota = df['nota'].max()

col1, col2, col3 = st.columns(3)

col1.metric("📊 Média Geral", f"{media_geral:.2f}")
col2.metric("❌ Reprovação", f"{taxa_reprovacao:.1f}%")
col3.metric("🏆 Melhor Nota", f"{melhor_nota:.1f}")

# ========================
# Gráfico
# ========================
st.subheader("📊 Média por Prova")
media_prova = df.groupby('prova')['nota'].mean()
st.bar_chart(media_prova)

# ========================
# Ranking
# ========================
st.subheader("🏆 Ranking de Alunos")
ranking = df.groupby('aluno')['nota'].mean().sort_values(ascending=False)
st.dataframe(ranking)

# ========================
# Filtro
# ========================
st.subheader("🔎 Filtrar por Prova")

prova = st.selectbox("Escolha:", df['prova'].unique())
st.dataframe(df[df['prova'] == prova])