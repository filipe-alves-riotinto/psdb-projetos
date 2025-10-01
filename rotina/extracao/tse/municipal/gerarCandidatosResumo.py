import pandas as pd
import json
import os


# Caminho da pasta contendo os arquivos JSON
pasta = "/home/filipe/scripts/python/psdb/documentos/base/candidatos/candidatosResumo"

# Lista para armazenar os dados JSON
candidatos_dados = []

# Iterar sobre os arquivos na pasta
for arquivo in os.listdir(pasta):
    # Verificar se o arquivo tem a extensão .json
    if arquivo.endswith('.json'):
        caminho_arquivo = os.path.join(pasta, arquivo)
        try:
            # Abrir e carregar os dados JSON
            with open(caminho_arquivo, 'r', encoding='utf-8') as f:
                dados = json.load(f)

            estado = dados['unidadeEleitoral']['sigla']
            municipioNome = dados['unidadeEleitoral']['nome']
            municipioCodigo = dados['unidadeEleitoral']['codigo']
            cargo = dados['cargo']['nome']

            for i in dados['candidatos']:
                idCandidato = i['id']
                nomeUrna = i['nomeUrna']
                nomeCompleto = i['nomeCompleto']
                tituloEleitor = i['tituloEleitor']
                situacaoCandidatura = i['descricaoSituacao']
                resultadoEleicao = i['descricaoTotalizacao']
                partido = i['partido']['sigla']
                
                candidatos_dados.append({
                    'Estado': estado,
                    'Municipio': municipioNome,
                    'Cod_municipio': municipioCodigo,
                    'Cargo' : cargo,
                    'id_candidato' : idCandidato,
                    'Nome_urna' : nomeUrna,
                    'Nome_completo' : nomeCompleto,
                    'Partido' : partido,
                    'Titulo' : tituloEleitor,
                    'Situacao_cand' : situacaoCandidatura,
                    'Resultado' : resultadoEleicao
                })

        except Exception as e:
            print(f"Erro ao processar {arquivo}: {e}")

# Verificar os dados carregados

df_candidatos = pd.DataFrame(candidatos_dados)
output_dados = '/mnt/e/DadosGerados/candidatos_2024.parquert'

#Salvar em Excel
#df_candidatos.to_excel(output_dados, index=False, sheet_name='Candidatos')

#Salvar em Parquet
df_candidatos.to_parquet(output_dados, index=False, compression='gzip')
print(f'Dados carregados em {output_dados}')