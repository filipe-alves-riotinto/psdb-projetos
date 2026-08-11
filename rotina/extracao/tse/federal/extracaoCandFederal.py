import requests
import time
import random
import json
import os
from dotenv import load_dotenv
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
from colorama import Fore

load_dotenv()

api_tse = os.getenv('API_TSE')
eleicao = os.getenv('ELEICAO')

headerdefault = {"User-Agent":"Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"}

def aguardar(tentativa):
    tempo = min(60 * (2 ** tentativa), 1800) # Limita a 30 minutos
    for _ in tqdm(range(tempo), desc=Fore.RED + f"Aguardando {tempo}s...", ncols=80):
        time.sleep(1)

# Função para processar cada item da lista
def processar_candidato():
    ufs = ["AL", "AC", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", "PA", "PB", "PR", "PI", "PE", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"]
    #ufs = ["CE"]

    for cargo in range(3, 11):

        for uf in tqdm((ufs), desc=Fore.BLUE + "Processando candidatos"):
            url = (f'{api_tse}/divulga/rest/v1/candidatura/listar/2026/{uf}/{eleicao}/{cargo}/candidatos')
            #print(url)
            loop = True
            while loop:
                try:
                    response = requests.get(url, headers=headerdefault)
                    if response.status_code == 200:
                        caminho_saida = f"/home/filipe/baseGeradas/psdb/documentos/base/eleicao2026/candidatos/{uf} - {cargo}.json"
                        with open(caminho_saida, 'w', encoding='utf-8') as file:
                            file.write(response.text)

                        loop = False
                        time.sleep(random.uniform(3, 5))

                    elif response.status_code == 404 or not response.text.strip():
                        print(f"Conexão derrubada")
                        aguardar(300)

                except Exception as e:
                    print(f"Erro ao processar {uf}: {e}")
                    aguardar(300)

processar_candidato()