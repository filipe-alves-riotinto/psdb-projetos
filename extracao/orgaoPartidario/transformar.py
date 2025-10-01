import pandas as pd
import json
import os

from tqdm import tqdm


def transformar_orgao(tipoOrgao):
    local = tipoOrgao
    resultados = []
    for arquivo in tqdm(os.listdir(local), desc= f"🔄 Processando {tipoOrgao}", ncols=80, ascii="░▒█", leave=True, unit="item",  unit_scale=False):
        if arquivo.endswith('.json'):
            caminho = os.path.join(local, arquivo)
            try:
                if os.path.isfile(caminho):
                    with open(caminho, 'r', encoding='utf-8') as f:
                        dados = json.load(f)
                        for dado in dados:
                            resultados.append({
                                "uf": dado.get("uf"),
                                "municipio": dado.get("municipio"),
                                "sqOrgaoPartidario" : dado.get("sqOrgaoPartidario"),
                                "partido": dado.get("sigla"),
                                "tipoOrgao": dado.get("tipoOrgao"),
                                "dataInicioVigencia": dado.get("dataInicioVigencia"),
                                "dataFimVigencia": dado.get("dataFimVigencia"),
                                "situacaoiVigencia": dado.get("situacaoiVigencia"),
                                })
            except Exception as e:
                print(f"Erro ao processar {arquivo}: {e}")
    print(f"✅ Transformação {tipoOrgao} concluído")

    #df = pd.DataFrame(resultados)
    return resultados

def transformar_membros_dir_SEM_USO(tipoMembros):
    local = tipoMembros
    resultados = []
    final = []
    for arquivo in os.listdir(local):
        if arquivo.endswith('.json'):
            caminho = os.path.join(local, arquivo)
            if os.path.isfile(caminho):
                with open(caminho, 'r', encoding='utf-8') as f:
                    dados = json.load(f)

                # Acessando dados com get() para evitar KeyErrors
                orgao_partidario = dados.get('orgaoPartidario', {})
                sq_partido = orgao_partidario.get('sqPartido', {})
                endereco = orgao_partidario.get('sqEndereco', {})
                sg_ue = endereco.get('sgUe', {})

                orgaoPartidario = orgao_partidario.get('sqOrgaoPartidario')
                sgPartido = sq_partido.get('sgPartido')
                uf = sg_ue.get('sgUeSuperior')
                codMunicipio = sg_ue.get('id')
                nomeMunicipio = sg_ue.get('nmUe')

                # Tratando telefones - assumindo que pode ser uma lista vazia
                telefones = endereco.get('telefones', [])
                numTelefone = None
                descricaoTipoTelefone = None

                if telefones:
                    primeiro_telefone = telefones[0]
                    numTelefone = primeiro_telefone.get('nrTelefone')
                    descricaoTipoTelefone = primeiro_telefone.get('descricaoTipoTelefone')

                # Processando membros
                membros = dados.get('membros', [])

                for membro in membros:
                    nome = membro.get('nomeMembro')
                    cargo = membro.get('nomeCargo')
                    dataInicioExercicio = membro.get('dataInicioExercicio')
                    dataFimExercicio = membro.get('dataFimExercicio')
                    situacao = membro.get('situacao')
                    respAdministrativo = membro.get('respAdministrativo')
                    nrTitulo = membro.get('nrTitulo')

                    resultados.append({
                        'UF': uf,
                        'Partido': sgPartido,
                        'NomeMunicipio': nomeMunicipio,
                        'CodMunicipio': codMunicipio,
                        'TelefoneDiretorio': numTelefone,
                        'TipoTelefone': descricaoTipoTelefone,
                        'NomeRepresentante': nome,
                        'Cargo': cargo,
                        'dataInicioExercicio': dataInicioExercicio,
                        'DataFimExercicio': dataFimExercicio,
                        'Situacao': situacao,
                        'respAdministrativo': respAdministrativo,
                        'TituloEleitor': nrTitulo
                    })

    df = pd.DataFrame(resultados)
    return df

def transformar_membros_dir(tipoMembros):
    local = tipoMembros
    resultados = []  

    for arquivo in tqdm(os.listdir(local), desc= f"🔄 Processando {tipoMembros}", ncols=80, ascii="░▒█", leave=True, unit="item",  unit_scale=False):
        if arquivo.endswith('.json'):
            caminho = os.path.join(local, arquivo)
            try:
                if os.path.isfile(caminho):
                    with open(caminho, 'r', encoding='utf-8') as f:
                        dados = json.load(f)                                      
                    orgaoPartidario = dados['orgaoPartidario']['sqOrgaoPartidario']
                    uf = dados['orgaoPartidario']['sqEndereco']['sgUe']['sgUeSuperior']
                    sgPartido = dados['orgaoPartidario']['sqPartido']['sgPartido']
                    codMunicipio = dados['orgaoPartidario']['sqEndereco']['sgUe']['id']
                    nomeMunicipio = dados['orgaoPartidario']['sqEndereco']['sgUe']['nmUe']
                    for telefone in dados['orgaoPartidario']['sqEndereco']['telefones']:
                        numTefone = telefone['nrTelefone']
                        descricaoTipoTelefone = telefone['descricaoTipoTelefone']
                    for membro in dados['membros']:
                        nome = membro['nomeMembro']
                        cargo = membro['nomeCargo']
                        dataInicioExercicio = membro['dataInicioExercicio']
                        dataFimExercicio = membro['dataFimExercicio']
                        situacao = membro['situacao']
                        respAdministrativo = membro['respAdministrativo']
                        nrTitulo = membro['nrTitulo']

                        resultados.append({
                            'UF' : uf,
                            'NomeMunicipio' : nomeMunicipio,
                            'CodMunicipio' : codMunicipio,
                            'Partido': sgPartido,
                            'TelefoneDiretorio' : numTefone,
                            'TipoTelefone' : descricaoTipoTelefone,
                            'NomeRepresentante' :  nome,
                            'Cargo' : cargo,
                            'dataInicioExercicio': dataInicioExercicio,
                            'DataFimExercicio' : dataFimExercicio,
                            'Situacao' : situacao,
                            'respAdministrativo' : respAdministrativo,
                            'TituloEleitor' :  nrTitulo
                        })
                        #print("--------------")
                        #print(orgaoPartidario)
            except Exception as e:
                print(f"Erro ao processar {arquivo}: {e}")
                
    print(f"✅ Transformação {tipoMembros} concluído")

    #df = pd.DataFrame(resultados)
    return resultados

