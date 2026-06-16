import pandas as pd
import numpy as np
import matplotlib.pyplot as plt


try:
    print('Obtendo os dados...')
    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    #uft-8, iso-8859-1, latin1, cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')
    
    # delimitando as variáveis
    df_estelionato = df_ocorrencias[['mes_ano', 'estelionato']]
    print(df_estelionato)

    # Totalizando aos roubos por mes/ano
    df_estelionato = df_estelionato.groupby('mes_ano', as_index=False)['estelionato'].sum()
    
    # ordenando o dataframe
    df_estelionato = df_estelionato.sort_values(by='estelionato', ascending=False)
    # print(df_estelionato.head(10))
    print(df_estelionato)

except Exception as e:
    print(f'Erro ao obter dados {e}')


try:
    print('Calculando as medidas... ')
    array_estelionato = np.array(df_estelionato['estelionato'])

    media_estelionato = np.mean(array_estelionato)
    mediana_estelionato = np.median(array_estelionato)
    

    distancia = abs((media_estelionato - mediana_estelionato) / mediana_estelionato * 100)


    print('Medidas de Tendência Central')
    print(30*"=")
    print(f'Média: {media_estelionato}')
    print(f'Médiana: {mediana_estelionato}')
    print(f'Distancia: {distancia} %')

except Exception as e:
    print(f'Erro ao calcular medidas: {e}')
    

try:
    print('Processando os quartis')

    q1 = np.quantile(array_estelionato, .25)
    q2 = np.quantile(array_estelionato, .50)
    q3 = np.quantile(array_estelionato, .75)

    print('\nQuartis')
    print(30*'=')
    print(f'Q1: {q1}')
    print(f'Q1: {q2}')
    print(f'Q3: {q3}')


    df_estelionato_menores = df_estelionato[df_estelionato['estelionato'] < q1]
    df_estelionato_maiores = df_estelionato[df_estelionato['estelionato'] > q3]

    print('\nMes_ano menores quantidades: ')
    print(30*'=')
    print(df_estelionato_menores.sort_values(by='estelionato', ascending=True))

    print('\nMes_ano maiores quantidades: ')
    print(30*'=')
    print(df_estelionato_maiores)
                                                    
except Exception as e:
    print(f'Erro ao obter a distribuição {e}')


try:
    maximo = np.max(array_estelionato)
    minimo = np.min(array_estelionato)
    amplitude = maximo - minimo

    print('\nMedidas de Dispersão')
    print(30*'=')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude Total: {amplitude}')

except Exception as e:
    print(f'Erro ao calcular medidas de dispersão: {e}')


try:
    # Calculo dos limites para outliers
    iqr = q3 - q1

    limite_inferior = q1 - (1.5 * iqr)
    limite_superior = q3 + (1.5 * iqr)


    print('\nMedidas de posição: ')
    print(30*'=')
    print(f'Mínimo: {minimo}')
    print(f'Limite Inferior: {limite_inferior}')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')
    print(f'IQR: {iqr}')
    print(f'Limite superior: {limite_superior}')
    print(f'Máximo: {maximo}')


except Exception as e:
    print(f'Erro ao calcular outliers: {e}')

try:
    df_estelionato_outliers_superiores = df_estelionato[df_estelionato['estelionato'] > limite_superior]

    df_estelionato_outliers_inferiores = df_estelionato[df_estelionato['estelionato'] > limite_inferior]

    print('\nMes_Ano c/ Outliers Inferiores ')
    print(30*'=')
    if len(df_estelionato_outliers_inferiores) == 0:
        print('Não existe outliers inferiores')
    else:
        print(df_estelionato_outliers_inferiores.sort_values(by='estelionato', ascending=True))



        print('\nMes_Ano c/ Outliers Superiores ')
        print(30*'=')
    if len(df_estelionato_outliers_superiores) == 0:
        print('Não existe outliers superiores')
    else:
        print(df_estelionato_outliers_inferiores.sort_values(by='estelionato', ascending=False))

except Exception as e:
    print(f'Erro ao Calcular Outliers: {e}')

# VISUALIZAÇÃO
try:
    #pip install matplotlib
    plt.figure(figsize=(18, 8))
    plt.subplots(2, 1)

    plt.subplot(2, 1, 1)
    plt.boxplot(array_estelionato, vert=False, showmeans=True)


    plt.subplot(2, 1, 2)
    plt.text(0.1, 0.9, f'Média: {media_estelionato}')
    plt.text(0.1, 0.8, f'Mediana: {mediana_estelionato}')
    plt.text(0.1, 0.7, f'Distância: {distancia}')
    plt.text(0.1, 0.6, f'Mínimo: {minimo}')


    plt.show()


except Exception as e:
    print(f'Erro ao visualizar os dados: {e}')
    exit()




