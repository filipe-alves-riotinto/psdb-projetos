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
# Lista de dados carregada previamente
pasta = "/home/filipe/scripts/python/psdb/documentos/base/municipios"
lista_dados = []

# Carregar os arquivos JSON na lista
for arquivo in os.listdir(pasta):
    if arquivo.endswith('.json'):
        caminho_arquivo = os.path.join(pasta, arquivo)
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            dados = json.load(f)
            for i in dados['municipios']:
               estado = dados['estado']['sigla']
               nomeMunicipio = i['nome']
               codigoMuncipio = i['codigo']

               lista_dados.append({
                   'Estado' : estado,
                   'Municipio' : nomeMunicipio,
                   'Codigo' : codigoMuncipio
                   }
               )

def aguardar(tentativa):
    tempo = min(60 * (2 ** tentativa), 1800) # Limita a 30 minutos
    for _ in tqdm(range(tempo), desc=Fore.RED + f"Aguardando {tempo}s...", ncols=80):
        time.sleep(1)

# Função para processar cada item da lista
def processar_candidato(base):
    estado = base['Estado']
    codigo = base['Codigo']
    for cargo in range (11, 14):
        url = (f'{api_tse}/divulga/rest/v1/candidatura/listar/2024/{codigo}/2045202024/{cargo}/candidatos')
        loop = True
        while loop:
            try:
                response = requests.get(url, headers=headerdefault)
                if response.status_code == 200:
                    caminho_saida = f"/home/filipe/scripts/python/psdb/documentos/base/candidatos/candidatosResumo/{cargo} - {estado} - {codigo}.json"
                    with open(caminho_saida, 'w', encoding='utf-8') as file:
                        file.write(response.text)
                    #print(f"Arquivo salvo: {estado} - {codigo}.json")
                    loop = False
                    time.sleep(random.uniform(5, 15))

                elif response.status_code == 404 or not response.text.strip():
                    print(f"Conexão derrubada")
                    aguardar(300)

            except Exception as e:
                print(f"Erro ao processar {codigo}: {e}")
                aguardar(300)

# Número de threads simultâneas
max_threads = 10

# Executar com ThreadPoolExecutor
with ThreadPoolExecutor(max_threads) as executor:
    with tqdm(total=len(lista_dados), desc = Fore.BLUE + "Processando candidatos") as pbar:
        # Submeter tarefas
        futuros = {executor.submit(processar_candidato, codigo): codigo for codigo in lista_dados}

        # Monitorar progresso à medida que as tarefas são concluídas
        for futuro in as_completed(futuros):
            try:
                resultado = futuro.result()
                pbar.update(1)  # Atualiza a barra de progresso
                #print(resultado)
            except Exception as e:
                print(f"Erro em uma das threads: {e}")

print("Arquivos JSON carregados com sucesso.")
