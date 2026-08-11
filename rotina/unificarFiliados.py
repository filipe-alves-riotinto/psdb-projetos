import pandas as pd
from glob import glob
#from tqdm import tqdm
#from colorama import Fore
import os

pasta_filiados = sorted(glob('/mnt/e/PSDB/Base/FILIADOS/*.csv'))
salvar_saida = "/home/filipe/baseGeradas/psdb/documentos/gerados/filiados-05-2026.parquet"

df = pd.concat((pd.read_csv(cont, encoding='UTF-8', sep=';', on_bad_lines='skip', low_memory=False) 
                for cont in (pasta_filiados)))


# df = pd.concat((pd.read_csv(cont, encoding='latin-1', sep=';', on_bad_lines='skip', low_memory=False) 
#                 for cont in tqdm((pasta_filiados),desc = Fore.BLUE + "Processando arquivos filiados")))
df['2-TÍTULO ELEITOR'] = df['2-TÍTULO ELEITOR'].apply(lambda x: str(x).replace(" ",""))
df['2-TÍTULO ELEITOR'] = df['2-TÍTULO ELEITOR'].astype(str).str.zfill(12)
df['2-TÍTULO ELEITOR'].astype('int64')

df['22-CEP'] = (
    df['22-CEP']
    .astype(str)
    .str.strip()  # Remove espaços no início e fim
    .replace(['nan', 'NaN', 'None', ''], None)  # Converte para None
    .where(df['22-CEP'].notna(), None)  # Garante que NaN vire None
)
df['CEP'] = (
    df['22-CEP']
    .astype(str)
    .str.replace(r'\D', '', regex=True)  # Remove tudo que não é dígito
    .replace('', None)  # Converte strings vazias para None
)
# Converta para o tipo apropriado
df['22-CEP'] = pd.to_numeric(df['22-CEP'], errors='coerce').astype('Int64')
df['CEP'] = pd.to_numeric(df['CEP'], errors='coerce').astype('Int64')


df['6-CPF'] = df['6-CPF'].apply(lambda x: str(x).replace(".",""))
df['6-CPF'] = df['6-CPF'].apply(lambda x: str(x).replace("-",""))
df.rename(columns={'2-TÍTULO ELEITOR': 'TituloEleitor',
                   '1-NOME': 'Nome',
                   '3-GÊNERO':'Genero',
                   '6-CPF': 'CPF',
                   '4-DATA DE NASCIMENTO': 'DataNascimento',
                   '5-NOME DO PAI': 'NomePai',
                   'NOME DA MÃE': 'NomeMae',
                    '14-SITUAÇÃO':'SituacaoFiliacao',
                    '15-HÁ LANÇAMENTO DE DESFILIAÇÃO C/ PENDÊNCIA?': 'LancamentoDesfiliacao',
                   '7-DATA DA FILIAÇÃO': 'DataFiliacao',
                    '8-DATA CADASTRO DESFILIAÇÃO': 'DataCadastroDesfiliacao',
                    '16-MOTIVO DA PENDÊNCIA DE DESFILIAÇÃO': 'MotivoCancelamento',
                    '13-SIGLA DO PARTIDO':'SiglaPartido',
                    '9-UF': 'UF',
                   '10-MUNICÍPIO': 'Municipio',    
                   '11-ZONA': 'Zona',    
                   '12-SEÇÃO': 'Secao',    
                   '18-LOGRADOURO': 'Logradouro',
                   '19-COMPLEMENTO':'Complemento',
                   '20-NÚMERO': 'Numero', 
                   '21-BAIRRO': 'Bairro',                   
                   '17-TIPO DE LOGRADOURO': 'TipoLogradouro',
                   '23-NÚMERO TELEFONE 1': 'Telefone1',
                   '24-NÚMERO TELEFONE 2': 'Telefone2',
                    '25-E-MAIL': 'Email'
                    }, inplace=True)
df.to_parquet(salvar_saida, compression='gzip', index=False)

print('Concluido com sucesso')