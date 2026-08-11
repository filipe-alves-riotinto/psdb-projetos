import pandas as pd
from glob import glob
#from tqdm import tqdm
#from colorama import Fore
import os

pasta_filiados = sorted(glob('/mnt/e/PSDB/Base/FILIAÇÃO 04/*.csv'))
salvar_saida = "/home/filipe/baseGeradas/psdb/documentos/gerados/filiados-08-2022.parquet"

df = pd.concat((pd.read_csv(cont, encoding='latin-1', sep=';', on_bad_lines='skip', low_memory=False) 
                for cont in (pasta_filiados)))


# df = pd.concat((pd.read_csv(cont, encoding='latin-1', sep=';', on_bad_lines='skip', low_memory=False) 
#                 for cont in tqdm((pasta_filiados),desc = Fore.BLUE + "Processando arquivos filiados")))
df['TITULO ELEITOR'] = df['TITULO ELEITOR'].apply(lambda x: str(x).replace(" ",""))
df['TITULO ELEITOR'] = df['TITULO ELEITOR'].astype(str).str.zfill(12)
df['TITULO ELEITOR'].astype('int64')

df.rename(columns={'TITULO ELEITOR': 'TituloEleitor',
                   'NOME': 'Nome',
                   'GENERO':'Genero',
                    'UF': 'UF',
                    'SITUACAO': 'SITUACAO'
                    }, inplace=True)
df.to_parquet(salvar_saida, compression='gzip', index=False)

print('Concluido com sucesso')