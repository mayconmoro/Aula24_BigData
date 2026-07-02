import os 
import pandas as pd 
import polars as pl # biblioteca de manipulação de dados em larga escala
from datetime import datetime # trabalhar com o tempo

os.system('cls')

ENDERECO_DADOS ='./../DADOS/'

    # Com a biblioteca Pandas
try:
    inicio = datetime.now()
    print('Carregando...')

    
    df_bolsa_familia = pd.read_csv(ENDERECO_DADOS + '202601_NovoBolsaFamilia.csv', sep= ';', encoding= 'iso-8859-1')

    print(df_bolsa_familia)

    final = datetime.now()

    print(f'Tempo de execução: {final - inicio}')
    # Pandas trabalhou com 0:00:18.076347 segundos de processamento

except Exception as e:
    print(f'Erro ao Obter os dados: {e}')


    # Com a biblioteca polars
try:
    inicio = datetime.now()
    print('Carregando...')

    
    df_bolsa_familia = pl.read_csv(ENDERECO_DADOS + '202601_NovoBolsaFamilia.csv', separator= ';', encoding= 'iso-8859-1')

    print(df_bolsa_familia)

    final = datetime.now()

    print(f'Tempo de execução: {final - inicio}')
    # Polars trabalhou com 0:00:05.945702 segundos de processamento

except Exception as e:
    print(f'Erro: {e}')