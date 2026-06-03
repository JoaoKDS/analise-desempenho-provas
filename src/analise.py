import pandas as pd

# Carregar os dados
df = pd.read_csv('data/dados_provas.csv')

print("Base de dados:")
print(df)

# ========================
# KPI 1 - Média geral
# ========================
media_geral = df['nota'].mean()
print(f"\n📊 Média geral: {media_geral:.2f}")

# ========================
# KPI 2 - Média por prova
# ========================
media_prova = df.groupby('prova')['nota'].mean()
print("\n📊 Média por prova:")
print(media_prova)

# ========================
# KPI 3 - Média por aluno
# ========================
media_aluno = df.groupby('aluno')['nota'].mean().sort_values(ascending=False)
print("\n🏆 Ranking de alunos:")
print(media_aluno)

# ========================
# KPI 4 - Taxa de reprovação
# (nota < 6)
# ========================
reprovados = df[df['nota'] < 6]
taxa_reprovacao = len(reprovados) / len(df) * 100

print(f"\n❌ Taxa de reprovação: {taxa_reprovacao:.2f}%")