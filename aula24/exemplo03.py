import os
import pandas as pd
import polars as pl
from datetime import datetime

os.system('cls')

ENDERECO_DADOS ='./../DADOS/'
    
try:
    inicio = datetime.now()
    print('Carregando...')

    df_bolsa_familia = None
    lista_arquivos = []

    lista_dir_arquivo = os.listdir(ENDERECO_DADOS)
    #print(lista_dir_arquivo)

    for arquivo in lista_dir_arquivo:
        if arquivo.endswith('.csv'):
            lista_arquivos.append(arquivo)
    
    #print(lista_arquivos)

    for nome in lista_arquivos:
        print(f'Processando o arquivo {nome}')

        #df = pd.read_csv(ENDERECO_DADOS + nome, sep= ';', encoding= 'iso-8859-1')
        df = pl.read_csv(ENDERECO_DADOS + nome, separator= ';', encoding= 'iso-8859-1')
        
        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df])
        
        del df # elimina quando o 'for' terminar de armazenar o ultimo elemento guardado na memoria
    
        print(f'Arquivo {nome} processado com sucesso')
        print(df_bolsa_familia.shape)

    final = datetime.now()        
    
    print(f'Tempo de execução: {final - inicio}')    

except Exception as e:
    print(f'Erro ao Obter os dados: {e}')


# Pandas 0:05:25.515046
# Polars 0:00:40.048145