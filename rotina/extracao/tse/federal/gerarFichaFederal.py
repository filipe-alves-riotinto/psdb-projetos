import pandas as pd
import json
import os
from tqdm import tqdm
from colorama import Fore


# Caminho da pasta contendo os arquivos JSON
pasta = "/home/filipe/baseGeradas/psdb/documentos/base/eleicao2022/candidatosFicha/"
salvarArquivo = "/home/filipe/baseGeradas/psdb/documentos/base/eleicao2022/"

# Lista para armazenar os dados JSON
candidatos_dados = []

# Iterar sobre os arquivos na pasta
for arquivo in tqdm(os.listdir(pasta), desc = Fore.BLUE + "Processando fichas"):
    # Verificar se o arquivo tem a extensão .json
    if arquivo.endswith('.json'):
        caminho_arquivo = os.path.join(pasta, arquivo)
        try:
            # Abrir e carregar os dados JSON
            with open(caminho_arquivo, 'r', encoding='utf-8') as f:
                dados = json.load(f)
            
            id = dados['id']
            nomeUrna = dados['nomeUrna']
            nomeCompleto = dados['nomeCompleto']
            partido = dados['partido']['sigla']
            descricaoSexo = dados['descricaoSexo']
            dataDeNascimento = dados['dataDeNascimento']
            tituloEleitor = dados['tituloEleitor']
            descricaoCorRaca = dados['descricaoCorRaca']
            descricaoSituacao = dados['descricaoSituacao']
            localCandidatura = dados['localCandidatura']
            codMunicipioCandidatura = dados['ufCandidatura']
            ufSuperiorCandidatura = dados['ufSuperiorCandidatura']
            fotoUrl = dados['fotoUrl']
            descricaoTotalizacao = dados['descricaoTotalizacao']
            cargo = dados['cargo']['nome']
            codCargo = dados['cargo']['codigo']
            descricaoSituacaoCandidato = dados['descricaoSituacaoCandidato']
            cnpjcampanha = dados['cnpjcampanha']

            candidatos_dados.append({
                'IdCandidato' : id,
                'UF': ufSuperiorCandidatura,
                'Municipio' : localCandidatura,
                'CodigoMunicipio' : codMunicipioCandidatura,
                'NomeUrna' : nomeUrna,
                'NomeCompleto' : nomeCompleto,
                'Cargo' : cargo,
                'CodigoCargo' : codCargo,
                'Resultado' : descricaoTotalizacao,
                'Partido' : partido,
                'Genero': descricaoSexo,
                'DataNascimento' : dataDeNascimento,
                'TituloEleitor': tituloEleitor,
                'Raca' : descricaoCorRaca,
                'Situacao' : descricaoSituacao,
                'Urna' : descricaoSituacaoCandidato,
                'CNPJ' : cnpjcampanha,
                'FotoUrl' :  fotoUrl,
            })

        except Exception as e:
            print(f"Erro ao processar {arquivo}: {e}")


##Salvar em Parquet
df_candidatos = pd.DataFrame(candidatos_dados)
df_candidatos.to_parquet(f'{salvarArquivo}/ficha_2022.parquet', index=False, compression='gzip')