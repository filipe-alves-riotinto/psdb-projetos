import zipfile
import time
import pandas as pd
import os
import gc

def tratar_base(df, nome):
    df = pd.read_csv(df, encoding="Latin-1", delimiter=';')
    
    if 'QT_VOTOS_NOMINAIS' in df.columns and 'QT_VOTOS_NOMINAIS_VALIDOS' in df.columns:
        df.drop('QT_VOTOS_NOMINAIS', axis=1, inplace=True, errors='ignore')
    
    df = df.rename(columns={'QT_VOTOS_NOMINAIS': 'QT_TOTAL_VOTOS_VALIDOS'})  
    
    if 'QT_VOTOS_NOMINAIS_VALIDOS' in df.columns:
        df = df.rename(columns={'QT_VOTOS_NOMINAIS_VALIDOS': 'QT_TOTAL_VOTOS_VALIDOS'})
    
    if df['TP_ABRANGENCIA'].iloc[0] in ['F', 'E']:
        df = df.groupby(['ANO_ELEICAO', 'NR_TURNO', 'DT_ELEICAO', 'TP_ABRANGENCIA', 
            'SG_UF', 'CD_CARGO', 
            'DS_CARGO', 'SQ_CANDIDATO', 'NM_CANDIDATO', 'NM_URNA_CANDIDATO',
            'NR_PARTIDO', 'SG_PARTIDO', 'DS_SIT_TOT_TURNO'])['QT_TOTAL_VOTOS_VALIDOS'].sum().reset_index()
        
    elif df['TP_ABRANGENCIA'].iloc[0] == 'M':
        df = df.groupby(['ANO_ELEICAO', 'NR_TURNO', 'DT_ELEICAO', 'TP_ABRANGENCIA', 
            'SG_UF', 'NM_MUNICIPIO', 'CD_MUNICIPIO', 'CD_CARGO', 
            'DS_CARGO', 'SQ_CANDIDATO', 'NM_CANDIDATO', 'NM_URNA_CANDIDATO',
            'NR_PARTIDO', 'SG_PARTIDO', 'DS_SIT_TOT_TURNO'])['QT_TOTAL_VOTOS_VALIDOS'].sum().reset_index()
    else:
        print(f"Erro ==> {nome}")
        return pd.DataFrame()  # Retorna vazio em caso de erro
    
    return df

def load_all_brasil_files_from_zips(folder_path):
    """
    Versão otimizada que vai construindo o DataFrame incrementalmente
    """
    # Cria DataFrame vazio com as colunas esperadas
    colunas_esperadas = [
        'ANO_ELEICAO', 'NR_TURNO', 'DT_ELEICAO', 'TP_ABRANGENCIA', 
        'SG_UF', 'NM_MUNICIPIO', 'CD_MUNICIPIO', 'CD_CARGO', 'DS_CARGO', 'SQ_CANDIDATO', 
        'NM_CANDIDATO', 'NM_URNA_CANDIDATO', 'NR_PARTIDO', 
        'SG_PARTIDO', 'DS_SIT_TOT_TURNO', 'QT_TOTAL_VOTOS_VALIDOS'
    ]
    
    df_final = pd.DataFrame(columns=colunas_esperadas)
    arquivos_processados = 0
    
    for filename in os.listdir(folder_path):
        if filename.endswith('.zip'):
            zip_path = os.path.join(folder_path, filename)
            
            try:
                with zipfile.ZipFile(zip_path, 'r') as zip_ref:
                    brasil_files = [f for f in zip_ref.namelist() 
                                  if f.endswith('.csv') and 'BRASIL' in f.upper()]
                    
                    for brasil_file in brasil_files:
                        try:
                            print(f"Processando: {filename} -> {brasil_file}")
                            
                            with zip_ref.open(brasil_file) as file_stream:
                                nome = brasil_file.split(".csv")[0]
                                df_processado = tratar_base(file_stream, nome)
                                
                                # Adiciona ao DataFrame final apenas se não estiver vazio
                                if not df_processado.empty:
                                    df_final = pd.concat([df_final, df_processado], ignore_index=True)
                                    arquivos_processados += 1
                                    
                                    # Limpa memória a cada X arquivos processados
                                    if arquivos_processados % 10 == 0:
                                        print(f"Arquivos processados: {arquivos_processados}")
                                        # Força coleta de lixo para liberar memória                                        
                                        gc.collect()
                                
                        except Exception as e:
                            print(f"Erro ao processar {brasil_file} em {filename}: {e}")
                            
            except Exception as e:
                print(f"Erro ao abrir o arquivo ZIP {filename}: {e}")
    
    print(f"Total de arquivos processados: {arquivos_processados}")
    return df_final

# Execução
gc.collect()
folder_path = "/mnt/e/PSDB/Base/historico de candidatos/resultados/"
df_final = load_all_brasil_files_from_zips(folder_path)

if not df_final.empty:
    df_final.to_parquet("dados_eleitorais_resultados_UF.parquet", index=False, compression='gzip', engine='fastparquet')
    print(f"DataFrame final salvo com shape: {df_final.shape}")
else:
    print("Nenhum dado foi processado.")