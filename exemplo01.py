import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt


# Conectando ao dados
try:
    print('Obtendo dados...')

    ENDERECO_DADOS = 'https://www.ispdados.rj.gov.br/Arquivos/BaseDPEvolucaoMensalCisp.csv'

    # 'utf-8', 'iso-8859-1', latin1, cp1252
    df_ocorrencias = pd.read_csv(ENDERECO_DADOS, sep=';', encoding='iso-8859-1')

    # Delimitando as variáveis
    df_roubo_veiculo = df_ocorrencias[['munic', 'roubo_veiculo']]

    # Agrupando e quantificando
    #df_roubo_veiculo = df_roubo_veiculo.groupby(['munic']).sum(['roubo_veiculo']).reset_index()
    df_roubo_veiculo = df_roubo_veiculo.groupby(['munic']).sum(['roubo_veiculo']).sum()

    print(df_roubo_veiculo.head())

except Exception as e:
    print(f'Erro ao obter dados {e}')


# Obter informações do padrão de roubos de veículos
try:
    print('Obtendo informações do padrão de roubos de veículos')

    array_roubo_veiculo = np.array(df_roubo_veiculo['roubo_veiculo'])

    # medidads de tendência central
    media = np.mean(array_roubo_veiculo)
    mediana = np.median(array_roubo_veiculo)
    distancia_media_mediana = (media - mediana) / mediana


    print(f'\nMédia: {media:.3f}')
    print(f'Mediana: {mediana}')
    print(f'Distância Média e Mediana: {distancia_media_mediana:.3f}')

except Exception as e:
    print(f'Erro ao obter informações... {e}')


# Obtendo medidas estatísticas
try:

    q1 = np.quantile(array_roubo_veiculo, .25)
    q2 = np.quantile(array_roubo_veiculo, .50)
    q3 = np.quantile(array_roubo_veiculo, .75)

    print('\nMedidas de Posição:')
    print(30*'=')
    print(f'Q1: {q1}')
    print(f'Q2: {q2}')
    print(f'Q3: {q3}')

    # menores
    df_roubo_veiculo_menores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < q1]

    # maiores
    df_roubo_veiculo_maiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > q3]

    print('\nMenores')
    print(30*'=')
    print(df_roubo_veiculo_menores.sort_values(by='roubo_veiculo'))
    
    print('\nMaiores')
    print(30*'=')
    print(df_roubo_veiculo_maiores.sort_values(by='roubo_veiculo', ascending=False))


    # Mdidas de Dispersão
    maximo = np.max(array_roubo_veiculo)
    minimo = np.min(array_roubo_veiculo)
    amplitude_total = maximo - minimo

    print('\nPrintando Medidas de Dispersão:')
    print(30*'=')
    print(f'Máximo: {maximo}')
    print(f'Mínimo: {minimo}')
    print(f'Amplitude Total: {amplitude_total}')


    # Intervalo interquartil
    iqr = q3 - q1
    

    # Limite Inferior
    limite_inferior = q1 - (1.5 * iqr)

    # Limite superior
    limite_superior = q3 + (1.5 * iqr)

    print('\nMedidas de Dispersão')
    print(30*'=')
    print(f'IQR: {iqr}')
    print(f'Limite Inferior {limite_inferior}')
    print(f'Limite Superior {limite_superior}')


    # Outliers Inferiores:
    df_roubo_veiculo_outliers_inferiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] < limite_inferior]

    # Outliers superiores:
    df_roubo_veiculo_outliers_superiores = df_roubo_veiculo[df_roubo_veiculo['roubo_veiculo'] > limite_superior]

    print('\nOutliers Inferiores:')
    if len(df_roubo_veiculo_outliers_inferiores) == 0:
        print('Não há outliers inferiores')
    else:
        print(df_roubo_veiculo_outliers_inferiores.sort_values(by='roubo_veiculo', ascending=True))


    print('\nOutliers Superiores:')
    if len(df_roubo_veiculo_outliers_superiores) == 0:
        print('Não há outliers superiores')
    else:
        print(df_roubo_veiculo_outliers_superiores.sort_values(by='roubo_veiculo', ascending=False))
    

except Exception as e:
    print(f'Erro ao obter medidas estatísticas {e}')


try:
    print('visualizando os Dados')
    plt.subplots(2, 2, figsize=(16, 7))

    plt.subplot(2, 2, 1)
    plt.boxplot(array_roubo_veiculo, vert= False, showmeans=True)

    plt.subplot(2, 2, 2)
    plt.boxplot(array_roubo_veiculo, vert= False, showmeans=False, showfliers=False)


    # POSIÇÃO 03
    plt.subplot(2, 2, 3)
    plt.text(0.1, 0.9, f'Média: {media}', fontsize=12)
    plt.text(0.1, 0.8, f'Mediana: {mediana}', fontsize=12)
    plt.text(0.1, 0.7, f'Distancia: {distancia_media_mediana}', fontsize=12)
    plt.text(0.1, 0.6, f'Menor: {minimo}', fontsize=12)
    plt.text(0.1, 0.5, f'Maior: {maximo}', fontsize=12)
    plt.text(0.1, 0.4, f'Q1: {q1}', fontsize=12)
    plt.text(0.1, 0.3, f'Q3: {q3}', fontsize=12)
    plt.text(0.1, 0.2, f'Limite superior: {limite_superior}', fontsize=12)
    plt.text(0.1, 0.1, f'Maximo: {maximo}', fontsize=12)


    plt.text(0.6, 0.9, f'Amplitude: {amplitude_total}', fontsize=12)
    plt.text(0.6, 0.8, f'IQR: {iqr}', fontsize=12)






    plt.show()

except Exception as e:
    print(f'Erro na plotagem do painel{e}')