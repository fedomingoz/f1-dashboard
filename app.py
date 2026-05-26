import streamlit as st
from coletor import buscar_temporada, buscar_corridas

# Configuração da página — título, ícone e layout largo
st.set_page_config(
    page_title="F1 Dashboard",
    page_icon="🏎️",
    layout="wide"
)

# Título e descrição do dashboard
st.title("🏎️ F1 Dashboard")
st.markdown("Análise da temporada de Fórmula 1")

# Selectbox pra o usuário escolher 
ano = st.selectbox("Selecione a temporada:", [2025, 2024, 2023, 2022])

# --- Classificação de Pilotos ---
st.subheader("🏆 Classificação de Pilotos")

# Spinner exibe "carregando" 
with st.spinner("Buscando dados..."):
    df_pilotos = buscar_temporada(ano)

# Exibe a tabela interativa
st.dataframe(df_pilotos, use_container_width=True)

# --- Classificação de Construtores ---
st.subheader("🏗️ Classificação de Construtores")

with st.spinner("Buscando dados..."):
    df_corridas = buscar_corridas(ano)

# agrupa por equipe e soma os pontos de todos os pilotos
equipes = df_corridas.groupby('equipe')['pontos'].apply(
    lambda x: sum(float(p) for p in x)
).reset_index()

# renomeia colunas, ordena por pontos e ajusta o índice pra começar em 1
equipes.columns = ['equipe', 'pontos']
equipes = equipes.sort_values('pontos', ascending=False).reset_index(drop=True)
equipes.index += 1

# exibe a tabela de construtores
st.dataframe(equipes, use_container_width=True)

# --- Gráfico de Evolução de Pontos ---
st.subheader("📈 Evolução de Pontos na Temporada")

# Converte pontos pra número e calcula pontos acumulados por piloto por corrida
df_corridas['pontos'] = df_corridas['pontos'].astype(float)
df_evolucao = df_corridas.groupby(['corrida', 'piloto'])['pontos'].sum().reset_index()
df_evolucao = df_evolucao.sort_values('corrida')

# Pega apenas os top 5 pilotos da classificação pra não poluir o gráfico
top5 = df_pilotos['nome'].head(5).tolist()
df_evolucao = df_evolucao[df_evolucao['piloto'].isin(top5)]

# Calcula pontos acumulados corrida a corrida pra cada piloto
df_evolucao['pontos_acumulados'] = df_evolucao.groupby('piloto')['pontos'].cumsum()

# Importa o plotly pra criar o gráfico interativo
import plotly.express as px

fig = px.line(
    df_evolucao,
    x='corrida',
    y='pontos_acumulados',
    color='piloto',
    title=f'Evolução de Pontos — Top 5 Pilotos {ano}',
    labels={'corrida': 'Corrida', 'pontos_acumulados': 'Pontos Acumulados', 'piloto': 'Piloto'}
)

# Rotaciona os nomes das corridas pra não sobrepor
fig.update_layout(xaxis_tickangle=-45)

# Exibe o gráfico no dashboard
st.plotly_chart(fig, use_container_width=True)