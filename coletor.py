import requests
import pandas as pd

def buscar_temporada(ano):
    # monta a URL com o ano escolhido 
    url = f"https://api.jolpi.ca/ergast/f1/{ano}/driverstandings.json"
    
    # faz a requisição pra api converte a resposta pra python
    resposta = requests.get(url)
    dados = resposta.json()
    
    # Navega dentro do JSON até chegar na lista de pilotos
    pilotos = dados['MRData']['StandingsTable']['StandingsLists'][0]['DriverStandings']
    
    # percorre cada piloto 
    tabela = []
    for piloto in pilotos:
        tabela.append({
            'posicao': piloto['position'],
            'nome': piloto['Driver']['givenName'] + ' ' + piloto['Driver']['familyName'],
            'nacionalidade': piloto['Driver']['nationality'],
            'equipe': piloto['Constructors'][0]['name'],
            'pontos': piloto['points'],
            'vitorias': piloto['wins']
        })
    
    # converte a lista em um dataframe
    return pd.DataFrame(tabela)


def buscar_corridas(ano):
    # Limit=500 garante que pega todas as corridas da temporada
    url = f"https://api.jolpi.ca/ergast/f1/{ano}/results.json?limit=500"
    
    # faz a requisição pra API e converte a resposta pra python
    resposta = requests.get(url)
    dados = resposta.json()
    
    # Navega dentro do JSON até chegar na lista de corridas
    corridas = dados['MRData']['RaceTable']['Races']
    
    # percorre cada corrida e cada resultado dentro dela
    tabela = []
    for corrida in corridas:
        for resultado in corrida['Results']:
            tabela.append({
                'corrida': corrida['raceName'],
                'data': corrida['date'],
                'circuito': corrida['Circuit']['circuitName'],
                'posicao': resultado['position'],
                'piloto': resultado['Driver']['givenName'] + ' ' + resultado['Driver']['familyName'],
                'equipe': resultado['Constructor']['name'],
                'pontos': resultado['points']
            })
    
    # converte a lista em um dataFrame 
    return pd.DataFrame(tabela)