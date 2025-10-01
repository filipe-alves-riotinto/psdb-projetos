import concurrent.futures
import requests
import time
import os
from dotenv import load_dotenv
load_dotenv()

api_tse = os.getenv('API_TSE')
eleicao = os.getenv('ELEICAO')

def salvar_municipio(uf):
    url_eleicao = f'{api_tse}/divulga/rest/v1/eleicao/buscar/{uf}/{eleicao}/municipios'
    try:
        response = requests.get(url_eleicao)
        if response.status_code == 200:
            with open(f"/home/filipe/scripts/python/psdb/documentos/base/municipios/{uf}.json", 'w') as file:
                file.write(response.text)
            print(f"Arquivo para {uf} salvo com sucesso.")
            time.sleep(5)  # Adiciona o tempo de espera entre as requisições
        else:
            print(f"Erro ao acessar dados da UF {uf}. Código de status: {response.status_code}")
            time.sleep(600)  # Aguarda em caso de erro para evitar sobrecarga no servidor
    except Exception as e:
        print(f"Ocorreu um erro com a UF {uf}: {e}")

def municipios():
    ufs = ["AL", "AC", "AP", "AM", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", "PA", "PB", "PR", "PI", "PE", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"]
    
    # Definindo a quantidade máxima de threads simultâneas
    max_threads = 5  # Altere esse número conforme necessário
    
    # Usando o ThreadPoolExecutor para gerenciar as threads
    with concurrent.futures.ThreadPoolExecutor(max_threads) as executor:
        # O método map distribui a execução das funções para as threads
        executor.map(salvar_municipio, ufs)

    print("Todas as tarefas foram concluídas.")

if __name__ == "__main__":
    municipios()
