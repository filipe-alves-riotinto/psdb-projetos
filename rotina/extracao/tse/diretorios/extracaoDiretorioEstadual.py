import requests
import time
from datetime import datetime
import os
from dotenv import load_dotenv

load_dotenv()
api = os.getenv("API_SGIP")

data = datetime.today().strftime('%d/%m/%Y')

#psdb = 45
#podemos = 20
partido = 20

url = f'{api}/consulta?dataFimVigencia={data}&dataInicioVigencia={data}&isComposicoesHistoricas=false&nrZona=0&sgUe=&sgUe=&sqPartido={partido}&tpAbrangencia=82'
        
print(url)
response = requests.get(url)
try:
    if response.status_code == 200:
        salvar_json = f"/home/filipe/baseGeradas/psdb/documentos/base/diretorios/estaduais/orgaoEstadual/podemos/BR.json"
        with open(salvar_json, 'w', encoding='utf-8') as file:
            file.write(response.text)
        print(f'========================')
        time.sleep(5)

except Exception as e:
    print(f"Erro na extração {e}")

print("Dados salvos com sucesso!")