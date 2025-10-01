import requests
import time
import json
import os
from dotenv import load_dotenv
import logging

from concurrent.futures import ThreadPoolExecutor, as_completed

from tqdm import tqdm
from datetime import datetime

load_dotenv()

url_base = os.getenv('URL_BASE')
orgaoEstadual = os.getenv('ORGAOESTADUAL')
orgaoMunicipal = os.getenv('ORGAOMUNICIPAL')
membrosMunicipais = os.getenv('MEMBROSMUNICIPAIS')
membrosEstaduais = os.getenv('MEMBROSESTADUAIS')

logging.basicConfig(filename=os.path.join(str("extracao"), "log.log"),
                    format='%(asctime)s %(message)s',
                    filemode='w')
logger = logging.getLogger()
logger.setLevel(logging.ERROR)
logger.setLevel(logging.INFO)

'''
Para definir um partido atribuir o numero do mesmo

Codigos da URL: 
 82 Abrangência Estadual
 83 Abrangência Municipal
 84 Abrangência Distrital

'''
data = datetime.today().strftime('%d/%m/%Y')
 
def get_membros_diretorio(abrangencia):
    endpoint = 'comAnotacoesEMembros?'
    if abrangencia == 'Municipal':
        id_municipio = processar_jsons(local= orgaoMunicipal)
        caminho_salvar = membrosMunicipais
    if abrangencia == 'Estadual':
        id_municipio = processar_jsons(local= orgaoEstadual)
        caminho_salvar = membrosEstaduais
        
    def processar_item(item):
        orgaoPartidario = item['sqOrgaoPartidario']
        params = {
            'idOrgaoPartidario': orgaoPartidario
        }
        resultado_membro = get_endpoint(endpoint, params)

        salvar_json(resultado=resultado_membro, nome=orgaoPartidario, caminho = caminho_salvar)
        #print(f"Processado abrangencia {abrangencia}: {orgaoPartidario}")

        time.sleep(3)

    with ThreadPoolExecutor(max_workers=10) as executor:
        # Submete todas as tarefas
        futures = {executor.submit(processar_item, item): item for item in id_municipio}
        # Aguarda a conclusão e trata resultados     
        for future in tqdm(as_completed(futures), desc= f"🔄 Processando orgão {abrangencia}", ncols=80, ascii="░▒█", leave=True, unit="item",  unit_scale=False):
            try:
                resultado = future.result()
            except Exception as e:
                item = futures[future]
                print(f"Erro ao processar {item}: {e}")
    print(f"✅ Membros {abrangencia} concluído")

def get_orgao_municipal(partido = None):
    endpoint = 'consulta?'
    ufs = ["AC", "AL", "AM", "AP", "BA", "CE", "DF", "ES", "GO", "MA", "MT", "MS", "MG", "PA", "PB", "PR", "PI", "PE", "RJ", "RN", "RS", "RO", "RR", "SC", "SP", "SE", "TO"]
    #ufs = ["AL", "AM","DF"]

    for uf in tqdm(ufs, desc= "🔄 Processando orgão municipal", ncols=80, ascii="░▒█", leave=True, unit="item",  unit_scale=False):
        #logging.info(f"Estado: {uf}")
        abrangencia = '83'
        if uf == "DF":
            abrangencia = '84'

        params = {
            'dataFimVigencia': data,
            'dataInicioVigencia' : data,
            'isComposicoesHistoricas' : 'false',
            'nrZona' : '0',
            'sgUe' : None,
            'sgUeSuperior' : uf, #Caso gostaria de filtra estado
            'sqPartido' : partido, #Filtrar partido
            'tpAbrangencia' : abrangencia #tipo de orgão
        }

        resultado_orgao = get_endpoint(endpoint, params)

        salvar_json(resultado = resultado_orgao, nome = uf, caminho = orgaoMunicipal)
        time.sleep(10)
    print("✅ Orgão municipal concluído")

def get_orgao_estadual(partido = None):
    endpoint = 'consulta?'

    for abrangencia in ['82', '84']:
        params = {
            'dataFimVigencia': data,
            'dataInicioVigencia' : data,
            'isComposicoesHistoricas' : 'false',
            'nrZona' : '0',
            'sgUe' : None,
            'sqPartido' : partido, #Filtrar partido
            'tpAbrangencia' : abrangencia #tipo de orgão
        }

        resultados = get_endpoint(endpoint, params)
        if abrangencia == '82':
            nome = 'orgaoEstadual'
        else:
            nome = 'orgaoDistrital'
            
        salvar_json(resultado = resultados, nome = nome, caminho="orgaoEstadual")
    print("✅ Orgão estadual concluído")

def get_endpoint(endpoint, params):
    #resultado = []
    headers = {
        "user-agent" : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/140.0.0.0 Safari/537.36",
        "Accept": "application/json, text/plain, */*",
    }

    url_final = url_base + endpoint
    resultado_get = requests.get(url=url_final, params=params, headers= headers)
    loop = True
    while loop:
        try:
            resultado_get.raise_for_status()
        except requests.HTTPError as e:
            logger.error(f"Erro ao processar {resultado_get}: {e}")
            print(f"Erro no request: {e}")
            resultado = None
            time.sleep(300)
        else:
            #resultado.append(resultado_get.json())
            resultado = resultado_get.json()
            loop = False

        return resultado

def processar_jsons(local):
    # Listar arquivos JSON
    resultados = []
    for arquivo in os.listdir(local):
        if arquivo.endswith('.json'):
            caminho = os.path.join(local, arquivo)
            if os.path.isfile(caminho):
                with open(caminho, 'r', encoding='utf-8') as f:
                    dados = json.load(f)
                    for dado in dados:
                        resultados.append({'sqOrgaoPartidario' : dado.get("sqOrgaoPartidario")})
    return resultados

def salvar_json(resultado, nome, caminho=None):

    if caminho == orgaoMunicipal:
        caminho_pasta = caminho

    if caminho == 'orgaoEstadual':
        caminho_pasta = orgaoEstadual

    if caminho == membrosEstaduais:
        caminho_pasta = membrosEstaduais
    
    elif caminho == membrosMunicipais:
        caminho_pasta = membrosMunicipais

    else:
        breakpoint

    os.makedirs(caminho_pasta, exist_ok=True)
    caminho_arquivo = os.path.join(caminho_pasta, f'{nome}.json')

    with open(caminho_arquivo, 'w', encoding='utf-8') as file:
        json.dump(resultado, file, ensure_ascii=False, indent=2)
