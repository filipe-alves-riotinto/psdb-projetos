import pandas as pd
import os

class Candidatos2024():

    def carregar_candidatos():
        caminho_candidatos = "/home/filipe/baseGeradas/psdb/documentos/base/eleicao2024/ficha_2024.parquet"

        if os.path.exists(caminho_candidatos):
            df_candidatos = pd.read_parquet(caminho_candidatos)

        else:
            print(f"Arquivo de candidatos não encontrado, caminho: {caminho_candidatos}")

        return df_candidatos
    