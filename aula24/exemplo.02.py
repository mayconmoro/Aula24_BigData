import os
import pandas as pd
import polars as pl
from datetime import datetime

os.system('cls')

ENDERECO_DADOS ='./../DADOS/'
    
try:
    inicio = datetime.now()
    print('Carregando...')
    # Dataframe para controle (principal)
    df_bolsa_familia = None
    
    lista_arquivos = ['202601_NovoBolsaFamilia.csv', '202602_NovoBolsaFamilia.csv']

    for nome in lista_arquivos:
        print(f'Processando o arquivo {nome}')
        # Com a biblioteca Pandas
        #df = pd.read_csv(ENDERECO_DADOS + nome, sep= ';', encoding= 'iso-8859-1')
        
        # Com a biblioteca polars
        df = pl.read_csv(ENDERECO_DADOS + nome, separator= ';', encoding= 'iso-8859-1')
        
        if df_bolsa_familia is None:
            df_bolsa_familia = df
        else:
            df_bolsa_familia = pl.concat([df_bolsa_familia, df]) # concatena o dataframe do mes 1 com o mes 2
        
        del df # elimina quando o 'for' terminar de armazenar o ultimo elemento guardado na memoria

        final = datetime.now()

    print(df_bolsa_familia)
    print(f'Tempo de execução: {final - inicio}')    

except Exception as e:
    print(f'Erro ao Obter os dados: {e}')

