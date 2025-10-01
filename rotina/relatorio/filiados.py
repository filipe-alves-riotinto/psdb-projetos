import pandas as pd
import os

class Filiados():

    def carregar_filiados():
        caminho_filiados = '/home/filipe/baseGeradas/psdb/documentos/gerados/filiados2025.parquet'

        if os.path.exists(caminho_filiados):
            df_filiados = pd.read_parquet(caminho_filiados)

        else:
            print(f"Arquivo de filiados não encontrado, caminho: {caminho_filiados}")

        return df_filiados
    