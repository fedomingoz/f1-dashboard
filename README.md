# F1 Dashboard

Dashboard interativo com dados reais da Fórmula 1, construído com Python e Streamlit.

## funcionalidades

- Classificação de pilotos por temporada
- Classificação de construtores
- Gráfico de evolução de pontos dos top 5 pilotos

## tecnologias utilizadas

- Python
- Pandas
- Plotly
- Streamlit
- API Ergast F1 (via Jolpica)

##  como rodar o projeto

1. Clone o repositório
2. Crie o ambiente virtual:
python3 -m venv venv
source venv/bin/activate
3. Instale as dependências:
pip install -r requirements.txt
4. Rode o dashboard:
streamlit run app.py

##  estrutura do projeto

- `coletor.py` — busca e transforma os dados da API
- `app.py` — dashboard interativo com Streamlit