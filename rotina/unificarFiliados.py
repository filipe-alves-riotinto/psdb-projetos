import pandas as pd
from glob import glob
from tqdm import tqdm
from colorama import Fore
import os

pasta_filiados = sorted(glob('/mnt/e/PSDB/Base/FILIADOS/*.csv'))
salvar_saida = "/home/filipe/baseGeradas/psdb/documentos/gerados/filiados-08-2025.parquet"


df = pd.concat((pd.read_csv(cont, encoding='latin-1', sep=';', on_bad_lines='skip', low_memory=False) 
                for cont in tqdm((pasta_filiados),desc = Fore.BLUE + "Processando arquivos filiados")))
df['TITULO ELEITOR'] = df['TITULO ELEITOR'].apply(lambda x: str(x).replace(" ",""))
df['TITULO ELEITOR'] = df['TITULO ELEITOR'].astype(str).str.zfill(12)
df['TITULO ELEITOR'].astype('int64')
df['CEP'] = df['CEP'].apply(lambda x: str(x).replace("NaN",""))
df['CEP'] = df['CEP'].apply(lambda x: str(x).replace("nan",""))
df['CEP'] = df['CEP'].apply(lambda x: str(x).replace(".",""))
df['CEP'] = df['CEP'].apply(lambda x: str(x).replace(" ",""))
df['CEP'].astype('object') 
df['CPF'] = df['CPF'].apply(lambda x: str(x).replace(".",""))
df['CPF'] = df['CPF'].apply(lambda x: str(x).replace("-",""))


df.rename(columns={'TITULO ELEITOR': 'TituloEleitor',
                   'NOME': 'Nome',
                   'GENERO':'Genero',
                   'DATA DE NASCIMENTO': 'DataNascimento',
                   'NOME DO PAI': 'NomePai',
                   'NOME DA MAE': 'NomeMae',
                   'DATA FILIACAO': 'DataFiliacao',
                   'MUNICIPIO': 'Municipio',    
                   'SITUACAO':'SituacaoFiliacao',
                   'LOGRADOURO': 'Logradouro',
                   'COMPLEMENTO':'Complemento',
                   'NUMERO': 'Numero', 
                   'BAIRRO': 'Bairro',          
                   'DATA DESFILIACAO': 'DataDesfiliacao',
                   'DATA CANCELAMENTO': 'DataCancelamento',
                   'MOTIVO CANCELAMENTO': 'MotivoCancelamento',
                   'TIPO DE LOGRADOURO': 'TipoLogradouro',
                   'NUMERO TELEFONE 1': 'Telefone1',
                   'NUMERO TELEFONE 2': 'Telefone2'
                    }, inplace=True)

df.to_parquet(salvar_saida, compression='gzip', index=False)

print('Concluido com sucesso')