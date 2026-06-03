import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Carregar dados
df = pd.read_csv('data/dados_provas.csv')

# ========================
# Gráfico 1 - Média por prova
# ========================
media_prova = df.groupby('prova')['nota'].mean().reset_index()

plt.figure()
sns.barplot(data=media_prova, x='prova', y='nota')
plt.title('Média de Notas por Prova')
plt.xlabel('Prova')
plt.ylabel('Nota Média')

plt.show()

# ========================
# Gráfico 2 - Distribuição das notas
# ========================
plt.figure()
sns.histplot(df['nota'], bins=5, kde=True)

plt.title('Distribuição das Notas')
plt.xlabel('Nota')
plt.ylabel('Frequência')

plt.show()