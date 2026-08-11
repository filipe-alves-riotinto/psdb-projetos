import requests
import time
from datetime import datetime
import random
import os
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
from dotenv import load_dotenv

load_dotenv()
api = os.getenv("API_SGIP")

data = datetime.today().strftime('%d/%m/%Y')

#psdb = 45
#podemos = 20
partido = 45

def carregarBrasil():
    lista_dados = []
    url = f'{api}/consulta?dataFimVigencia={data}&dataInicioVigencia={data}&isComposicoesHistoricas=false&nrZona=0&sgUe=&sqPartido={partido}&tpAbrangencia=82'
    try:
        response = requests.get(url)
        if response.status_code == 200:
            dados = response.json()
            for i in dados:
                id = i['sqOrgaoPartidario']
                lista_dados.append({
                            'sqOrgaoPartidario': id,
                        })

        elif response.status_code == 404 or not response.text.strip():
            print(f"Conexão derrubada ao carregar estados")

    except Exception as e:
        print(f"Erro ao carregar estados ")
    
    return lista_dados

def salvar(id, dados):
    with open(f"/home/filipe/baseGeradas/psdb/documentos/base/diretorios/estaduais/representantesEstaduais/{id}.json", 'w') as file:
        file.write(dados)
    print(f'Estado com ID {id} salvo com sucesso')
    time.sleep(random.uniform(2, 10))


base = carregarBrasil()

for id in base:
    repete = True
    cod = id['sqOrgaoPartidario']
    url = f'{api}/comAnotacoesEMembros?idOrgaoPartidario={cod}'
    while repete:
        try:
            response = requests.get(url)
            if response.status_code == 200:
                dados = response.text
                salvar(cod, dados)
                repete = False
            elif response.status_code == 404 or not response.text.strip():
                print(f"Conexão derrubada")
                print(url)
                time.sleep(300)
            
        except Exception as e:
            print(f"Erro ao extrair dados ")
            print(url)
            time.sleep(30)
            repete = True