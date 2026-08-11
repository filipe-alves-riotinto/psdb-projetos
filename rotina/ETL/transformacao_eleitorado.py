import zipfile
import pandas as pd

def load_dataframe_from_zip(zip_path, internal_file, encoding="windows-1252"):
    """
    Lê um arquivo (CSV/Excel) dentro de um ZIP e retorna um DataFrame pandas
    sem criar arquivos no disco.
    """
    if not zipfile.is_zipfile(zip_path):
        raise ValueError(f"O arquivo '{zip_path}' não é um ZIP válido.")

    with zipfile.ZipFile(zip_path, 'r') as zip_ref:
        if internal_file not in zip_ref.namelist():
            raise FileNotFoundError(f"O arquivo '{internal_file}' não foi encontrado dentro do ZIP.")
        
        # Lê o arquivo interno como bytes (stream em memória)
        with zip_ref.open(internal_file) as file_stream:
            # Detecta formato pelo nome
            if internal_file.endswith(".csv"):
                df = pd.read_csv(file_stream, encoding=encoding, delimiter=';')
            elif internal_file.endswith((".xls", ".xlsx")):
                df = pd.read_excel(file_stream)
            else:
                raise ValueError(f"Formato de arquivo '{internal_file}' não suportado para DataFrame.")
    
    return df

def salvar(ano):
    df = load_dataframe_from_zip(f'/mnt/e/PSDB/repositorio_de_dados/perfil_eleitorado_{ano}.zip', f'perfil_eleitorado_{ano}.csv')
    df = df[df['SG_UF'] != 'ZZ']

    df_eleitorado_municipio = df.groupby(['DT_GERACAO', 'HH_GERACAO', 'ANO_ELEICAO', 'SG_UF', 'CD_MUNICIPIO',
        'NM_MUNICIPIO']).agg({
        'QT_ELEITORES_PERFIL': 'sum'
    }).reset_index()
        
    df_eleitorado_estadual = df.groupby(['DT_GERACAO', 'HH_GERACAO', 'ANO_ELEICAO', 'SG_UF']).agg({
        'QT_ELEITORES_PERFIL': 'sum'
    }).reset_index()

    df.to_parquet(f'/share/datalake/parquet/eleicao{ano}/eleitorado{ano}.parquet', index=False, compression='gzip')
    df_eleitorado_municipio.to_excel(f'/share/datalake/parquet/eleicao{ano}/eleitorado_municipio{ano}.xlsx', index=False)
    df_eleitorado_estadual.to_excel(f'/share/datalake/parquet/eleicao{ano}/eleitorado_estado{ano}.xlsx', index=False)
    print(f"==============={ano} - Salvo =================")
    
anos = ['2024', '2022', '2020', '2018', '2016', '2014', '2012', '2010']

for ano in anos:
    salvar(ano)