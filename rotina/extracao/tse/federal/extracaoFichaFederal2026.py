import requests
import time
import json
import os
import pandas as pd
import random
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm
from colorama import Fore

from dotenv import load_dotenv
load_dotenv()

api_tse = os.getenv('API_TSE')
eleicao = os.getenv('ELEICAO')

# Lista de dados carregada previamente
headerdefault = {
    "User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/110.0.0.0 Safari/537.36"
}
pasta_resumo = "/home/filipe/baseGeradas/psdb/documentos/base/eleicao2026/candidatos"
pasta_ficha = "/home/filipe/baseGeradas/psdb/documentos/base/eleicao2026/candidatosFicha"
lista_dados = []

# Lista os arquivos já existentes na pasta de fichas
arquivos_existentes = os.listdir(pasta_ficha)

def aguardar(tentativa):
    tempo = min(60 * (2 ** tentativa), 1800) # Limita a 30 minutos
    for _ in tqdm(range(tempo), desc=Fore.RED + f"Aguardando {tempo}s...", ncols=80):
        time.sleep(1)

partidos_desejados = {'PSDB'}

for arquivo in os.listdir(pasta_resumo):

    if not arquivo.endswith('.json'):
        continue

    caminho_arquivo = os.path.join(pasta_resumo, arquivo)

    with open(caminho_arquivo, 'r', encoding='utf-8') as f:
        dados = json.load(f)

    uf = dados['unidadeEleitoral']['sigla']

    for candidato in dados.get('candidatos', []):

        partido = candidato.get('partido', {}).get('sigla')

        if partido not in partidos_desejados:
            continue

        lista_dados.append({
            'UF': uf,
            'idCandidato': candidato['id'],
            'codigoMunicipio': candidato['ufCandidatura'],
            'partido': partido
        })

# Extrair IDs dos arquivos existentes (padrão: "UF - 270002397431.json")
ids_existentes = set()
for arquivo in arquivos_existentes:
    partes = arquivo.split(" - ")  # Divide pelo delimitador " - "
    if len(partes) == 2:
        id_candidato_existente = partes[1].replace('.json', '').strip()
        ids_existentes.add(id_candidato_existente)

# Filtrar lista_dados para remover IDs já processados
lista_dados_filtrada = [candidato for candidato in lista_dados if str(candidato['idCandidato']) not in ids_existentes]

print(f"Total de candidatos encontrados: {len(lista_dados)}")
print(f"Total de candidatos a processar: {len(lista_dados_filtrada)}")

# Função para processar cada candidato, se o arquivo não existir
def processar_candidato(base):
    uf = base['UF']
    idCandidato = base['idCandidato']
#https://divulgacandcontas.tse.jus.br/divulga/rest/v1/candidatura/buscar/2022/AC/2040602022/candidato/10001606307
    url = f'{api_tse}/divulga/rest/v1/candidatura/buscar/2026/{uf}/{eleicao}/candidato/{idCandidato}'
    
    while True:
        try:
            response = requests.get(url, headers=headerdefault)
            if response.status_code == 200:
                caminho_saida = os.path.join(pasta_ficha, f"{uf} - {idCandidato}.json")
                with open(caminho_saida, 'w', encoding='utf-8') as file:
                    file.write(response.text)
                time.sleep(random.uniform(3, 10))
                break
            elif response.status_code == 404 or not response.text.strip():
                print(f"Conexão derrubada. Aguardando...")
                aguardar(900)
        except Exception as e:
            print(f"Erro ao processar {idCandidato}: {e}")
            aguardar(300)

# Número de threads simultâneas
max_threads = 10

# Executar com ThreadPoolExecutor
with ThreadPoolExecutor(max_threads) as executor:
    with tqdm(total=len(lista_dados_filtrada), desc=Fore.BLUE + "Processando candidatos") as pbar:
        # Submeter tarefas
        futuros = {executor.submit(processar_candidato, codigo): codigo for codigo in lista_dados_filtrada}

        # Monitorar progresso à medida que as tarefas são concluídas
        for futuro in as_completed(futuros):
            try:
                futuro.result()
                pbar.update(1)  # Atualiza a barra de progressos
            except Exception as e:
                print(f"Erro em uma das threads: {e}")

print("Processo concluído com sucesso.")
