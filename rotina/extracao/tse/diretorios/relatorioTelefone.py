import pandas as pd
import os

nomeArquivo = "executivaMunicipal31-03"
salvarArquivo = "/home/filipe/baseGeradas/psdb/documentos/gerados/"
caminho_diretorios = "/home/filipe/baseGeradas/psdb/documentos/gerados/representanteDirMunicipal31-03.parquet"

def carregar_diretorios(caminho_diretorios):

    if os.path.exists(caminho_diretorios):
        df_diretorios = pd.read_parquet(caminho_diretorios)

    else:
        print(f"Arquivo de filiados não encontrado, caminho: {caminho_diretorios}")

    return df_diretorios

def carregar_filiados():
    caminho_filiados = '/home/filipe/baseGeradas/psdb/documentos/gerados/filtroTelefone.parquet'

    if os.path.exists(caminho_filiados):
        df_filiados = pd.read_parquet(caminho_filiados)

    else:
        print(f"Arquivo de filiados não encontrado, caminho: {caminho_filiados}")

    return df_filiados

filiados =  carregar_filiados()

df_filiados = filiados[['TituloEleitor','SituacaoFiliacao', 'DataFiliacao', 'Telefone1', 'Telefone2']]

df_diretorios = carregar_diretorios(caminho_diretorios)

df_candidatos_psdb = df_diretorios.merge(df_filiados, left_on="TituloEleitor", right_on="TituloEleitor", how="left")

df_candidatos_psdb.to_excel(f'{salvarArquivo}{nomeArquivo}.xlsx', index=False)