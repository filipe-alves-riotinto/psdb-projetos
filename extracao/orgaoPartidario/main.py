from extrair import get_membros_diretorio, get_orgao_municipal, get_orgao_estadual
from salvar import salvar
from transformar import transformar_orgao, transformar_membros_dir
import time
from dotenv import load_dotenv
import os

#CRIAR UMA PASTA COM O NOME DE 'extracao' E 'baseGerada'

load_dotenv()
orgaoEstadual = os.getenv('ORGAOESTADUAL')
orgaoMunicipal = os.getenv('ORGAOMUNICIPAL')
membrosMunicipais = os.getenv('MEMBROSMUNICIPAIS')
membrosEstaduais = os.getenv('MEMBROSESTADUAIS')
caminho_salvar = os.getenv('SALVAR')

def main():
    #Extrair
    ## Ao colocar partido e o numero, filtra por partido, se remover busca todos os partidos
    get_orgao_estadual(partido='45')
    get_orgao_municipal(partido='45')

    get_membros_diretorio(abrangencia='Estadual')
    time.sleep(300)
    get_membros_diretorio(abrangencia='Municipal')
    
    #Transformar JSON
    orgao_estadual = transformar_orgao(orgaoEstadual)
    orgao_municipal = transformar_orgao(orgaoMunicipal)
    
    membros_estaduais = transformar_membros_dir(membrosEstaduais)
    membors_municipais = transformar_membros_dir(membrosMunicipais)

    salvar(caminho_salvar,
           [
               orgao_estadual,
               orgao_municipal,
               membros_estaduais,
               membors_municipais
           ],
           [
               "orgao_estadual",
               "orgao_municipal",
               "membros_estaduais",
               "membors_municipais"
           ])
    print("=============== CONCLUIDO ====================")
if __name__ == "__main__":
    main()