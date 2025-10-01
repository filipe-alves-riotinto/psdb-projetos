import pandas as pd
import os
from candidatos2024 import Candidatos2024
from candidatos2022 import Candidatos2022
from filiados import Filiados


def relatorio_candidatos_psdb():
    #nome_arquivo = str(input("Escreva o nome para salvar o arquivo: "))
    print('Gerando relatorio de candidatos....')
    nome_arquivo = 'candidados_municipal_2024'
    salvar_caminho = '/home/filipe/baseGeradas/psdb/documentos/gerados/'

    candidatos = Candidatos2024.carregar_candidatos()

    filiados = Filiados.carregar_filiados()

    df_candidatos = candidatos[['UF', 'Municipio', 'CodigoMunicipio', 'NomeUrna','NomeCompleto','Cargo',
                 'Resultado','Partido','Genero','DataNascimento','TituloEleitor','Raca','Situacao','Urna']]
    
    df_filiados = filiados[['TituloEleitor','SituacaoFiliacao', 'DataFiliacao', 'Telefone1', 'Telefone2', 'E-MAIL']]

    df_candidatos_psdb = df_candidatos.merge(df_filiados, left_on="TituloEleitor", right_on="TituloEleitor", how="inner")

    df_candidatos_psdb.to_excel(f'{salvar_caminho}/{nome_arquivo}.xlsx', index=False, sheet_name='Sheet01')
    print(f'Relatorio concluido... local {salvar_caminho}, nome: {nome_arquivo}')

relatorio_candidatos_psdb()