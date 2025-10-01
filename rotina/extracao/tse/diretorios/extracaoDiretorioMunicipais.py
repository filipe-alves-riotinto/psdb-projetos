import requests
import time
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()
api = os.getenv("API_SGIP")
ufs = ["AC", "AL", "AM", "AP", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", "PA", "PB", "PR", "PI", "PE", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"]
#ufs = ["TO"]

data = datetime.today().strftime('%d/%m/%Y')

#psdb = 45
#podemos = 20
partido = 45


for uf in ufs:
    if uf == 'DF':
        estado = 84
    else:
        estado = 83
    url = f'{api}/consulta?dataFimVigencia={data}&dataInicioVigencia={data}&isComposicoesHistoricas=false&nrZona=0&sgUe=&sgUeSuperior={uf}&sqPartido={partido}&tpAbrangencia={estado}'
    print(url)
    response = requests.get(url)
    try:
        if response.status_code == 200:
            print(f'Extraindo {uf}')
            salvar_json = f"/home/filipe/baseGeradas/psdb/documentos/base/diretorios/municipais/orgaoMunicipal/{uf}.json"
            with open(salvar_json, 'w', encoding='utf-8') as file:
                file.write(response.text)
            print(f'========================')
            time.sleep(10)

    except Exception as e:
        print(f"Erro ao extrair dados da UF {uf}: {e}")

print("Dados salvos com sucesso!")