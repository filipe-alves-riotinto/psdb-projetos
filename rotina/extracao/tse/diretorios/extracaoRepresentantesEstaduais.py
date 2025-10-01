import requests
import time
import random
import os
import json
from concurrent.futures import ThreadPoolExecutor, as_completed
from tqdm import tqdm

diretorio = "/home/filipe/baseGeradas/psdb/documentos/base/diretorios/estaduais/orgaoEstadual/podemos/"

def salvar(resposta, uf, sq_orgao_partidario):
    with open(f"/home/filipe/baseGeradas/psdb/documentos/base/diretorios/estaduais/representantesEstaduais/podemos/{uf} - {sq_orgao_partidario}.json", 'w') as file:
        file.write(resposta)
    time.sleep(random.uniform(2, 10))

def get_municipio(dados_json):
    repete = True
    while repete:
        try:
            sq_orgao_partidario = dados_json["sqOrgaoPartidario"]
            uf = dados_json["uf"]
            municipio = dados_json["municipio"]
            url = f'https://sgip3.tse.jus.br/sgip3-consulta/api/v1/orgaoPartidario/comAnotacoesEMembros?idOrgaoPartidario={sq_orgao_partidario}'
            response = requests.get(url)
            if response.status_code == 200:
                texto = response.text
                salvar(texto, uf, sq_orgao_partidario)
                repete = False
        except Exception as e:
            print('---------------------------')
            print(f'Erro - {uf} - {municipio}')
            print('---------------------------')
            time.sleep(400)
            print(e)
            repete = True
            pass

def processar_arquivo(arquivo):
    with open(arquivo, 'r') as file:
        dados_json = json.loads(file.read())
        for d in dados_json:
            dicionario = d
            get_municipio(dicionario)

def main():
    arquivos = [os.path.join(diretorio, i) for i in os.listdir(diretorio)]
    
    with ThreadPoolExecutor(max_workers=10) as executor:
        futures = [executor.submit(processar_arquivo, arquivo) for arquivo in arquivos]
        
        for future in tqdm(as_completed(futures), total=len(futures), desc="Processando arquivos"):
            future.result()

if __name__ == "__main__":
    main()