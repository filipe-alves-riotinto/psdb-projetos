import pandas as pd
import os


def salvar(dir_arquivos, planilhas, planilhas_nomes):

    for planilha, nome in zip(planilhas, planilhas_nomes):

        dataframe = pd.DataFrame(planilha)
        dataframe.to_excel(os.path.join(dir_arquivos, nome+".xlsx"), index=False)
        dataframe.to_parquet(os.path.join(dir_arquivos, nome+".parquet"), index=False, compression='gzip')